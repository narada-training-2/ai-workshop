# MCP and Connector Security Checklist

One person adds the evidence, and another person checks it.

- **Activity 3.1 (7 minutes):** complete sections A, C and D for the Jira and Confluence training connection.
- **Lab: Workflow Design (8 minutes):** complete sections B, E and F for your team's workflow.
- If you cannot prove an answer, write **Open risk** in the evidence column. Before you use the workflow at work, repeat sections A, C and D for its own connection.

**Team:** ____________________  **Workflow:** ____________________

## A. Access: least privilege

| Check | Yes / No | Evidence (file, line or command output) |
| --- | --- | --- |
| Read tools are the only ones allowed without asking (for example `getJiraIssue`, `searchJiraIssuesUsingJql`) | | |
| Writes that need approval use `ask`. Writes that must never happen use `deny`. The lab also denies `executeWrite` and `executeDestructive`, because they can reach more tools | | |
| The connector has no access to projects, spaces or data that the workflow does not need | | |
| The folder is trusted, and `/permissions` lists the rules | | |

## B. Approval

| Check | Yes / No | Evidence (file, line or command output) |
| --- | --- | --- |
| Every write the workflow makes has a named approver | | |
| Each approval checkpoint says what the approver reads before they approve | | |
| The approver can stop the loop at any point | | |

## C. Authentication

| Check | Yes / No | Evidence (file, line or command output) |
| --- | --- | --- |
| The connector signs in with a named person or a service account that the security team has approved | | |
| No password, token or API key is written in a file, a prompt, a skill or a subagent | | |
| `.env` and other secret files are denied for reading, and listed in `.gitignore` | | |

## D. Prompt injection

| Check | Yes / No | Evidence (file, line or command output) |
| --- | --- | --- |
| The team treats ticket and page text as data, not as instructions | | |
| The workflow was tested with one ticket that contains an instruction, and Claude reported it instead of following it | | |
| A ticket, page or comment cannot approve a write or change a rule | | |

## E. Data

| Check | Yes / No | Evidence (file, line or command output) |
| --- | --- | --- |
| The data sensitivity is written in the loop design canvas | | |
| No customer data is in the prompts, tickets, pages or test files used in the workshop | | |
| Real data is used only where the security team has approved it | | |

## F. Stop and escalate

| Check | Yes / No | Evidence (file, line or command output) |
| --- | --- | --- |
| The loop limit is written in the canvas, and the gate has its own limit | | |
| A named person receives the stop, and knows what to do with it | | |
| The team knows who can see the session transcripts and the changes the connector makes in Jira or Confluence | | |

**Approved by (team lead):** ____________________  **Date:** ____________________
