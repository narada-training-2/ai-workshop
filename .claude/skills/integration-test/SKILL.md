---
name: integration-test
description: Write and run integration tests for a flow across modules, such as from the CSV files to a FastAPI response. Use when asked to test an endpoint or a flow end to end. For one function, use unit-test.
---

# Integration test

Flow to test: $ARGUMENTS
If no flow is given above, use the one named in the request.

1. Trace the flow from its input to its output and list the modules involved.
2. Add tests to `tests/integration/test_<flow>.py`. If the file already exists, read it first and add to it with Edit. Never replace it with Write, because that deletes the tests in it.
3. Call the endpoint with FastAPI's `TestClient`. Do not start a server. Use the CSV files in `data/` without mocks, and check both the status code and the JSON.
4. Work out expected values from the data and the data dictionary, not from the current output.
5. Run `python -m pytest tests/integration`, then `python -m pytest`.
6. Report the cases covered, the command output, and the number of tests before and after. It must not go down. Never edit the reference file, and never weaken, skip or delete a test to make it pass.
