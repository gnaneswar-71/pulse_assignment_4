from datetime import datetime

def parse_date(date_str):
    if not date_str:
        return None

    date_str = date_str.strip()

    formats = [
        "%Y-%m-%d",
        "%b %d, %Y",      # Mar 12, 2024
        "%B %d, %Y",     # March 12, 2024
        "%d %b %Y",      # 12 Mar 2024
        "%b %Y",         # Mar 2024
        "%B %Y"          # March 2024
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except:
            continue

    return None


def is_in_range(review_date, start_date, end_date):
    if review_date is None:
        return False
    return start_date <= review_date <= end_date
