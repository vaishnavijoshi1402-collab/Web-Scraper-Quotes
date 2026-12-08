import requests
import json
import time
from bs4 import BeautifulSoup
from collections import Counter

BASE_URL = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Student Learning Project)"
}


# Function to scrape quotes
def scrape_quotes():

    url = BASE_URL
    quotes = []

    while url:

        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quote_boxes = soup.select("div.quote")

            for box in quote_boxes:

                text_element = box.select_one("span.text")
                author_element = box.select_one("small.author")

                if text_element and author_element:

                    quote = {
                        "text": text_element.get_text(strip=True),
                        "author": author_element.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in box.select("a.tag")
                        ]
                    }

                    quotes.append(quote)

            # Find next page
            next_page = soup.select_one("li.next a")

            if next_page:
                url = BASE_URL + next_page["href"]
                time.sleep(1)

            else:
                url = None

        except requests.exceptions.RequestException as e:
            print("Website connection error:", e)
            break

    return quotes


# Save data in JSON file
def save_json(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:

        json.dump(
            quotes,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Quotes saved in quotes.json")


# Save data in text file
def save_text(quotes):

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for quote in quotes:

            file.write("Quote: " + quote["text"] + "\n")
            file.write("Author: " + quote["author"] + "\n")
            file.write("Tags: " + ", ".join(quote["tags"]) + "\n")
            file.write("-" * 50 + "\n")

    print("Quotes saved in quotes.txt")


# Display summary
def show_summary(quotes):

    print("\n===== SCRAPING SUMMARY =====")

    print("Total quotes collected:", len(quotes))

    if not quotes:
        print("No quotes were collected.")
        return

    authors = Counter(q["author"] for q in quotes)

    all_tags = [
        tag
        for quote in quotes
        for tag in quote["tags"]
    ]

    common_author = authors.most_common(1)[0]
    print("Most quoted author:", common_author[0])

    if all_tags:
        common_tag = Counter(all_tags).most_common(1)[0]
        print("Most common tag:", common_tag[0])


# Main program
def main():

    print("===== WEB SCRAPER =====")

    print("Connecting to website...")

    quotes = scrape_quotes()

    if quotes:

        save_json(quotes)

        save_text(quotes)

        show_summary(quotes)

        print("\nScraping completed successfully!")

    else:

        print("No quotes found. Please try again.")


if __name__ == "__main__":
    main()