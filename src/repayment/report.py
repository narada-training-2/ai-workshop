"""Build the overdue report: one row per loan with at least one overdue installment."""
from __future__ import annotations

from datetime import date
from pathlib import Path

from repayment.load import (
    DATA_DIR,
    Installment,
    Loan,
    Repayment,
    load_installments,
    load_loans,
    load_repayments,
    unique_repayments,
)
from repayment.metrics import days_past_due, outstanding_amount


def build_overdue_report(
    loans: list[Loan],
    installments: list[Installment],
    repayments: list[Repayment],
    as_of: date,
) -> list[dict]:
    payments = unique_repayments(repayments)
    rows = []
    for loan in loans:
        overdue = [
            (days_past_due(i, payments, as_of), outstanding_amount(i, payments, as_of))
            for i in installments
            if i.loan_id == loan.loan_id and days_past_due(i, payments, as_of) > 0
        ]
        if overdue:
            rows.append(
                {
                    "loan_id": loan.loan_id,
                    "overdue_installments": len(overdue),
                    "overdue_amount": sum(amount for _, amount in overdue),
                    "max_days_past_due": max(days for days, _ in overdue),
                }
            )
    return sorted(rows, key=lambda row: (-row["max_days_past_due"], row["loan_id"]))


def overdue_report_from_files(as_of: date, data_dir: Path = DATA_DIR) -> list[dict]:
    return build_overdue_report(
        load_loans(data_dir), load_installments(data_dir), load_repayments(data_dir), as_of
    )
