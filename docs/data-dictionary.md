# Data Dictionary

All data is synthetic. Amounts are whole rupiah and dates are `YYYY-MM-DD`. The report date in the workshop is **2026-11-30**.

## Tables

### loans

| Column | Meaning |
| --- | --- |
| `loan_id` | Unique loan, for example `LN-001` |
| `customer_ref` | Synthetic customer reference |
| `product` | `paylater` or `personal_loan` |

### installments

| Column | Meaning |
| --- | --- |
| `installment_id` | Unique installment, for example `I-001-1` |
| `loan_id` | The loan it belongs to |
| `due_date` | Last day to pay without being late |
| `amount_due` | Full amount of the installment |

### repayments

| Column | Meaning |
| --- | --- |
| `repayment_id` | Identifies one payment. The source system can deliver the same payment more than once |
| `installment_id` | The installment that was paid |
| `paid_on` | Date of the payment |
| `amount` | Amount paid, which can be less than the full installment |

### control_totals

One row with `repayment_count` and `repayment_total`, as reported by the source system. Each payment is counted once.

## Business Rules

1. An installment is **paid** when its repayments up to and including the report date cover the full amount due.
2. The **outstanding amount** is the amount due minus those repayments, and never below zero.
3. An installment is **overdue** when it is not paid and its due date is before the report date. On the due date itself it is not overdue.
4. **Days past due (DPD)** is the number of days between the due date and the report date. It is 0 when the installment is paid or not overdue.
5. A repayment delivered more than once, with the same `repayment_id`, is **one payment**.
6. The overdue report has one row per loan with at least one overdue installment, highest DPD first, then by `loan_id`.

## API

| Endpoint | Returns |
| --- | --- |
| `GET /health` | `{"status": "ok"}` |
| `GET /reports/overdue?as_of=2026-11-30` | The overdue report as a JSON list. A missing or invalid date gives status 422 |
| `GET /reports/quality` | The data quality report as JSON |

The API in `src/repayment/api.py` only returns the reports. All business rules stay in the other modules.

## DPD Buckets

| Days past due | Bucket |
| --- | --- |
| 0 | `current` |
| 1 to 30 | `1-30` |
| 31 to 60 | `31-60` |
| 61 to 90 | `61-90` |
| More than 90 | `90+` |

Negative days are invalid and raise a `ValueError`. The function is `dpd_bucket(days)` in `src/repayment/buckets.py`. It does not exist until the `ex4-start` branch.
