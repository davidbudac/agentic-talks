"""Stored order records. Treat orders.json as read-only: exports must not change it."""
import json
import pathlib

ORDERS_FILE = pathlib.Path(__file__).resolve().parents[1] / "orders.json"


def all_orders():
    """Return every order as {order_id: {"customer", "net", "vat_rate"}}; amounts are strings."""
    return json.loads(ORDERS_FILE.read_text())


def lookup(order_id):
    """Return one order, or raise KeyError if the ID is unknown."""
    return all_orders()[order_id]
