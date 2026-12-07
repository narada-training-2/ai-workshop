# Pre-work (45–60 minutes)

Please finish this at least three working days before the workshop, so there is time to fix problems. You do not need Claude Projects for this workshop.

## 1. Readiness Questionnaire

Complete the online questionnaire from your invitation.

## 2. Install the Tools

- **Git.** On Windows, install Git for Windows.
- **VS Code.** You can use Claude Code in the terminal or through this extension. Python comes in step 4.
- **Claude Code CLI.** Everyone needs it, because some features are available only in the CLI. Follow your company's instructions if it has its own installation process. Otherwise, use the [official set-up guide](https://code.claude.com/docs/en/setup).
- **Claude Code extension for VS Code.** Open the Extensions view (`Ctrl+Shift+X` on Windows and Linux, or `Cmd+Shift+X` on a Mac). Search for "Claude Code", check that the publisher is Anthropic, and install it if your company allows it. To use a CLI-only feature, run `claude` in VS Code's integrated terminal.

Open a new terminal, run `claude` and sign in with the company account that gives you access to Claude Code.

## 3. Get the Lab

Use a folder that is not synced by OneDrive or a similar service. Your trainer gives you either a repository link or a bundle file. With a link, run `git clone <link> repayment-pipeline`. With a bundle file, copy it into the folder, then run:

```
git clone repayment-pipeline.bundle repayment-pipeline
cd repayment-pipeline
git switch ex1-start
```

This guide is also in the lab as `docs/prework.md`. The handouts are in `docs/handouts/`. Each activity's branch adds the handouts and files it needs.

## 4. Set Up Python

Follow steps 1 to 4 in `docs/python-setup.md`. Python 3.12 or later works. The trainer uses Python 3.14.

With the virtual environment active, install the packages:

```
python -m pip install -r requirements.txt
```

**Activate the virtual environment in every new terminal before you start `claude`.** If you use the VS Code extension, open VS Code from that terminal with `code .` in the lab folder. Claude Code can then find the right Python.

Then start `claude` in the lab folder. If it asks whether you trust the folder, check that this is the folder from your trainer, then confirm. A trusted folder can run its own hooks and use its own `allow` rules. Leave with `/exit`.

## 5. Connect Jira and Confluence

You use Jira and Confluence in Activity 3.1. Both use the same Atlassian connection. Wait until the trainer confirms that your company has approved it. Then run this in the lab folder:

```
claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp
```

Start `claude`, run `/mcp`, choose `atlassian` and sign in through the browser with the account the trainer named. In the browser, choose the training site. The connection has the same Jira and Confluence permissions as your account. Use only the training project and the training page in the workshop, and do not change anything before the workshop.

If the connection is not approved, skip this step. The set-up check will then show a FAIL for the Atlassian server. The trainer expects this result, and you can read copies of the tickets and the page in the lab.

## 6. Check Your Set-up

```
python scripts/check_setup.py
```

Send the output to the trainer. It contains no names, email addresses or folder paths. The check also creates a practice `.env` file with fake values. Keep it for Activity 2.1.

One lab test fails at the start. That is part of the workshop.

## 7. List Two Repetitive Tasks

Write down two tasks that you or your team often repeat. Your team chooses from these lists in Workflow Design. Describe them in general terms, without customer data or confidential details.

| Task | How often? | Time each time | Data sensitivity |
| --- | --- | --- | --- |
| | | | |
| | | | |

## Check What You Know

Module 1 is a short refresher. If any of these questions are new to you, read the linked page:

- Where can a `CLAUDE.md` file be, and when does it load? ([Memory](https://code.claude.com/docs/en/memory))
- When would you use a skill instead of a `CLAUDE.md` rule? ([Skills](https://code.claude.com/docs/en/skills))
- What is a subagent? ([Subagents](https://code.claude.com/docs/en/sub-agents))

## What You Start From in Each Activity

The short branch names, such as `ex2-start`, do not match the exercise numbers. Follow this table and the slides. Later branches contain answers to earlier activities.

| Activity | Start from |
| --- | --- |
| Activities 1.1 and 2.1 | `ex1-start` |
| Lab: Troubleshooting Projects (Activity 2.2) | `ex2-start` |
| Activity 3.1 | `ex4-start` |
| Lab: Workflow Design (Activity 4.1) | `capstone-start` |

Before you change branches, leave Claude Code with `/exit` and save your work:

```
git add -A
git commit -m "Save my work"
```

If Git says there is nothing to commit, continue. Then use the `git switch` command on the activity's slide.

Use the given branches as they are. Do not create your own branches and do not push; your commits stay on your computer.
