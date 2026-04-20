import unittest
from unittest.mock import mock_open, patch
from src.processor import LibraryProcessor

# Mock books.csv content
MOCK_BOOKS = """book_id
B1
B2
"""

class TestLibraryProcessor(unittest.TestCase):

    def setUp(self):
        # Mock books file during initialization
        with patch("builtins.open", mock_open(read_data=MOCK_BOOKS)):
            self.processor = LibraryProcessor("data/books.csv")

    def test_invalid_book_rejected(self):
        # Added user_id header and 'U1' value
        mock_data = """record_id,user_id,book_id,borrow_date,return_date
R1,U1,INVALID,2026-04-01,2026-04-05
"""
        with patch("builtins.open", mock_open(read_data=mock_data)):
            fine_report, _ = self.processor.process_records("fake.csv")
            self.assertEqual(len(fine_report), 0)

    def test_invalid_date_ignored(self):
        # Added user_id header and 'U2' value
        mock_data = """record_id,user_id,book_id,borrow_date,return_date
R2,U2,B1,wrong-date,2026-04-05
"""
        with patch("builtins.open", mock_open(read_data=mock_data)):
            fine_report, _ = self.processor.process_records("fake.csv")
            self.assertEqual(len(fine_report), 0)

    def test_no_fine_within_due_date(self):
        # Added user_id header and 'U3' value
        mock_data = """record_id,user_id,book_id,borrow_date,return_date
R3,U3,B1,2026-04-01,2026-04-04
"""
        with patch("builtins.open", mock_open(read_data=mock_data)):
            fine_report, _ = self.processor.process_records("fake.csv")
            self.assertEqual(fine_report[0]['fine'], 0)

    def test_fine_calculation(self):
        # Added user_id header and 'U4' value
        mock_data = """record_id,user_id,book_id,borrow_date,return_date
R4,U4,B1,2026-04-01,2026-04-08
"""
        with patch("builtins.open", mock_open(read_data=mock_data)):
            fine_report, _ = self.processor.process_records("fake.csv")
            self.assertEqual(fine_report[0]['fine'], 40)

    def test_late_return_flag(self):
        # Added user_id header and 'U5' value
        mock_data = """record_id,user_id,book_id,borrow_date,return_date
R5,U5,B1,2026-04-01,2026-04-08
"""
        with patch("builtins.open", mock_open(read_data=mock_data)):
            fine_report, _ = self.processor.process_records("fake.csv")
            self.assertTrue(fine_report[0]['late'])

if __name__ == "__main__":
    unittest.main()