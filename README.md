# Laptop Scraper - Playwright (Python)

## Overview
This Python script scrapes laptop data from the [WebScraper.io test site](https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops).  
It extracts:
- Title
- Price
- Rating
- Reviews count
- Product URL
- Product description

The scraper handles pagination automatically and visits each product's detail page to collect descriptions.

---

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/python-laptop-scraper.git
cd python-laptop-scraper
```

### 2. Create a Virtual Environment (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
playwright install
```

---

## Run the Script
```bash
python main.py
```
This will create `output.json` containing the scraped data.

---

## Output Format
Example:
```json
[
  {
    "title": "Lenovo ThinkPad X1 Carbon",
    "price": "$1,499.00",
    "rating": 4,
    "reviews_count": 15,
    "product_url": "https://webscraper.io/test-sites/e-commerce/allinone/product/495",
    "description": "The Lenovo ThinkPad X1 Carbon offers..."
  }
]
```

---

## Notes
- The script uses **headless mode** by default.
- If any product detail page fails to load after retries, the description will be `"Description not available"`.
- Adjust selectors in `main.py` if the site’s HTML changes.
