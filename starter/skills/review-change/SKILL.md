---
name: review-change
description: "TODO: what this skill reviews, when Claude should use it, and whether it may edit files"
---

# Review change

Change to review: $ARGUMENTS
If nothing is named above, use the diff file named in the request. If there is none, review all uncommitted changes.

1. TODO: which rules and documents to read first. Start with `spec.md`
2. Find the change:
   - Diff file: TODO: how to review it without running commands
   - Uncommitted changes: TODO: how to find every change, including new files that `git diff` does not show, without opening secret files
3. TODO: how to check the change against each line of `spec.md` and against the business rules
4. TODO: which risks to look for in tests, permission rules and data
5. TODO: what each finding must include
6. TODO: what Claude must never do, and who makes the decision
