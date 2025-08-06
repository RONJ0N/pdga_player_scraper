import requests
import mysql.connector
import os
from bs4 import BeautifulSoup
from typing import List, Optional
import time
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class PDGAPlayerScraper:
    """
    A web scraper for collecting player data from the Professional Disc Golf Association (PDGA) website.
    
    This scraper extracts player information including names, ratings, and locations,
    then stores the data in a MySQL database for analysis.
    """
    
    def __init__(self):
        self.base_url = "https://www.pdga.com/player/"
        self.connection = None
        
    def connect_to_database(self) -> Optional[mysql.connector.MySQLConnection]:
        """
        Establish connection to MySQL database using environment variables for security.
        
        Returns:
            MySQLConnection object if successful, None otherwise
        """
        try:
            connection = mysql.connector.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                database=os.getenv('DB_NAME', 'all_players'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD')
            )
            logger.info("Successfully connected to database")
            return connection
        except mysql.connector.Error as e:
            logger.error(f'Error connecting to MySQL database: {e}')
            return None
    
    def extract_player_rating(self, soup: BeautifulSoup) -> Optional[int]:
        """
        Extract player rating from the scraped HTML.
        
        Args:
            soup: BeautifulSoup object containing the page HTML
            
        Returns:
            Player rating as integer, or None if not found
        """
        try:
            # Look for rating in different possible locations
            rating_element = soup.find('span', class_='rating') or soup.find('div', class_='rating')
            if rating_element:
                rating_text = rating_element.text.strip()
                # Extract numeric value from rating text
                rating_value = int(''.join(filter(str.isdigit, rating_text)))
                return rating_value
        except (ValueError, AttributeError):
            pass
        return None
    
    def scrape_player_data(self, player_ids: List[int]) -> None:
        """
        Scrape player data for a list of player IDs and store in database.
        
        Args:
            player_ids: List of PDGA player ID numbers to scrape
        """
        if not self.connection:
            logger.error("No database connection available")
            return
            
        cursor = self.connection.cursor()
        successful_inserts = 0
        
        for i, player_id in enumerate(player_ids):
            try:
                url = f'{self.base_url}{player_id}'
                response = requests.get(url, timeout=10)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'html.parser')
                    
                    # Extract player name
                    title_element = soup.find('h1', class_='title')
                    if not title_element:
                        logger.warning(f"No title found for player {player_id}")
                        continue
                        
                    title_text = title_element.text.strip()
                    
                    # Parse name and PDGA number
                    if '#' not in title_text:
                        logger.warning(f"Invalid title format for player {player_id}: {title_text}")
                        continue
                        
                    name, pdga_number = title_text.split('#', 1)
                    name_parts = name.strip().split()
                    
                    if len(name_parts) >= 2:
                        first_name = name_parts[0]
                        last_name = ' '.join(name_parts[1:])
                    else:
                        first_name = name_parts[0] if name_parts else ''
                        last_name = ''
                    
                    # Extract location
                    location_element = soup.find('li', class_='location')
                    city, state = '', ''
                    
                    if location_element:
                        location_link = location_element.find('a')
                        if location_link:
                            city_state = location_link.text.strip().split(', ')
                            if len(city_state) == 2:
                                city, state = city_state[0], city_state[1]
                    
                    # Extract rating
                    rating_value = self.extract_player_rating(soup)
                    
                    # Insert into database
                    cursor.execute(
                        """INSERT INTO golfers (first_name, last_name, pdga_number, rating, city, state) 
                           VALUES (%s, %s, %s, %s, %s, %s)""",
                        (first_name, last_name, player_id, rating_value, city, state)
                    )
                    
                    successful_inserts += 1
                    logger.info(f"Successfully inserted player {player_id}: {first_name} {last_name}")
                    
                else:
                    logger.warning(f"Failed to fetch player {player_id}: HTTP {response.status_code}")
                    
            except requests.RequestException as e:
                logger.error(f"Request failed for player {player_id}: {e}")
            except mysql.connector.Error as e:
                logger.error(f"Database error for player {player_id}: {e}")
            except Exception as e:
                logger.error(f"Unexpected error for player {player_id}: {e}")
            
            # Add delay to be respectful to the server
            if (i + 1) % 10 == 0:
                time.sleep(1)
                
        self.connection.commit()
        cursor.close()
        logger.info(f"Scraping completed. Successfully inserted {successful_inserts} out of {len(player_ids)} players.")
    
    def run(self, player_ids: List[int]) -> None:
        """
        Main execution method.
        
        Args:
            player_ids: List of player IDs to scrape
        """
        self.connection = self.connect_to_database()
        
        if self.connection:
            try:
                self.scrape_player_data(player_ids)
            finally:
                self.connection.close()
                logger.info("Database connection closed")
        else:
            logger.error("Failed to establish database connection")

def main():
    """
    Main function to demonstrate the scraper usage.
    """
    # Example: scrape a small range of player IDs for testing
    player_ids = list(range(4000, 4010))
    
    scraper = PDGAPlayerScraper()
    scraper.run(player_ids)

if __name__ == "__main__":
    main() 