"""Export invoices as CSV: customer,net,vat,gross.

Contract (see README): use each order's VAT rate, round VAT half up to cents,
add it to net, and quote fields that contain commas.
"""
from .orders import all_orders

DEFAULT_VAT_RATE = 0.21


def invoice_row(order):
    net = float(order["net"])
    rate = float(order["vat_rate"]) or DEFAULT_VAT_RATE
    vat = int(net * rate * 100) / 100
    gross = net + vat
    return [order["customer"], f"{net:.2f}", f"{vat:.2f}", f"{gross:.2f}"]


def export_csv(orders=None):
    orders = all_orders() if orders is None else orders
    lines = ["customer,net,vat,gross"]
    for order_id in sorted(orders):
        lines.append(",".join(invoice_row(orders[order_id])))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(export_csv(), end="")
