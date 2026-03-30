import os


DISCOUNT_RATE = 0.05


def calculate_bill_summary(cart_list):
    """Calculate bill amount, discount, and net pay from cart items.

    Each cart row is expected to be:
    [pid, product_name, price_per_qty, qty, stock]
    """
    bill_amount = 0.0
    for row in cart_list:
        bill_amount += float(row[2]) * int(row[3])

    discount = round(bill_amount * DISCOUNT_RATE, 2)
    net_pay = round(bill_amount - discount, 2)
    return round(bill_amount, 2), discount, net_pay


def is_valid_quantity(qty, stock):
    """Return True when qty is numeric and between 0 and stock."""
    try:
        qty = int(qty)
        stock = int(stock)
    except (TypeError, ValueError):
        return False

    return 0 <= qty <= stock


def update_stock_after_sale(old_stock, sold_qty):
    """Return updated stock and status after a sale."""
    old_stock = int(old_stock)
    sold_qty = int(sold_qty)

    if sold_qty > old_stock:
        raise ValueError("Sold quantity cannot be greater than stock")

    new_stock = old_stock - sold_qty
    status = "Inactive" if new_stock == 0 else "Active"
    return new_stock, status


def search_bill_files(keyword, bill_dir):
    """Search saved bill files by invoice number or bill content."""
    keyword = keyword.strip().lower()
    if not keyword:
        return []

    matched_files = []

    for file_name in sorted(os.listdir(bill_dir)):
        if not file_name.endswith(".txt"):
            continue

        invoice_no = file_name[:-4].lower()
        file_path = os.path.join(bill_dir, file_name)

        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as fp:
                bill_text = fp.read().lower()
        except OSError:
            continue

        if keyword in invoice_no or keyword in bill_text:
            matched_files.append(file_name)

    return matched_files
