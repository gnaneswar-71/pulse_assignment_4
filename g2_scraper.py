import time
from playwright.sync_api import sync_playwright
from utils import parse_date, is_in_range

def scrape_g2(company, start_date, end_date):
    start = parse_date(start_date)
    end = parse_date(end_date)

    slug = company.lower().replace(" ", "-")
    url = f"https://www.g2.com/products/{slug}/reviews"
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        time.sleep(6)

        for _ in range(6):
            page.mouse.wheel(0, 4000)
            time.sleep(2)

        reviews = page.query_selector_all("div.paper")

        for r in reviews:
            try:
                title = r.query_selector("h3")
                text = r.query_selector("p")
                date_el = r.query_selector("time")
                rating = r.query_selector("span[aria-label]")
                reviewer = r.query_selector("a")

                review_date = parse_date(date_el.inner_text()) if date_el else None

                if not is_in_range(review_date, start, end):
                    continue

                results.append({
                    "source": "g2",
                    "company": company,
                    "title": title.inner_text() if title else "N/A",
                    "review": text.inner_text() if text else "N/A",
                    "rating": rating.get_attribute("aria-label") if rating else "N/A",
                    "reviewer": reviewer.inner_text() if reviewer else "N/A",
                    "date": review_date.strftime("%Y-%m-%d")
                })

            except:
                continue

        browser.close()

    return results
