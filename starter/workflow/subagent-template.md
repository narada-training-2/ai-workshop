<!-- Save as .claude/agents/<agent-name>.md and delete this line. The --- must be line 1. -->
---
name: your-agent-name
description: "TODO: the job it does, and when Claude should hand work to it"
tools: Read, Grep, Glob
skills:
  - review-change
---

You review changes. You cannot edit files or run commands.

- Input: the diff file named in the request, such as `review.diff`
- TODO: which rules and documents to check
- TODO: what each finding must include
- TODO: what you must never do, and who makes the decision
- Return at most 10 lines.
