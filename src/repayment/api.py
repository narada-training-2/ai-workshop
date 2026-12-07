"""HTTP API for the reports. It contains no calculations of its own.

Start it with: python -m uvicorn repayment.api:app --app-dir src --reload
"""
from datetime import date

from fastapi import FastAPI
from pydantic import BaseModel

from repayment.quality import quality_report_from_files
from repayment.report import overdue_report_from_files

app = FastAPI(title="Repayment Pipeline")


class OverdueLoan(BaseModel):
    loan_id: str
    overdue_installments: int
    overdue_amount: int
    max_days_past_due: int


class QualityReport(BaseModel):
    repayment_count: int
    repayment_total: int
    unknown_installments: list[str]
    non_positive_amounts: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/reports/overdue", response_model=list[OverdueLoan])
def overdue_report(as_of: date) -> list[dict]:
    """Overdue loans on the report date, for example ?as_of=2026-11-30."""
    return overdue_report_from_files(as_of)


@app.get("/reports/quality", response_model=QualityReport)
def quality_report() -> dict:
    return quality_report_from_files()
