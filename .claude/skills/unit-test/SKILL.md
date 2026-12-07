---
name: unit-test
description: Write and run unit tests for one function or module. Use when asked to unit test code or to reproduce a bug in a single function. Not for flows across modules.
---

# Unit test

Target: $ARGUMENTS
If no target is given above, use the one named in the request.

1. Read the code under test and the nearest CLAUDE.md files.
2. Add tests to `tests/unit/test_<module>.py`. If the file already exists, read it first and add to it with Edit. Never replace it with Write, because that deletes the tests in it. Create small objects in the test and read no files.
3. Cover the normal case, each boundary and each edge case from the request. When reproducing a bug, write the failing test first and show that it fails for the reported reason.
4. Run `python -m pytest tests/unit`.
5. Report the cases covered, the command output, and the number of tests before and after. It must not go down. Never weaken, skip or delete a test to make it pass.
