import time
from playwright.sync_api import sync_playwright
from utils import parse_date, is_in_range


def scrape_capterra(company, start_date, end_date):
    start = parse_date(start_date)
    end = parse_date(end_date)
    results = []

    search_url = f"https://www.capterra.com/search/?query={company}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(search_url, timeout=60000)
        time.sleep(6)

        print("🔎 Searching company on Capterra...")

        # Click first PRODUCT card (stable selector)
        product_link = page.query_selector('a[data-testid="product-card"]')

        if not product_link:
            print("❌ No product found for this company.")
            browser.close()
            return []

        product_link.click()
        time.sleep(6)

        # Navigate explicitly to reviews page
        reviews_url = page.url.rstrip("/") + "/reviews"
        page.goto(reviews_url, timeout=60000)

        print("📝 Opening reviews page...")
        time.sleep(6)

        # Scroll to load reviews
        for _ in range(5):
            page.mouse.wheel(0, 4000)
            time.sleep(2)

        # Capterra review container selector (more reliable)
        reviews = page.query_selector_all('div[data-testid="review"]')

        print(f"📦 Reviews found on page: {len(reviews)}")

        for r in reviews:
            try:
                title = r.query_selector("h3")
                text = r.query_selector("p")
                date_el = r.query_selector("time")
                rating = r.query_selector("span[aria-label]")
                reviewer = r.query_selector("span")

                review_date = parse_date(date_el.inner_text()) if date_el else None

                if not is_in_range(review_date, start, end):
                    continue

                results.append({
                    "source": "capterra",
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
