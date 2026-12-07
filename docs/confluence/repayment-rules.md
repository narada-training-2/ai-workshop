# Repayment rules for the overdue report (training)

All data in this space is synthetic. Amounts are whole rupiah. Dates are YYYY-MM-DD. The report date in the workshop is 2026-11-30.

## Business Rules

1. An installment is **paid** when its repayments up to and including the report date cover the full amount due.
2. The **outstanding amount** is the amount due minus those repayments, and never below zero.
3. An installment is **overdue** when it is not paid and its due date is before the report date. On the due date itself it is not overdue.
4. **Days past due (DPD)** is the number of days between the due date and the report date. It is 0 when the installment is paid or not overdue.
5. A repayment delivered more than once, with the same `repayment_id`, is **one payment**.
6. The overdue report has one row per loan with at least one overdue installment, highest DPD first, then by `loan_id`.

## DPD Buckets

| Days past due | Bucket |
| --- | --- |
| 0 | `current` |
| 1 to 30 | `1-30` |
| 31 to 60 | `31-60` |
| 61 to 90 | `61-90` |
| More than 90 | `90+` |
