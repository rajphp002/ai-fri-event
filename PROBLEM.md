# Problem statement: Centralized Policy Inventory and Compliance Management

Source: AI Hackathon event

Large organizations with extensive policy frameworks struggle to keep policy inventories up to date, accurate and accessible. Multiple departments create and revise policies using disparate tools and storage systems. Compliance and audit teams need reliable visibility into policy versions, change history and approval records, but today this relies on manual cross-checking and documentation, which is slow and error-prone.

| Current challenge | Business / delivery impact |
|---|---|
| Fragmented policy repositories with inconsistent version control | Confusion and errors in policy enforcement |
| Manual tracking of changes and approvals | More audit preparation time and compliance risk |
| Duplicate work across departments maintaining similar policies | Wasted resources and inefficiencies |
| Limited transparency and traceability in policy management | Reduced stakeholder trust and more governance risk |

## Business objective
A centralized AI-powered policy inventory that streamlines governance, reduces duplication, and makes policy information quick to retrieve for audits and reviews.

## Users / personas
- **Compliance and audit teams:** need versions, change history and approval records.
- **Departments (policy authors):** create and revise policies.
- **Policy approvers:** review and approve or reject changes.
- **Executives:** need a reporting dashboard showing compliance status, overdue reviews, pending approvals and risk by department.

## Inputs and data provided
No dataset is provided; synthetic or anonymized data is allowed and must be relevant and good quality.
- **Documents:** structured and unstructured policies in formats such as PDF, Word and HTML.
- **Metadata:** including version, author, approval status and timestamps.
- **Sources:** document management platforms and manual input.
- **Volume:** hundreds to low thousands of policies.
- **Preprocessing:** extract text and metadata, normalize formats, detect duplicates.

## Expected output
An intuitive web application with:
- Centralized policy repository
- AI-assisted duplication detection
- Version tracking and change logs
- Approval workflows
- Search and filter
- Audit-ready reporting

**Deliverables:** functional prototype, detailed user instructions, integration documentation.

**The demo must highlight:** ease of policy retrieval, audit trail visibility, reduction of manual errors.

Creative solutions that fit the problem and objectives are welcome.

## Solution requirements
| Focus | What the solution must do |
|---|---|
| Version control | Keep every version. Only one is in force at a time, and any two can be compared. |
| Audit traceability and reporting | Record who did what, when and why. Export an audit report for any policy or period. |
| Approvals and timestamps | Decide each change automatically with fixed rules; authors cannot approve. The server timestamps every step. |
| Retention period | Give each policy a retention period and review date, and flag what is due. Nothing is deleted without approval, or while on legal hold. |
| Ease of use | Find any policy with a plain-language question or filters. Each persona sees only what they need. |
| Scalability | Handle low thousands of policies. New departments and document sources plug in without a redesign. |
| Security | Role-based access enforced on the server, encrypted data, and an audit log that reveals tampering. |

## Proposed solution: PolicyIQ
Most repositories show what a policy says today. Auditors also ask **what it said on a given date, who approved it, and what changed since**. This solution answers all three, with sources.

1. **Ask any date:** "What was our password rule on 12 March?" returns the version in force that day, its approver and the exact clause.
2. **Change Guard:** AI explains in plain language what a revision changes, whether it weakens a control, and which other policies it duplicates or contradicts. Fixed rules then approve, reject or hold it automatically.
3. **Policy Passport:** one timeline per policy with its versions, approvals, timestamps and retention countdown. Each audit entry is cryptographically linked to the one before it, so tampering shows.
4. **Executive view:** live compliance status by department, with a short AI briefing. Every figure opens the records behind it.

**Demo story:** an author uploads a revision that quietly weakens a control. Change Guard flags it, finds a near-duplicate in another department and rejects it; a corrected version is approved, the executive dashboard updates, and an auditor exports the full history.

## Constraints (security, privacy, compliance)
- Comply with industry-specific regulatory requirements and internal audit policies (none are named).
- Secure access controls and data encryption.
- Comply with data security and retention policies.
- Integrate with document management systems via available APIs.
- Maintain a clear audit trail of changes and approvals.
- Essential features only, with an intuitive UI, deliverable within 15 hours. `CLAUDE.md` plans for 4 hours.

## Expected business impact
- Fewer policy enforcement errors
- Less audit preparation time and compliance risk
- Less duplicate work across departments
- Greater stakeholder trust and lower governance risk
- A scalable framework for enterprise-wide policy governance

No numeric targets are given.

## Judging criteria
Not stated in the source. Add them here if the organizers share them.
