import csv
import logging
from collections import defaultdict
from src.utils import parse_date

FINE_PER_DAY = 20
ALLOWED_DAYS = 5

class LibraryProcessor:

    def __init__(self, books_file):
        self.books = self.load_books(books_file)

    def load_books(self, file_path):
        books = set()
        with open(file_path, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                books.add(row['book_id'])
        return books

    def process_records(self, input_file):
        fine_report = []
        usage_summary = defaultdict(int)

        with open(input_file, 'r') as f:
            reader = csv.DictReader(f)

            for row in reader:
                book_id = row['book_id']
                borrow_date = parse_date(row['borrow_date'])
                return_date = parse_date(row['return_date'])

                # Validate book
                if book_id not in self.books:
                    logging.warning(f"Invalid book ID: {book_id}")
                    continue

                # Validate dates
                if not borrow_date or not return_date:
                    logging.warning(f"Invalid dates for book: {book_id}")
                    continue

                duration = (return_date - borrow_date).days

                fine = 0
                late_flag = False

                if duration > ALLOWED_DAYS:
                    late_days = duration - ALLOWED_DAYS
                    fine = late_days * FINE_PER_DAY
                    late_flag = True

                fine_report.append({
                    "record_id": row['record_id'],
                    "user_id": row['user_id'],
                    "book_id": book_id,
                    "borrow_date": row['borrow_date'],
                    "return_date": row['return_date'],
                    "duration": duration,
                    "fine": fine,
                    "late": late_flag
                })

                usage_summary[book_id] += 1

        return fine_report, usage_summary

    def save_reports(self, fine_report, usage_summary):
        # Fine Report
        with open('fine_report.csv', 'w', newline='') as f:
            fieldnames = ["record_id","user_id","book_id", "borrow_date", "return_date", "duration", "fine", "late"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(fine_report)

        # Usage Summary
        with open('book_usage_summary.csv', 'w', newline='') as f:
            fieldnames = ["book_id", "times_borrowed"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

            for book, count in usage_summary.items():
                writer.writerow({
                    "book_id": book,
                    "times_borrowed": count
                })