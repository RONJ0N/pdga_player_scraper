import requests
import mysql.connector
from bs4 import BeautifulSoup
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
# Connect to your MySQL database
def connect_to_database():
    host = os.getenv('DB_HOST', 'localhost')
    database = os.getenv('DB_NAME', 'all_players')
    user = os.getenv('DB_USER', 'root')
    password = os.getenv('DB_PASSWORD')

    try:
        connection = mysql.connector.connect(
            host=host,
            database=database,
            user=user,
            password=password
        )
        return connection
    except mysql.connector.Error as e:
        print(f'Error connecting to MySQL database: {e}')
        return None

# Function to scrape player data from PDGA website
def scrape_player_data(player_ids, connection):
    cursor = connection.cursor()

    for player_id in player_ids:
        url = f'https://www.pdga.com/player/{player_id}'
        response = requests.get(url)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            location_element = soup.find('li', class_='location')
            title_element = soup.find('h1', class_='title')
            
            
                        
            if title_element:
                title_text = title_element.text.strip()
                # Split the title text to extract name and PDGA number
                name, pdga_number = title_text.split('#')
                name_parts = name.strip().split()
                if len(name_parts) >= 2:
                    first_name = name_parts[0]
                    last_name = ' '.join(name_parts[1:])
                else:
                    first_name = name_parts[0]
                    last_name = ''
            
            if location_element:
                location_text = location_element.text.strip()
                # Extract state and city from the location text
                city_state = location_element.find('a').text.strip().split(', ')
                if len(city_state) == 2:
                    city = city_state[0]
                    state = city_state[1]
                else:
                    city = ''
                    state = ''
                # Insert the scraped data into the database
                try:
                    # Extract and convert rating to an integer
                    
    
                    cursor.execute("INSERT INTO golfers (first_name, last_name, pdga_number, rating, city, state) VALUES (%s, %s, %s, %s, %s, %s)",
                                    (first_name, last_name, player_id, rating_value, city, state))
                    print(f"Data inserted successfully for PDGA number {player_id}: Rating={rating_value}, City={city}, State={state}")
                except ValueError:
                    print(f"Failed to convert rating to integer for PDGA number {player_id}")
                except mysql.connector.Error as e:
                    print(f"Failed to insert data for PDGA number {player_id}: {e}")

    connection.commit()
    cursor.close()


# Generate a list of player IDs from 0 to 20000
player_ids = list(range(4000,4005))

# Connect to the database
connection = connect_to_database()

# Scrape player data and store it in the database
if connection:
    scrape_player_data(player_ids, connection)
    connection.close()
    print("Database connection closed")
