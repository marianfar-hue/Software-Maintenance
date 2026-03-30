import os
import sqlite3
import tempfile
import unittest

from app_logic import search_bill_files, update_stock_after_sale


class TestIntegration(unittest.TestCase):
    def test_database_product_insert_and_stock_update(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            db_path = os.path.join(tmp_dir, "test_ims.db")
            con = sqlite3.connect(db_path)
            cur = con.cursor()

            cur.execute("""
                CREATE TABLE product (
                    pid INTEGER PRIMARY KEY,
                    name TEXT,
                    qty TEXT,
                    status TEXT
                )
            """)
            cur.execute(
                "INSERT INTO product(pid, name, qty, status) VALUES (?, ?, ?, ?)",
                (1, "Pen", "10", "Active"),
            )
            con.commit()

            new_stock, status = update_stock_after_sale(10, 3)

            cur.execute(
                "UPDATE product SET qty=?, status=? WHERE pid=?",
                (str(new_stock), status, 1),
            )
            con.commit()

            cur.execute("SELECT qty, status FROM product WHERE pid=1")
            row = cur.fetchone()
            con.close()

            self.assertEqual(row, ("7", "Active"))

    def test_saved_bill_can_be_found_by_customer_name(self):
        with tempfile.TemporaryDirectory() as bill_dir:
            file_path = os.path.join(bill_dir, "1001.txt")
            with open(file_path, "w", encoding="utf-8") as fp:
                fp.write("Customer Name: Ali\nPh. no. : 09123456789\n")

            result = search_bill_files("Ali", bill_dir)

            self.assertEqual(result, ["1001.txt"])


if __name__ == "__main__":
    unittest.main()
