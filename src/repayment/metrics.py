"""Installment calculations. All amounts are whole rupiah."""
from __future__ import annotations

from datetime import date

from repayment.load import Installment, Repayment


def paid_amount(installment: Installment, repayments: list[Repayment], as_of: date) -> int:
    """Total paid for the installment up to and including the report date."""
    return sum(
        r.amount
        for r in repayments
        if r.installment_id == installment.installment_id and r.paid_on <= as_of
    )


def outstanding_amount(installment: Installment, repayments: list[Repayment], as_of: date) -> int:
    """Amount still to be paid, never below zero."""
    return max(installment.amount_due - paid_amount(installment, repayments, as_of), 0)


def is_paid(installment: Installment, repayments: list[Repayment], as_of: date) -> bool:
    return outstanding_amount(installment, repayments, as_of) == 0


def days_past_due(installment: Installment, repayments: list[Repayment], as_of: date) -> int:
    """Days since the due date, or 0 when the installment is paid or not yet late."""
    if is_paid(installment, repayments, as_of):
        return 0
    return max((as_of - installment.due_date).days, 0)
