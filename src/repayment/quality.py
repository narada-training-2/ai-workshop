"""Data quality report for delivered repayments."""
from __future__ import annotations

from pathlib import Path

from repayment.load import (
    DATA_DIR,
    Installment,
    Repayment,
    load_installments,
    load_repayments,
)


def build_quality_report(installments: list[Installment], repayments: list[Repayment]) -> dict:
    known = {i.installment_id for i in installments}
    return {
        "repayment_count": len(repayments),
        "repayment_total": sum(r.amount for r in repayments),
        "unknown_installments": [
            r.repayment_id for r in repayments if r.installment_id not in known
        ],
        "non_positive_amounts": [r.repayment_id for r in repayments if r.amount <= 0],
    }


def quality_report_from_files(data_dir: Path = DATA_DIR) -> dict:
    return build_quality_report(load_installments(data_dir), load_repayments(data_dir))
