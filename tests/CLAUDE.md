# Rules for Tests

- `unit/`: one function, with small objects created in the test. No files.
- `integration/`: the flow from the CSV files in `data/` to a report or an API response. Use FastAPI's `TestClient`, never a running server, and check the status code and the JSON.
- Name files `test_<module>.py` and name each test after the behaviour it proves.
- Use the fixed report date `date(2026, 11, 30)` unless the test is about another date.
- Add to existing test files and never replace them. The number of tests must not go down.
- Never weaken, skip or delete a test to make it pass.
- Never edit `expected_overdue_report.csv`. Finance confirmed it.
