# CLAUDE.md Template

**Team:** ____________________  **Repository:** ____________________

Aim for under 200 lines. Include what Claude cannot find in the code, and leave out what it can, such as the folder layout.

## 1. Three Rules and Their Mechanisms

| # | Rule | How do you check that it was followed? | CLAUDE.md, skill, permission rule or hook? |
| --- | --- | --- | --- |
| Example | Run `python -m pytest` before you commit | The test output is shown | CLAUDE.md. Use a hook if it must always run |
| 1 | | | |
| 2 | | | |
| 3 | | | |

Add only the rules whose mechanism is CLAUDE.md to the file in section 3. Plan where the other rules will go.

## 2. Check by Another Team

- [ ] Every rule can be checked.
- [ ] Every mechanism fits: guidance in CLAUDE.md, a procedure in a skill, and enforced rules in permission rules or hooks.
- [ ] No rules contradict each other.
- [ ] There are no secrets, customer data or details that Claude can find in the code.

**Checked by:** ____________________

## 3. File to Copy

Save this as `CLAUDE.md` in your repository after your team's normal review. Replace the parts in [brackets], and delete what you do not need.

```markdown
# [Project name]

[One sentence: what the project does.]

## Commands

- All tests: `[command]`
- Fast tests: `[command]`
- [Another command Claude cannot guess]: `[command]`

## Conventions

- [A checkable rule that is different from the usual practice]

## Gotchas

- [Something that a new colleague often gets wrong]
- [Where to find the business rules]
```
