-- The query Finance uses for its own overdue list. SQLite syntax, parameter :as_of.
WITH payments AS (
    SELECT DISTINCT repayment_id, installment_id, paid_on, amount
    FROM repayments
),
paid AS (
    SELECT installment_id, SUM(amount) AS paid_amount
    FROM payments
    WHERE paid_on <= :as_of
    GROUP BY installment_id
),
late AS (
    SELECT
        i.loan_id,
        i.amount_due - COALESCE(p.paid_amount, 0) AS outstanding,
        CAST(julianday(:as_of) - julianday(i.due_date) AS INTEGER) AS days_late
    FROM installments AS i
    LEFT JOIN paid AS p ON p.installment_id = i.installment_id
    WHERE i.due_date < :as_of
)
SELECT
    loan_id,
    COUNT(*) AS overdue_installments,
    SUM(outstanding) AS overdue_amount,
    MAX(days_late) AS max_days_past_due
FROM late
WHERE outstanding > 0
GROUP BY loan_id
ORDER BY max_days_past_due DESC, loan_id;
