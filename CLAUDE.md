# AI Solution Challenge: working instructions

We have **4 hours** to build a working AI solution for a problem revealed at the event.

## Read first
1. `docs/PROBLEM.md`: the actual problem. If it is empty, ask for it.
2. `HACKATHON_PROMPT.md`: the process to follow (analyze, design, prioritize, implement, validate, demo).
3. `docs/PLAYBOOK.md`: timeline, P0/P1/P2 scope and cut order.
4. `AGENTIC_ENGINEERING_BLUEPRINT.md`: full architecture reference, kept outside this public repo; skip if absent. Consult the relevant section; it is a ceiling, not a checklist.

## What to maximize
1. Business problem relevance
2. Working end-to-end functionality
3. Genuine AI capabilities
4. Demonstrable business impact
5. UI/UX quality
6. Reliability during the live demo

## Priority
Working end-to-end demo > depth in one workflow > polish > extra features.
Use the simplest architecture that solves the problem; a single agent is fine if it is enough.
When the blueprint and the clock conflict, pick the simpler option and note it in `docs/DECISIONS.md`.
Ask only essential clarification questions. Keep documentation short.
Fix critical errors before adding features.
Mock an integration only when the real system or credentials are unavailable, and label it as mocked in the UI and demo notes.

## Hard rules
- All models come from `backend/llm/factory.py`. Model IDs live only in `backend/llm/registry.py`.
- Use only inventory models. Never guess a corrected ID; run `python -m scripts.check_models`.
- Secrets only in `.env`. Never print, hardcode or commit them.
- SSL verification stays on. `--insecure` exists only in `test_model.py` for diagnostics.
- No fake agents. The UI shows only real backend events.
- Agents act only through bounded tools; no raw shell, filesystem or database access.
- Consequential actions need human approval. Loops and retries are bounded.
- Security is enforced in code, never by prompt alone.
- No silent failures.

## Dependencies
Decide them from `docs/PROBLEM.md`, not in advance. `requirements.txt` is the core;
for anything else, uncomment it in `requirements-optional.txt`, say which problem need
it serves, and log it in `docs/DECISIONS.md`.

## MCP: decide from the problem
- **Use MCP** (FastMCP) if agents call external systems, the same tools serve several agents or clients,
  or the problem or judging criteria ask for it.
- **Skip MCP** otherwise. Use plain typed Python functions with the same validation, permissions,
  audit logging and human approval. Do not describe them as MCP.
- This rule overrides the MCP requirements in the blueprint. Log the choice in `docs/DECISIONS.md`.

## Stack
Python (3.13 in `.venv`), FastAPI, Pydantic v2, LangGraph, SQLite.
ChromaDB and NetworkX only when the problem needs retrieval or graph reasoning.
Frontend: React, TypeScript, Vite, Tailwind, shadcn/ui, React Flow, Recharts, SSE.

## Layout
    backend/api          HTTP and SSE endpoints
    backend/agents       one file per agent
    backend/workflows    LangGraph graphs and typed state
    backend/llm          factory and registry
    backend/mcp_server   only if MCP is used (not named `mcp`: that shadows the package)
    backend/retrieval    ingestion, hybrid search, graph
    backend/guardrails   validation, PII, permissions
    backend/storage      SQLite, audit log, checkpoints
    frontend             React app
    data                 documents, sqlite, chroma

## Commands
    source .venv/bin/activate
    pytest -q
    uvicorn backend.api.main:app --reload
    python test_model.py

## How to work
- Small vertical slices; run something after each one.
- Test with mocked LLMs where possible; commit after each working slice if git is set up.
