# Repayment Pipeline

Turns loan CSV files into an overdue report and a data quality report, and serves them through FastAPI. Python 3.12 or later.

## Commands

- All tests: `python -m pytest`
- Unit tests only: `python -m pytest tests/unit`
- Show both reports: `python scripts/run_report.py`
- Start the API: `python -m uvicorn repayment.api:app --app-dir src --reload`

Run all tests before committing.

## Conventions

- Use type hints on public functions. Do not add packages beyond `requirements.txt`.
- In SQL, list the columns and use query parameters for values. Never use `SELECT *`.
- Change only what the task needs.

## Gotchas

- Business rules are in `docs/data-dictionary.md`. Read it before changing a calculation.
- `GET /reports/overdue` needs an `as_of` date. The workshop uses `2026-11-30`.
- `sql/overdue_report.sql` is the query Finance uses. Use it as a second opinion on the overdue report.

## Review checklist

- The cause is explained with evidence from the code or data.
- A test fails without the change and passes with it.
- No unrelated changes, secrets or customer data.
