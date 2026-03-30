import os
import tempfile
import unittest

from app_logic import search_bill_files


class TestRegression(unittest.TestCase):
    def test_invoice_search_still_works_after_enhanced_search(self):
        with tempfile.TemporaryDirectory() as bill_dir:
            file_path = os.path.join(bill_dir, "2026001.txt")
            with open(file_path, "w", encoding="utf-8") as fp:
                fp.write("Customer Name: Sara\nPh. no. : 09999999999\n")

            result = search_bill_files("2026001", bill_dir)

            self.assertEqual(result, ["2026001.txt"])


if __name__ == "__main__":
    unittest.main()
