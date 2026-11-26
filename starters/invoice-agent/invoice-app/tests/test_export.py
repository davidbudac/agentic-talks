"""The four acceptance cases from the course. Do not edit these to make them pass."""
import csv
import io
from decimal import Decimal

import pytest

from invoices.export import export_csv
from invoices.orders import all_orders

CASES = [
    # case,          order id,   customer,    vat,     gross
    ("standard",     "INV-1042", "Acme",      "21.00", "121.00"),
    ("zero VAT",     "INV-1043", "Beta",      "0.00",  "100.00"),
    ("rounding",     "INV-1044", "Tiny",      "0.01",  "0.06"),
    ("CSV escaping", "INV-1045", "ACME, Ltd", "21.00", "121.00"),
]


def rows():
    reader = csv.reader(io.StringIO(export_csv()))
    assert next(reader) == ["customer", "net", "vat", "gross"]
    return list(reader)


@pytest.mark.parametrize("case,order_id,customer,vat,gross", CASES, ids=[c[0] for c in CASES])
def test_case(case, order_id, customer, vat, gross):
    row = next((r for r in rows() if r and r[0] == customer), None)
    assert row is not None, f"no row for customer {customer!r}; rows were {rows()}"
    assert len(row) == 4, f"row parses into {len(row)} fields, not 4: {row}"
    assert row[1] == all_orders()[order_id]["net"]
    assert Decimal(row[2]) == Decimal(vat), f"VAT {row[2]}, expected {vat}"
    assert Decimal(row[3]) == Decimal(gross), f"gross {row[3]}, expected {gross}"


def test_one_row_per_order():
    assert len(rows()) == len(all_orders())
