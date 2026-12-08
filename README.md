# Web Scraper for Headlines and Quotes

## Description
A Python web scraping project that extracts quotes, authors, and tags from Quotes to Scrape using Requests and BeautifulSoup.

## Features
- Fetches website data using HTTP requests.
- Extracts quotes and author names.
- Collects associated tags.
- Navigates multiple pages.
- Saves extracted data in JSON and TXT formats.
- Displays scraping statistics.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Data Source
https://quotes.toscrape.com/

This website is designed for web scraping practice and educational purposes.

## How to Run
Install dependencies:

pip install requests beautifulsoup4

Run:

python web_scraper.py

## Output Files
- quotes.json
- quotes.txt

## Scraping Guidelines
- Uses request timeouts.
- Includes a descriptive User-Agent.
- Waits one second between page requests.
- Does not collect personal information or access restricted pages.

## Result
Successfully extracted 100 quotes with author names and tags.
