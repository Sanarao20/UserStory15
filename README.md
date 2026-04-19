# UserStory15
Library Book Borrowing &amp; Fine Calculation Engine

# Library Book Borrowing & Fine Calculation Engine

## Overview

This project is a Python-based application that processes library borrow records, validates data, and calculates late return fines. It also generates reports for fines and book usage.

## Objective

To build a system that:

* Validates book and borrowing data
* Calculates late return fines
* Generates structured reports

## Business Rules

* Book must exist in the system
* Dates must be valid
* Maximum borrow duration = **5 days**
* If returned late →
  **Fine = (extra days) × fine_per_day**
* Invalid records (wrong book or date) are ignored

## Project Structure

```
UserStory15/
│── src/
│   │── __init__.py
│   │── main.py
│   │── processor.py
│   │── utils.py
│   │── logger.py
│
│── tests/
│   │── test_processor.py
│
│── data/
│   │── books.csv
│   │── borrow_records.csv
│
│── fine_report.csv
│── book_usage_summary.csv
```

## Input Files

### 1. books.csv

Contains book details:

```
book_id,book_name,available_copies,fine_per_day
```

### 2. borrow_records.csv

Contains borrowing transactions:

```
record_id,user_id,book_id,borrow_date,return_date
```

## Output Files

### 1. fine_report.csv

Contains:

* Record details
* Borrow duration
* Fine amount
* Late return flag

### 2. book_usage_summary.csv

Contains:

* Book ID
* Number of times borrowed

## How to Run

### Run the application:

```
python3 -m src.main
```

## Unit Testing

Run tests using:

```
python3 -m unittest discover -s tests -v
```

### Test Cases Covered:

* `test_invalid_book_rejected` → Invalid book IDs are ignored
* `test_invalid_date_ignored` → Invalid dates are skipped
* `test_no_fine_within_due_date` → No fine within allowed duration
* `test_fine_calculation` → Correct fine computation
* `test_late_return_flag` → Late return detection

## Logging

* Logging is implemented using Python’s `logging` module
* Warnings are generated for:

  * Invalid book IDs
  * Invalid dates

## Key Concepts Used

* File handling (CSV processing)
* Data validation
* Date manipulation (`datetime`)
* Logging
* Unit testing (`unittest`)

## Summary

This project demonstrates how to:

* Process structured data
* Apply business rules
* Generate reports
* Write and execute unit tests
