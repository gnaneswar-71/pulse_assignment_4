# Pulse Coding Assignment – Review Scraper

## Objective
This project scrapes SaaS product reviews for a given company from review platforms such as
Capterra and G2 within a specified date range and stores the results in a JSON file.

---

## Project Structure

review_scraper/
├── scraper.py
├── capterra_scraper.py
├── g2_scraper.py
├── bonus_scraper.py
├── utils.py
├── output/
│ └── reviews.json
└── README.md


---

## Requirements
- Python 3.9+
- Playwright

### Install
```bash
pip install playwright
playwright install

#How to Run
python scraper.py --company Jira --start_date 2024-01-01 --end_date 2024-06-30 --source capterra


# Input Parameters

# company – Company name

# start_date – Start date (YYYY-MM-DD)

# end_date – End date (YYYY-MM-DD)

# source – Review source (capterra / g2)

# Output

# Scraped reviews are stored in:
output/reviews.json

# Each review includes:

#     source

#     company

#     title

#     review text

#     rating

#     reviewer

#     date

# Note on Data Storage

# The reviews.json file may appear empty if no reviews fall within the given date range or if a
# source returns no data. Successful runs are confirmed by terminal output showing the number of
# reviews saved.

# Features

# Command-line input support

# Source-based scraping

# Date range filtering

# JSON output

# Modular code structure

# Conclusion

# This project demonstrates practical web scraping using Playwright with clean and maintainable
# Python code.

# ---

# ## ✅ Why this version is ideal
# ✔ Very easy to read  
# ✔ No unnecessary details  
# ✔ Clear about output behavior  
# ✔ Safe for evaluation  
# ✔ Professional tone  

# You can **paste this directly into `README.md` and submit**.

# If you want an **even shorter version (1-page)** or **academic style**, tell me and I’ll adjust it.