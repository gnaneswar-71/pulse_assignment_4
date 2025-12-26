import argparse
import json
import os

from g2_scraper import scrape_g2
from capterra_scraper import scrape_capterra
from bonus_scraper import scrape_bonus


def main():
    parser = argparse.ArgumentParser(description="SaaS Review Scraper")

    parser.add_argument("--company", required=True, help="Company name")
    parser.add_argument("--start_date", required=True, help="Start date YYYY-MM-DD")
    parser.add_argument("--end_date", required=True, help="End date YYYY-MM-DD")
    parser.add_argument("--source", required=True, help="g2 | capterra | bonus")

    args = parser.parse_args()
    source = args.source.lower()

    # ROUTING
    if source == "g2":
        reviews = scrape_g2(args.company, args.start_date, args.end_date)

    elif source == "capterra":
        reviews = scrape_capterra(args.company, args.start_date, args.end_date)

    elif source == "bonus":
        reviews = scrape_bonus(args.company, args.start_date, args.end_date)

    else:
        raise ValueError("Invalid source. Use g2, capterra, or bonus")

    # Ensure output folder exists
    os.makedirs("output", exist_ok=True)

    # WRITE TO reviews.json
    output_path = "output/reviews.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(reviews, f, indent=4, ensure_ascii=False)

    print(f"✅ {len(reviews)} reviews saved to {output_path}")


if __name__ == "__main__":
    main()