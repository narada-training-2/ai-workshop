# Loop Design Canvas

**Team:** ____________________  **Date:** ____________________

Use synthetic data only. Fill in every field before you build.

| Field | Your design |
| --- | --- |
| **Task, spec and goal:** what is the task, which 3 to 5 checkable lines make up the spec, and what is true when it is done? | |
| **Current steps:** what do people do today, how often, and how long does it take? | |
| **Data:** what goes in, and how sensitive is it? | |
| **Skills and subagents:** who or what does each step? Name the main session, the producer and the critic. | |
| **Permissions:** what do you allow, ask about and deny? | |
| **Loop limit:** when does the loop stop, even without success? | |
| **Test gate:** which command must pass? | |
| **Approval checkpoints:** who approves what, based on which evidence? | |

Write the spec lines into `spec.md` in the repository root, so that the producer and the critic can both read them. A good spec line can be checked, for example "A new test fails without the change" or "No existing test is removed".

## Steps in the New Workflow

| # | Step | Person, skill or subagent | How is it checked? |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |

## Permission Check

- `ask`: an action that needs approval each time. Claude Code asks a person first.
- `deny`: an action that must never happen. Claude Code blocks it, so nobody can approve it at a prompt.

## Result of the First Run

| Question | Answer |
| --- | --- |
| Did the workflow reach its goal or its limit? | |
| What was the test result? | |
| What did a person approve or reject, and why? | |

## Prompt for the Main Session

Fill in the brackets and paste it into the main session:

```text
Read spec.md. Start the [producer name] subagent to do the task. Then start the [critic name] subagent on review.diff, and check the result against spec.md. Repeat for 2 rounds at most. After each round, tell me the critic's result and what changed.
```
