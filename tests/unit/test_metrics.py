from datetime import date

from repayment.load import Installment, Repayment
from repayment.metrics import days_past_due, outstanding_amount

AS_OF = date(2026, 11, 30)
INSTALLMENT = Installment("I-1", "LN-1", date(2026, 11, 15), 500_000)


def test_unpaid_installment_counts_days_since_due_date():
    assert days_past_due(INSTALLMENT, [], AS_OF) == 15


def test_fully_paid_installment_is_not_past_due():
    paid = [Repayment("R-1", "I-1", date(2026, 11, 14), 500_000)]
    assert days_past_due(INSTALLMENT, paid, AS_OF) == 0


def test_unpaid_installment_is_fully_outstanding():
    assert outstanding_amount(INSTALLMENT, [], AS_OF) == 500_000


def test_partly_paid_installment_stays_past_due():
    partial = [Repayment("R-1", "I-1", date(2026, 11, 14), 200_000)]
    assert days_past_due(INSTALLMENT, partial, AS_OF) == 15
    assert outstanding_amount(INSTALLMENT, partial, AS_OF) == 300_000
