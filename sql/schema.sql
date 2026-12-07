-- SQLite syntax. Amounts are whole rupiah, dates are ISO text (YYYY-MM-DD).
CREATE TABLE loans (
    loan_id      TEXT PRIMARY KEY,
    customer_ref TEXT NOT NULL,
    product      TEXT NOT NULL
);

CREATE TABLE installments (
    installment_id TEXT PRIMARY KEY,
    loan_id        TEXT NOT NULL REFERENCES loans (loan_id),
    due_date       TEXT NOT NULL,
    amount_due     INTEGER NOT NULL
);

-- No primary key: the source system can deliver the same repayment_id more than once.
CREATE TABLE repayments (
    repayment_id   TEXT NOT NULL,
    installment_id TEXT NOT NULL,
    paid_on        TEXT NOT NULL,
    amount         INTEGER NOT NULL
);
