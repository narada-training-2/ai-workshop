import csv
from datetime import date
from pathlib import Path

from repayment.report import overdue_report_from_files

REFERENCE = Path(__file__).with_name("expected_overdue_report.csv")


def test_overdue_report_matches_reference():
    with REFERENCE.open(encoding="utf-8", newline="") as handle:
        expected = [
            {key: value if key == "loan_id" else int(value) for key, value in row.items()}
            for row in csv.DictReader(handle)
        ]
    assert overdue_report_from_files(date(2026, 11, 30)) == expected
