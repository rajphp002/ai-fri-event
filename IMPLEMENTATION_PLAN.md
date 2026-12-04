# Implementation plan: PolicyIQ

A central policy inventory that shows what any policy says now, what it said on any past date, who approved it and what changed. AI reviews each revision and fixed rules in code approve or reject it, with no person in the loop. Requirements are in [PROBLEM.md](PROBLEM.md).

## Use cases
| # | Who | What they do | What they get |
|---|---|---|---|
| 1 | Author | Uploads a new policy or a revision | Text and metadata filled in automatically, with early warning of duplicates |
| 2 | Change Guard (automated) | Reviews a submission | Approves, rejects with reasons, or holds it if the AI cannot review it |
| 3 | Auditor | Asks "What was our password rule on 12 March?" | The version in force that day, its approver and the exact clause |
| 4 | Auditor | Exports a report for a policy or period | A PDF of versions, approvals, timestamps and log entries |
| 5 | Auditor | Checks retention | Policies due for review or past retention, and any on legal hold |
| 6 | Executive | Opens the dashboard | Compliance status, overdue reviews and pending approvals by department, with the records behind each figure |
| 7 | Anyone signed in | Searches and filters | Policies by keyword, department, status, owner or date |

## Architecture
![Architecture](diagrams/architecture.png)

- **Change Guard** is the only multi-step AI workflow. Two AI agents run in parallel: one explains the changes, the other looks for duplicates and contradictions. Code then verifies their quotes and decides.
- **Ask any date** uses code to select the versions in force on the date asked about. AI only writes the answer from those versions, and cites them.
- **Code, not AI,** handles version rules, permissions, retention dates and every dashboard figure.
- **Hybrid retrieval:** SQLite filters by metadata and access, FTS5 (keywords) and ChromaDB (meaning) rank the matching chunks, and Reciprocal Rank Fusion combines them. Results carry document, version and line references.
- **Scaling:** SQLite is the source of truth; ChromaDB holds the chunk vectors used for search and can be rebuilt from it; original files stay on local disk. See [measured speed](DECISIONS.md). Storage, search and document sources each sit behind an interface, so they can be replaced separately.

## Data flow
![Data flow](diagrams/data-flow.png)

"DMS" is the document management system. Every change writes a timestamped entry to the audit log. If the AI is unavailable, the revision is held and can be re-run; it is never approved unreviewed.

**Main records**
| Record | Holds |
|---|---|
| Policy | Title, department, owner, retention period, next review date, legal hold |
| Version | Number, text, file, author, status, in-force start and end dates |
| Approval | Version, approver (the automated reviewer or the imported record), decision, reason, time |
| Finding | Version, type (weaker control, duplicate, contradiction), quotes, explanation |
| Audit entry | Who, what, when, and a link to the previous entry |

**Version status:** in review → in force → superseded, or in review → rejected.

**Decision rules**
| Finding | Revision | New policy |
|---|---|---|
| Weakened control (code rules or AI) | Reject | - |
| Text instructing the AI | Reject | Reject |
| Duplicate or contradiction with another policy | Advice only | Reject |
| AI review did not complete, nothing blocking | Hold | Hold |
| None of these | Approve | Approve |

## Security
| Can they... | Author | Auditor | Executive |
|---|---|---|---|
| Read approved policies, past and present | Yes | Yes | Yes |
| Read drafts and rejected versions | Own department | Yes | No |
| Submit policies and revisions | Own department | No | No |
| Re-run a held review | Own department | Yes | No |
| Set legal hold, read and export the audit log | No | Yes | No |
| Delete a document, synchronise the search index | No | Yes | No |
| See the executive dashboard | No | Yes | Yes |

- **Access:** the server checks permissions on every request. Nobody can approve by hand, and authors cannot approve their own submission.
- **Sign-in:** users are stored in SQLite with salted scrypt password hashes, never the password. Repeated failures lock the account for a few minutes, and sessions use secure cookies that page scripts can't read.
- **Encryption:** policy files are encrypted before they are saved. SQLite and ChromaDB also hold policy text for search, so they need an encrypted disk (such as BitLocker). Deployment needs HTTPS.
- **Audit log:** entries can't be edited or deleted through the app. Each is signed and linked to the one before it, so a changed entry shows up in a check.
- **AI safety:** uploaded text is treated as untrusted. The AI can't approve, edit or delete anything, and findings with quotes not found in the source are dropped.
- **Uploads:** only PDF, Word and HTML are accepted, with a size limit. HTML is stored as plain text.
- **External data:** policy text is sent to the GenAI Lab models. The demo uses synthetic policies only.

## Compliance
The problem names no specific regulation, so the plan uses ISO/IEC 27001:2022 controls as a reference. The prototype **supports** these controls; it is not certified. Confirm the real regulations before any live use.

| Control | How the solution supports it |
|---|---|
| A.5.1 Policies for information security | Approval before a policy takes effect, and scheduled reviews |
| A.5.3 Segregation of duties | Authors cannot approve; the decision is made by fixed rules they cannot change from the app |
| A.5.15 Access control | Role permissions enforced on the server |
| A.5.33 Protection of records | Every version kept, with retention periods and legal hold |
| A.8.15 Logging | Signed, linked audit log |
| A.8.24 Use of cryptography | Encrypted policy files |

**Retention:** the prototype flags policies past their retention period and never destroys records. An auditor can delete a document with a reason, unless it is on legal hold: it leaves search, while versions, files, approvals and log entries are kept. Permanent destruction after retention is not built.

## Build plan
About 3.5 hours. Each step ends with something that runs.

| Step | Build | Time | Done when |
|---|---|---|---|
| 1 | Database, version rules, audit log, sign-in and roles; about 30 synthetic policies imported from the mocked document system | 35 min | Tests prove only one version is in force and a changed log entry is detected |
| 2 | Change Guard with automatic approve, reject and hold | 50 min | A revision that weakens a control is flagged, then rejected |
| 3 | Search and dated questions | 25 min | The same question gives different, correct answers for two dates |
| 4 | Web app: inventory, policy timeline, approval screen, questions | 60 min | The demo story works in the browser, with live Change Guard progress |
| 5 | Executive dashboard and PDF audit report | 20 min | Every figure opens its records, and the report downloads |
| 6 | Error handling, security tests, user guide, integration guide, demo rehearsal | 20 min | The demo story runs twice without a failure |

**P0 (must have):** everything above.
**P1 (if time allows):** AI briefing for executives, deletion with approval.
**P2 (later):** real document system connection, company single sign-on, email reminders.

**If behind schedule, cut in this order:** live progress display, dashboard charts (keep the figures), filters beyond department and status. Never cut the demo story.

## Status
Steps 1-6, the executive AI briefing, hybrid retrieval with duplicate detection, and auditor deletion (records kept) are built. Permanent destruction and the P2 items are not.
