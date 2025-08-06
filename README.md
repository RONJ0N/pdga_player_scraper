# PDGA Player Data Scraper

A Python web scraper that collects player information from the Professional Disc Golf Association (PDGA) website and stores it in a MySQL database for analysis.

## 🎯 Project Overview

This project demonstrates web scraping, data extraction, and database integration skills by:
- Scraping player profiles from the PDGA website
- Extracting structured data (names, ratings, locations) from HTML
- Storing data in a MySQL database with proper error handling
- Implementing respectful scraping practices with delays and logging

## 🛠️ Technologies Used

- **Python 3.8+**
- **BeautifulSoup4** - HTML parsing and data extraction
- **Requests** - HTTP requests and web scraping
- **MySQL Connector** - Database connectivity
- **Logging** - Comprehensive error tracking and monitoring

## ✨ Key Features

- **Object-oriented design** with clean, maintainable code structure
- **Robust error handling** for network issues and data parsing failures
- **Security best practices** using environment variables for database credentials
- **Respectful scraping** with built-in delays to avoid overwhelming servers
- **Comprehensive logging** for monitoring and debugging
- **Type hints** for better code documentation and IDE support

## 📊 Data Collected

For each PDGA player, the scraper extracts:
- First and last name
- PDGA player number
- Current rating
- City and state location

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd pdga-scraper
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file with your database credentials:
   ```
   DB_HOST=localhost
   DB_NAME=all_players
   DB_USER=your_username
   DB_PASSWORD=your_password
   ```

4. **Create the database table**
   ```sql
   CREATE TABLE golfers (
       id INT AUTO_INCREMENT PRIMARY KEY,
       first_name VARCHAR(100),
       last_name VARCHAR(100),
       pdga_number INT,
       rating INT,
       city VARCHAR(100),
       state VARCHAR(50),
       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );
   ```

## 💻 Usage

```python
from pdga_scraper_portfolio import PDGAPlayerScraper

# Create scraper instance
scraper = PDGAPlayerScraper()

# Define player IDs to scrape
player_ids = list(range(4000, 4100))

# Run the scraper
scraper.run(player_ids)
```

## 🔧 Code Improvements from Original

- **Fixed missing variable bug** (`rating_value` was undefined)
- **Added comprehensive error handling** for network and database issues
- **Implemented security best practices** (environment variables for credentials)
- **Added proper logging** for monitoring and debugging
- **Improved code organization** with object-oriented design
- **Added type hints** for better code documentation
- **Implemented respectful scraping** with delays between requests

## 📈 Potential Extensions

- Add data visualization dashboard
- Implement data analysis features (rating distributions, geographic trends)
- Add support for tournament results scraping
- Create REST API for accessing scraped data
- Add automated scheduling for regular data updates

## ⚠️ Ethical Considerations

This scraper is designed to be respectful of the PDGA website:
- Includes delays between requests to avoid overwhelming servers
- Handles errors gracefully without aggressive retries
- Only scrapes publicly available information
- Implements proper error logging for monitoring

## 📝 Skills Demonstrated

- **Web Scraping**: BeautifulSoup, requests, HTML parsing
- **Database Operations**: MySQL integration, data modeling
- **Error Handling**: Comprehensive exception management
- **Security**: Environment variables, credential management
- **Code Quality**: Object-oriented design, type hints, documentation
- **Logging**: Proper monitoring and debugging practices

---

*This project showcases practical data engineering skills and demonstrates ability to work with real-world web data sources while following best practices for code quality and ethics.* 