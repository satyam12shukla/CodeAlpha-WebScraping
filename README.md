# CodeAlpha_WebScraping

**CodeAlpha Data Analytics Internship — Task 1: Web Scraping**

## Objective
Extract a real, structured dataset from a live website using Python (`requests` + `BeautifulSoup`), and turn unstructured HTML into a clean, analysis-ready dataset.

## Target Website
[books.toscrape.com](https://books.toscrape.com) — an official public sandbox site built specifically for practicing web scraping (no legal/ethical concerns).

## What the script collects
| Field | Description |
|---|---|
| `title` | Book title |
| `price_gbp` | Price in GBP |
| `rating_stars` | Star rating (1–5) |
| `availability` | Stock status |
| `page` | Source page number |
| `product_url` | Direct link to the product page |

## Files
- `scraper.py` — full scraper. Loops through all 50 catalogue pages (1000 books) and saves `books_scraped_full.csv`.
- `books_scraped.csv` — a sample dataset (80 books, pages 1–4) already collected and included, used for the EDA/Visualization tasks in this repo.

## How to run
```bash
pip install requests beautifulsoup4 pandas
python scraper.py
```

## Approach
1. Send a GET request to each catalogue page.
2. Parse the HTML with BeautifulSoup, locating each `<article class="product_pod">` block.
3. Extract title, price, star-rating class, and availability text.
4. Respect the server with a short delay between requests.
5. Store everything in a pandas DataFrame and export to CSV.

## Note
Per the site's own disclaimer, prices and ratings on books.toscrape.com are randomly generated for scraping practice and don't reflect real book data.
