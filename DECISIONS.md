# Decisions and cuts
Record what was chosen, simplified or skipped, and why. Useful for the presentation.

## Design
- **No MCP:** agents don't call external systems, and no tools are shared between clients. The document system import is ordinary backend code. Plain typed functions are simpler.
- **SQLite plus ChromaDB (user instruction, 4 Dec 2026):** SQLite holds users, records, audit log, file paths, clause text and the keyword index; ChromaDB (`data/chroma`, telemetry off) holds clause vectors with their metadata. SQLite filters by date and access first and stays the source of truth. This replaces the earlier choice to keep vectors in SQLite.
- **ISO/IEC 27001:2022 as the compliance reference:** the problem names no regulation.
- **Document management system is mocked:** no real system or credentials are available.

## Hybrid retrieval (user instruction, 4 Dec 2026)
| Store | Holds | Source of truth? |
|---|---|---|
| SQLite | Documents, versions, approvals, audit log, hashes, metadata, chunk text | Yes |
| SQLite FTS5 | Keyword index over chunks | No, derived |
| ChromaDB | Chunk embeddings and chunk metadata | No, can be rebuilt from SQLite |
| Local files (`data/vault`) | Original documents, encrypted | Yes, for the files |

- **Search:** SQLite applies metadata and access filters first; FTS5 and ChromaDB then rank only those versions, and the two rankings are combined with Reciprocal Rank Fusion. The language model is used for comparison and analysis, not for storage or filtering.
- **Duplicates:** a hash of the text (ignoring spacing) and of the file. Ingestion is refused if it matches any version that is not rejected, including the same content in another file format. Going back to an earlier, superseded version of the same document is allowed, and so is resubmitting rejected text. Similar but not identical documents are left to Change Guard.
- **Updates:** an update adds a version; earlier versions, files and chunks stay for history and dated questions.
- **Deletion is soft:** auditor only, with a reason, and refused on legal hold or during a running review. The document leaves search and answers and its chunks and vectors are removed; versions, files, approvals and audit entries are kept for retention. There is no undelete in the app.
- **Synchronisation:** SQLite changes first. If ChromaDB cannot be updated, the failure is logged, search still returns only what SQLite allows, and the next sync (start-up, **Synchronise**, or `scripts.reindex`) repairs it.
- **Chunking:** one chunk per clause by default, so references point to exact lines; `window` packs neighbouring clauses with overlap.

## Packages added to requirements.txt
| Package | Needed for |
|---|---|
| python-multipart | Policy file uploads |
| pypdf, python-docx, beautifulsoup4 | Reading PDF, Word and HTML policies |
| fpdf2 | PDF audit reports and sample policies |
| numpy | Similarity search for duplicates and questions |
| cryptography | Encrypting stored policy files |

## Cleanup (4 Dec 2026)
Removed the unused `langchain` package from `requirements.txt` (the code uses `langchain-openai` and `langgraph`), the empty MCP and documents folders, old database backups and the pre-event planning files.

## Environment
- `.venv` uses a Python 3.13 stored in `.python/`, because the system Python 3.12 and 3.13 installs on this machine are broken.

## Build
- **No human approval (user instruction, 4 Dec 2026):** overrides the CLAUDE.md rule on human approval. Code decides; the AI only reports findings; if the AI cannot review, the version is held. Consequence: a legitimate relaxation of a control is also rejected, and there is no override.
- **RAG:** documents are filtered by date, department and access first, then keyword (FTS5) and vector search are fused (RRF), and the best clauses pull in their whole policy. Quotes are verified before an answer is shown.
- **Models:** change analysis `genailab-maas-gpt-5.4`; overlap and answers `azure/genailab-maas-gpt-4.1`; briefing `gpt-4.1-mini`; embeddings `text-embedding-3-large`; fallback `gpt-5.4-mini`. IDs live in `backend/llm/registry.py`. Whisper is not needed.
- **PII:** regex redaction before model calls instead of Presidio.
- **UI:** Tailwind components written by hand; shadcn/ui and Framer Motion skipped.
- **Cut:** AI metadata suggestion on upload (the author types title, owner and retention).

## Known limits
- Line references count non-empty lines of the extracted text, not pages of the original file.
- Cutting entries off the end of the audit log is not detected; production needs the latest signature stored elsewhere.
- SQLite and ChromaDB hold policy text unencrypted for search; use an encrypted disk.
- The signing key is generated beside the database unless `APP_SECRET_KEY` is set.
- Sign-in lockout is per server process. Scanned PDFs are not read (no OCR).
- Rule checks cover common English wording; subtler weakening relies on the AI.
- **File path in SQLite:** `versions.file_path` holds the encrypted file's path relative to the data folder (e.g. `vault/<id>`). Older databases are migrated at start-up.

## Measured speed with ChromaDB (4 Dec 2026, synthetic vectors, excluding embedding API calls)
| Clauses (policies x clauses) | One search | Duplicate check on upload | Dashboard | First duplicate scan (bulk import) | Scan after one approval |
|---|---|---|---|---|---|
| 4,000 (200 x 20) | 0.03 s | 0.08 s | 0.02 s | 3.9 s | 0.22 s |
| 20,000 (1000 x 20) | 0.10 s | 0.34 s | 0.06 s | 92.7 s | 0.32 s |

Not measured with ChromaDB above 20,000 clauses.

- **Dashboard duplicate scan:** each policy is compared only with its 10 closest (plus any at 85% or more), and results are stored. The earlier all-pairs scan took 8.0 s on every dashboard view at 200 policies.
- **Trade-off:** the one-off scan after a bulk import is slower with ChromaDB (92.7 s against 45.9 s at 1,000 policies), and the test suite takes about 4 minutes instead of 1.
