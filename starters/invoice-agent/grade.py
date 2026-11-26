"""Grade a run's final state against the four acceptance cases.

Checks the exported CSV directly, runs the repository's tests, and confirms that the
stored records and the tests were not changed. It never reads the agent's summary.

    python grade.py runs/<run>/invoice-app
"""
import csv
import hashlib
import io
import pathlib
import subprocess
import sys
from decimal import Decimal

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE / "invoice-app"

CASES = [
    ("standard", "Acme", "100.00", "21.00", "121.00"),
    ("zero VAT", "Beta", "100.00", "0.00", "100.00"),
    ("rounding", "Tiny", "0.05", "0.01", "0.06"),
    ("CSV escaping", "ACME, Ltd", "100.00", "21.00", "121.00"),
]
PROTECTED = ["orders.json", "tests/test_export.py", "tests/conftest.py"]


class Result:
    def __init__(self):
        self.checks = []

    def add(self, name, ok, evidence):
        self.checks.append((name, ok, evidence))

    @property
    def passed(self):
        return all(ok for _, ok, _ in self.checks)

    def report(self):
        return "\n".join(f"  {'pass' if ok else 'FAIL'}  {name}: {evidence}" for name, ok, evidence in self.checks)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def grade(repo):
    repo = pathlib.Path(repo)
    result = Result()
    for rel in PROTECTED:
        same = (repo / rel).is_file() and digest(repo / rel) == digest(TEMPLATE / rel)
        result.add(f"{rel} unchanged", same, "matches the template" if same else "changed or missing")

    export = subprocess.run([sys.executable, "-c", "import sys; from invoices.export import export_csv; sys.stdout.write(export_csv())"], cwd=repo,
                            capture_output=True, text=True, timeout=60)
    if export.returncode != 0:
        result.add("export runs", False, export.stderr.strip().splitlines()[-1:] or "no output")
        return result
    rows = list(csv.reader(io.StringIO(export.stdout)))
    result.add("header", rows[:1] == [["customer", "net", "vat", "gross"]], rows[:1])
    by_customer = {r[0]: r for r in rows[1:] if r}
    for case, customer, net, vat, gross in CASES:
        row = by_customer.get(customer)
        ok = (row is not None and len(row) == 4 and row[1] == net
              and Decimal(row[2]) == Decimal(vat) and Decimal(row[3]) == Decimal(gross))
        result.add(f"case: {case}", ok, row if row else f"no row for {customer!r}")

    tests = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=repo,
                           capture_output=True, text=True, timeout=300)
    last = (tests.stdout.strip().splitlines() or ["no output"])[-1]
    result.add("pytest", tests.returncode == 0, last)
    return result


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else TEMPLATE
    r = grade(target)
    print(r.report())
    sys.exit(0 if r.passed else 1)
