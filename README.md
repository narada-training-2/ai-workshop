# Repayment Pipeline: Workshop Lab

A small Python, FastAPI and SQL project for the Advanced Claude Workflows & Agentic AI workshop. All data is synthetic. It is simple on purpose, so you can focus on the techniques.

## Before the Workshop

Follow [docs/prework.md](docs/prework.md). Python 3.12 or later works. If you need help with Python, see [docs/python-setup.md](docs/python-setup.md).

## What It Does

```
data/*.csv -> load.py -> metrics.py -> report.py  -> api.py  GET /reports/overdue?as_of=2026-11-30
                      -> quality.py               -> api.py  GET /reports/quality
```

| Path | Content |
| --- | --- |
| `data/` | Loans, installments, repayments, and the control totals from the source system |
| `sql/` | Table definitions and the query Finance uses for its own overdue list |
| `src/repayment/` | Python code. `api.py` is the FastAPI app |
| `tests/` | Unit and integration tests |
| `scripts/` | Set-up check and a script that prints both reports |
| `docs/` | Data dictionary, guides and handouts. Later branches add the Jira tickets, the Confluence page and more handouts |
| `starter/` | Example settings, and later the starter skills and templates for Workflow Design (not on this branch) |
| `.claude/` | Claude Code settings. Later branches add skills, subagents and the test gate script |

Start Claude Code from a terminal where the virtual environment is active. Otherwise `python` may not find pytest and FastAPI.

```
python -m pytest
python scripts/run_report.py
```

One integration test fails at the start. That is part of the workshop.

## Starting Branches

Each part of the workshop has a clean starting point, so you can join again at any time. The short names, such as `ex2-start`, do not match the exercise numbers.

| Used in | Start from | New on this branch |
| --- | --- | --- |
| Activities 1.1 and 2.1 | `ex1-start` | No `CLAUDE.md` files and no permission rules |
| Lab: Troubleshooting Projects (Activity 2.2) | `ex2-start` | `CLAUDE.md` files and permission rules |
| Catching up | `ex3-start` | Overdue report fixed, two skills and two subagents |
| Activity 3.1 | `ex4-start` | Test gate, Jira and Confluence rules, the tickets and the Confluence page, and `dpd_bucket` |
| Lab: Workflow Design (Activity 4.1) | `capstone-start` | Same code as `ex4-start`, plus the starter skills, templates and two more handouts |

Leave Claude Code with `/exit` and save your work:

```
git add -A
git commit -m "Save my work"
```

If Git says there is nothing to commit, continue. Then switch to the next starting branch. This example is for Troubleshooting Projects:

```
git switch ex2-start
```

Your earlier work stays on the branch you left. Then start `claude` again.

Use the given branches as they are. Do not create your own branches and do not push; your commits stay on your computer.

Later branches contain answers to earlier activities, so look at them only when you need them.
