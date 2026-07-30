"""
CodeAlpha Data Analytics Internship - Task 1: Web Scraping
Author: Satyam
Target site : https://books.toscrape.com (official sandbox site made for scraping practice)

This script collects Title, Price, Star Rating, Availability, and Category
for every book on the site (1000 books across 50 pages) using requests + BeautifulSoup,
and saves the result as a clean CSV ready for EDA / visualization.

Run:
    pip install requests beautifulsoup4 pandas
    python scraper.py
"""

import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
TOTAL_PAGES = 50  # site has 50 pages, 20 books each -> 1000 books

RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def scrape_page(page_number: int):
    """Scrape a single listing page and return a list of book dicts."""
    url = BASE_URL.format(page_number)
    response = requests.get(url, timeout=10)
    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.content, "html.parser")
    books = []

    for article in soup.find_all("article", class_="product_pod"):
        title = article.h3.a.get("title")
        price_text = article.find("p", class_="price_color").get_text(strip=True)
        price = float(price_text.replace("£", "").replace("Â", ""))
        availability = article.find("p", class_="instock availability").get_text(strip=True)
        rating_class = article.find("p", class_="star-rating")["class"][1]
        rating = RATING_MAP.get(rating_class, None)
        relative_link = article.h3.a.get("href")
        product_url = "https://books.toscrape.com/catalogue/" + relative_link.replace("../../../", "")

        books.append(
            {
                "title": title,
                "price_gbp": price,
                "rating_stars": rating,
                "availability": availability,
                "page": page_number,
                "product_url": product_url,
            }
        )
    return books


def scrape_all(pages: int = TOTAL_PAGES, delay: float = 0.5):
    """Loop through all pages and combine results into a single DataFrame."""
    all_books = []
    for page in range(1, pages + 1):
        print(f"Scraping page {page}/{pages}...")
        all_books.extend(scrape_page(page))
        time.sleep(delay)  # be polite to the server
    return pd.DataFrame(all_books)


if __name__ == "__main__":
    df = scrape_all()
    df.to_csv("books_scraped_full.csv", index=False)
    print(f"\nDone. Scraped {len(df)} books -> books_scraped_full.csv")
    print(df.head())
