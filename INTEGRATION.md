# PolicyIQ integration guide

## Document management systems
The included connector, `backend/services/dms_mock.py`, is a **mock** with synthetic data. A real connector is a module with:

    SOURCE = "sharepoint"                      # recorded on every imported policy
    def list_documents() -> list[dict]:
        # code, title, department, owner, retention_years, review_months, legal_hold,
        # versions (oldest first): number, effective_from (YYYY-MM-DD), author, approver,
        #                          note, file_name, data (bytes: .pdf, .docx or .html)

Run it with `import_documents(connector)` from `backend/services/importer.py`. Import is repeatable: a policy code already present is skipped, so updates to existing policies are not yet synchronised.

## HTTP API
Interactive reference: `/docs` while the server runs. Sign in with `POST /api/auth/login`; the session cookie authorizes later calls.

| Call | Purpose | Needs |
|---|---|---|
| GET /api/policies?q=&department=&flag=&doc_type=&mode= | Search and filter (mode: hybrid, semantic, keyword) | signed in; flag=deleted needs auditor |
| POST /api/search | Retrieval: documents with ranked chunks and source references | signed in |
| GET /api/policies/{id} | Passport: versions, approvals, findings | signed in |
| POST /api/policies | New policy (multipart) | author, own department |
| POST /api/policies/{id}/versions | Revision (multipart: file or text) | author, own department |
| GET /api/versions/{id}/events | Live review progress (server-sent events) | access to the version |
| POST /api/versions/{id}/review | Re-run a held review | author or auditor |
| POST /api/ask | Question as of a date | signed in |
| GET /api/dashboard, POST /api/briefing | Executive figures and briefing | executive or auditor |
| GET /api/audit, GET /api/report.pdf | Audit log and PDF report | auditor |
| POST /api/policies/{id}/legal-hold | Set or clear a hold | auditor |
| DELETE /api/policies/{id} (JSON: reason) | Soft delete a document | auditor |
| GET /api/index/status, POST /api/index/sync | Compare ChromaDB with SQLite, repair it | auditor |

### Retrieval
`POST /api/search`

    {"query": "reporting a lost laptop", "mode": "hybrid", "limit": 5,
     "filters": {"department": "IT", "doc_type": "pdf", "status": "in_force"}}

Filters (all optional): `department`, `document_id`, `code`, `doc_type` (pdf, docx, html, text), `owner`, `author`, `status` (in_force, in_review, superseded, rejected, any) or `as_of` (YYYY-MM-DD, the versions in force that day). Results never include versions the user may not read, or deleted documents.

Each result has `document_id`, `code`, `title`, `version`, `version_id`, `status`, effective dates, `file_name`, `content_hash`, `source_url` (the original file) and `chunks`, each with `text`, `reference` (such as "IT-001 v2, line 3"), `score` and its keyword and semantic ranks.

From Python, use `backend.services.documents` (`ingest_new`, `update`, `history`, `delete`) and `backend.retrieval.service.retrieve(user, SearchRequest(...))`.

A submission identical to an existing document is answered with status 409 and names the match.

## Models
All model calls go through `backend/llm/factory.py`. Change a model in `backend/llm/registry.py` or with an environment variable such as `LLM_MODEL_ANSWERER`.

## Before live use
Set `APP_SECRET_KEY`, create real users or connect single sign-on, serve over HTTPS, use an encrypted disk, back up `data/` (SQLite, ChromaDB, encrypted files and key), and confirm which regulations apply. Policy text is sent to the GenAI Lab models after pattern-based removal of emails, phone and ID numbers.
