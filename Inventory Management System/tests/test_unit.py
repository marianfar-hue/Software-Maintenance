import unittest

from app_logic import calculate_bill_summary, is_valid_quantity, update_stock_after_sale


class TestUnit(unittest.TestCase):
    def test_calculate_bill_summary(self):
        cart_list = [
            ["1", "Pen", "10", "2", "20"],
            ["2", "Book", "15", "1", "10"],
        ]

        bill_amount, discount, net_pay = calculate_bill_summary(cart_list)

        self.assertEqual(bill_amount, 35.0)
        self.assertEqual(discount, 1.75)
        self.assertEqual(net_pay, 33.25)

    def test_is_valid_quantity_rejects_large_quantity(self):
        self.assertFalse(is_valid_quantity("12", "5"))

    def test_update_stock_after_sale_sets_inactive_when_zero(self):
        new_stock, status = update_stock_after_sale(5, 5)

        self.assertEqual(new_stock, 0)
        self.assertEqual(status, "Inactive")


if __name__ == "__main__":
    unittest.main()
