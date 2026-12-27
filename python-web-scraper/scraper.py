
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

# Website URL
BASE_URL = "https://books.toscrape.com/"
OUTPUT_FILE = "books_data.xlsx"

# HTTP headers
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; LearningScraper/1.0)"
}


def scrape_books():
    books_data = []
    current_url = BASE_URL
    page_number = 1

    with requests.Session() as session:
        session.headers.update(HEADERS)

        while current_url:
            print(f"Scraping page {page_number}...")

            try:
                response = session.get(current_url, timeout=20)
                response.raise_for_status()

            except requests.RequestException as error:
                print(f"Error fetching page: {error}")
                break

            soup = BeautifulSoup(response.content, "html.parser")

            # Find all books on the current page
            books = soup.select("article.product_pod")

            if not books:
                print("No books found on this page.")
                break

            for book in books:
                try:
                    # Extract book title
                    title = book.select_one("h3 a")["title"]

                    # Extract price
                    price = book.select_one(".price_color").get_text(
                        strip=True
                    )

                    # Extract rating
                    rating_element = book.select_one(".star-rating")
                    rating = (
                        " ".join(rating_element.get("class", [])[1:])
                        if rating_element
                        else "Unknown"
                    )

                    # Extract availability
                    availability_element = book.select_one(
                        ".availability"
                    )

                    availability = (
                        availability_element.get_text(" ", strip=True)
                        if availability_element
                        else "Unknown"
                    )

                    # Extract product URL
                    product_link = book.select_one("h3 a")["href"]
                    product_url = urljoin(current_url, product_link)

                    # Store book details
                    books_data.append({
                        "Title": title,
                        "Price": price,
                        "Rating": rating,
                        "Availability": availability,
                        "Product URL": product_url
                    })

                except (AttributeError, KeyError, TypeError) as error:
                    print(f"Skipping a book due to an extraction error: {error}")

            # Find the next page
            next_button = soup.select_one("li.next a")

            if next_button:
                next_url = next_button.get("href")
                current_url = urljoin(current_url, next_url)
                page_number += 1
                time.sleep(0.5)
            else:
                current_url = None

    return books_data


def save_to_excel(books_data):
    if not books_data:
        print("No book data collected. Excel file was not created.")
        return

    # Convert data into a DataFrame
    df = pd.DataFrame(books_data)

    # Export to Excel
    df.to_excel(OUTPUT_FILE, index=False, sheet_name="Books")

    print(f"\nSuccessfully scraped {len(df)} books!")
    print(f"Excel file saved as: {OUTPUT_FILE}")


if __name__ == "__main__":
    data = scrape_books()
    save_to_excel(data)
