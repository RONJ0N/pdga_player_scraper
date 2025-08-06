# PDGA Data Scraper - Portfolio Content for Carrd

## Project Title
**PDGA Player Data Scraper**

## Subtitle/Tagline
*Professional web scraper for disc golf player analytics*

## Main Description
A Python-based web scraping application that collects player information from the Professional Disc Golf Association (PDGA) website and stores it in a MySQL database for analysis. This project demonstrates advanced web scraping techniques, database integration, and ethical data collection practices.

## Key Features (Bullet Points for Carrd)
• **Smart Data Extraction** - Automatically parses player profiles for names, ratings, and locations
• **Database Integration** - Stores structured data in MySQL with proper error handling
• **Ethical Scraping** - Implements respectful delays and comprehensive logging
• **Security Best Practices** - Uses environment variables for credential management
• **Object-Oriented Design** - Clean, maintainable code structure with type hints

## Technologies Used
**Languages:** Python 3.8+
**Libraries:** BeautifulSoup4, Requests, MySQL Connector
**Database:** MySQL
**Tools:** Logging, Environment Variables, Type Hints

## Skills Demonstrated
✓ Web Scraping & HTML Parsing
✓ Database Design & Operations
✓ Error Handling & Logging
✓ Security & Credential Management
✓ Object-Oriented Programming
✓ Code Documentation & Best Practices

## Project Highlights

### Problem Solved
The PDGA website contains valuable player data scattered across thousands of individual profiles. This scraper automates the collection process, making the data accessible for analysis and insights.

### Technical Challenges Overcome
- **Data Consistency**: Handled varying HTML structures across different player profiles
- **Rate Limiting**: Implemented respectful scraping with appropriate delays
- **Error Recovery**: Built robust error handling for network and parsing failures
- **Security**: Secured database credentials using environment variables

## Code Snippet (for Carrd code block)
```python
class PDGAPlayerScraper:
    def __init__(self):
        self.base_url = "https://www.pdga.com/player/"
        self.connection = None
        
    def extract_player_rating(self, soup):
        """Extract player rating from scraped HTML"""
        rating_element = soup.find('span', class_='rating')
        if rating_element:
            rating_text = rating_element.text.strip()
            return int(''.join(filter(str.isdigit, rating_text)))
        return None
```

## Project Stats
- **Lines of Code:** 183+ (main scraper)
- **Dependencies:** 4 core libraries
- **Data Points:** Name, Rating, Location, PDGA Number
- **Error Handling:** Comprehensive logging system

## Links Section (for Carrd)
📁 **View Code:** [Link to GitHub repo]
📖 **Documentation:** Complete README with setup instructions
🛠️ **Dependencies:** requirements.txt included

## Call-to-Action Text
"This project showcases my ability to work with real-world data sources while maintaining high code quality standards and ethical practices."

---

## Carrd Layout Suggestions:

### Section 1: Hero
- Title: "PDGA Player Data Scraper"
- Subtitle: "Professional web scraper for disc golf player analytics"
- Background: Clean, tech-focused

### Section 2: Overview
- Use the main description
- Add the key features as bullet points

### Section 3: Technical Details
- Split into two columns:
  - Left: Technologies Used
  - Right: Skills Demonstrated

### Section 4: Code Preview
- Add the code snippet in a code block
- Use monospace font

### Section 5: Impact/Results
- Project highlights and challenges overcome
- Use cards or grid layout

### Section 6: Links/CTA
- GitHub link (when available)
- Contact information
- Call-to-action text 