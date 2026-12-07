"""Print both reports next to the numbers Finance and the source system expect.

Usage: python scripts/run_report.py [YYYY-MM-DD]
"""
import csv
import sqlite3
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from repayment.quality import quality_report_from_files  # noqa: E402
from repayment.report import overdue_report_from_files  # noqa: E402


def finance_rows(as_of: date) -> list[dict]:
    """Run the Finance query on the same CSV files, in memory."""
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.executescript((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))
    for table in ("loans", "installments", "repayments"):
        with (ROOT / "data" / f"{table}.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle))
        marks = ", ".join("?" for _ in rows[0])
        db.executemany(f"INSERT INTO {table} VALUES ({marks})", rows[1:])
    query = (ROOT / "sql" / "overdue_report.sql").read_text(encoding="utf-8")
    result = [dict(row) for row in db.execute(query, {"as_of": as_of.isoformat()})]
    db.close()
    return result


def main() -> None:
    as_of = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date(2026, 11, 30)
    report = overdue_report_from_files(as_of)
    print(f"Overdue report for {as_of}")
    for row in report:
        print(
            f"  {row['loan_id']}  installments: {row['overdue_installments']}"
            f"  amount: {row['overdue_amount']:>9,}  days: {row['max_days_past_due']}"
        )
    print(f"Loans in our report: {len(report)} | loans Finance expects: {len(finance_rows(as_of))}")

    quality = quality_report_from_files()
    with (ROOT / "data" / "control_totals.csv").open(encoding="utf-8", newline="") as handle:
        control = next(csv.DictReader(handle))
    print("\nData quality report")
    print(f"  repayments: {quality['repayment_count']} | source system: {control['repayment_count']}")
    print(f"  total: {quality['repayment_total']:,} | source system: {int(control['repayment_total']):,}")
    print(f"  unknown installments: {quality['unknown_installments']}")
    print(f"  non-positive amounts: {quality['non_positive_amounts']}")


if __name__ == "__main__":
    main()
