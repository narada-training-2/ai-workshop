from datetime import date

from repayment.load import Installment, Repayment
from repayment.quality import build_quality_report

INSTALLMENTS = [Installment("I-1", "LN-1", date(2026, 11, 15), 500_000)]


def test_counts_and_totals_repayments():
    repayments = [
        Repayment("R-1", "I-1", date(2026, 11, 14), 300_000),
        Repayment("R-2", "I-1", date(2026, 11, 15), 200_000),
    ]
    report = build_quality_report(INSTALLMENTS, repayments)
    assert report["repayment_count"] == 2
    assert report["repayment_total"] == 500_000


def test_lists_repayment_for_unknown_installment():
    repayments = [Repayment("R-9", "I-404", date(2026, 11, 14), 100_000)]
    report = build_quality_report(INSTALLMENTS, repayments)
    assert report["unknown_installments"] == ["R-9"]
