# Hook and Permission Rules: Design First

On `capstone-start`, the test gate and the Jira and Confluence rules are already on. Adapt them to your workflow.

| Question | Your answer |
| --- | --- |
| Which command proves the work is correct? (under 60 seconds) | |
| After how many blocks does a person decide? (`MAX_BLOCKS`) | |
| Which commands or tools may run without asking? (`allow`) | |
| Which actions need a person's approval each time? (`ask`) | |
| What must never happen? (`deny`) | |

A denied action cannot be approved at a prompt. Use `ask` if a person should decide.

Then:

1. **Commit your work and run the tests. They must pass before you continue.** The gate compares the test names with your last commit.
2. In `.claude/hooks/stop_gate.py`, set `TEST_ARGS`, `TIMEOUT_SECONDS` and `MAX_BLOCKS` if you need to. Keep the default test command if it fits your task.
3. Edit `.claude/settings.json`. Check the rules with `/permissions` and the hook with `/hooks`.
4. Test one `ask` rule and one `deny` rule before you rely on them.
