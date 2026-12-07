"""Load the synthetic loan data from CSV files."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


@dataclass(frozen=True)
class Loan:
    loan_id: str
    customer_ref: str
    product: str


@dataclass(frozen=True)
class Installment:
    installment_id: str
    loan_id: str
    due_date: date
    amount_due: int


@dataclass(frozen=True)
class Repayment:
    repayment_id: str
    installment_id: str
    paid_on: date
    amount: int


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load_loans(data_dir: Path = DATA_DIR) -> list[Loan]:
    return [Loan(**row) for row in _rows(data_dir / "loans.csv")]


def load_installments(data_dir: Path = DATA_DIR) -> list[Installment]:
    return [
        Installment(
            installment_id=row["installment_id"],
            loan_id=row["loan_id"],
            due_date=date.fromisoformat(row["due_date"]),
            amount_due=int(row["amount_due"]),
        )
        for row in _rows(data_dir / "installments.csv")
    ]


def load_repayments(data_dir: Path = DATA_DIR) -> list[Repayment]:
    """Return every delivered row, including rows delivered more than once."""
    return [
        Repayment(
            repayment_id=row["repayment_id"],
            installment_id=row["installment_id"],
            paid_on=date.fromisoformat(row["paid_on"]),
            amount=int(row["amount"]),
        )
        for row in _rows(data_dir / "repayments.csv")
    ]


def unique_repayments(repayments: list[Repayment]) -> list[Repayment]:
    """Keep the first row for each repayment_id."""
    unique: dict[str, Repayment] = {}
    for repayment in repayments:
        unique.setdefault(repayment.repayment_id, repayment)
    return list(unique.values())
