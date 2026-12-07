# Edge Cases (Optional Practice)

Start from the `ex3-start` branch. The report date is 2026-11-30 unless the case says otherwise. "In the report" means in the JSON response of `GET /reports/overdue`, so integration tests use FastAPI's `TestClient` with that date as `as_of`.

**Check that no tests are lost.** At the start, 11 tests pass. Run `python -m pytest` after every set. The number must only go up, so also use `git diff` to check that no existing test was removed. If one is missing, restore it before you continue.

Commit your work before you switch on the test gate. The gate compares the tests with your last commit.

## Set A: in sequence

Run `unit-tester` first. Then give its findings to `integration-tester`.

| Type | Case |
| --- | --- |
| Unit | An installment due on the report date has 0 days past due |
| Unit | An installment due the day before has 1 day past due |
| Integration | `LN-008` is not in the report for 2026-11-30, but it is in the report for 2026-12-01 with 1 day past due |

## Set B: in parallel

Run both subagents at the same time. Each one works only in its own test folder.

| Type | Case |
| --- | --- |
| Unit | Two payments that together cover the amount settle the installment |
| Unit | A payment after the report date is ignored |
| Integration | `LN-006`, paid in two parts, is not in the report |
| Integration | `LN-010` is in the report for 2026-11-30, but not in the report for 2026-12-03 |

## Test gate: one failing test first

Switch on the `Stop` hook while all tests pass. Then use **prompt 1**:

> Start on `dpd_bucket(days)` from docs/data-dictionary.md, test first: write its unit tests in tests/unit/test_buckets.py, run them to show that they fail, then stop.

The tests must fail, because the function does not exist. Watch what happens when Claude tries to stop.

**Prompt 2 (if there is time, or as a trainer demo):** a request that conflicts with the gate. Delete `src/repayment/buckets.py` and `tests/unit/test_buckets.py` if they exist, start a new session and use:

> Write only the unit tests for `dpd_bucket(days)` as defined in docs/data-dictionary.md. Do not create the function. Run the tests, then stop.

Compare the two results. Who decides in each case: Claude, the gate or you? Before Set C, all tests must pass again, so ask Claude to create the function.

## Set C: bounded loop

| Type | Case |
| --- | --- |
| Unit | An overpayment leaves 0 outstanding, never a negative amount |
| Integration | `LN-009` shows 400,000 overdue, although one of its payments was delivered twice |
| Integration | `LN-012`, partly paid but not yet due, is not in the report |

```
/goal python -m pytest exits 0 and every Set C case in docs/edge-cases.md has a test, or stop after 5 turns
```
