from src.processor import LibraryProcessor
from src.logger import setup_logger

def main():
    setup_logger()

    processor = LibraryProcessor("data/books.csv")

    fine_report, usage_summary = processor.process_records(
        "data/borrow_records.csv"
    )

    processor.save_reports(fine_report, usage_summary)

    print("Reports generated successfully!")

if __name__ == "__main__":
    main()