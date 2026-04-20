from datetime import datetime

DATE_FORMAT = "%Y-%m-%d"

def parse_date(date_str):
    try:
        return datetime.strptime(date_str, DATE_FORMAT)
    except ValueError:
        return None