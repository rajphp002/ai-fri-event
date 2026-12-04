# 4-hour playbook

## Before the event
- Check event rules on pre-written code and allowed AI tools.
- Install core dependencies and scaffold the frontend (needs internet).
- Pre-install the optional packages too, in case the event network is slow or blocks downloads. Installed does not mean used:
  `pip install fastmcp langchain-mcp-adapters chromadb rank-bm25 networkx python-multipart pypdf python-docx pandas openpyxl pillow`
- Paste the API key into `.env`, then run `python -m scripts.check_models` and `python test_model.py` on the event network.

## Timeline
| Time | Goal | Done when |
|---|---|---|
| 0:00-0:25 | Understand and design | PROBLEM.md filled; one workflow, agents, packages and P0/P1/P2 agreed |
| 0:25-1:30 | Backend slice | LangGraph runs end to end from an API call |
| 1:30-2:15 | Tools, data, approval | Agent tools working; retrieval if needed; approve/reject resumes |
| 2:15-3:10 | UI | Live graph, inspector and approval wired to real events |
| 3:10-3:35 | Harden | Guardrails, error paths, a few tests |
| 3:35-4:00 | Demo | Feature freeze; docs/DEMO.md ready and rehearsed |

## P0: must have for a working demo
- One complete business workflow, end to end
- Real LLM calls and actual business logic, with structured outputs
- Polished React UI showing real backend events
- Clear error handling and realistic sample data
- Bounded tools where agents need them (MCP only if the rule in CLAUDE.md applies)
- Human approval where the workflow takes a consequential action
- Audit trail of what each step did

## P1: important improvements
Hybrid retrieval, critic loop, PII redaction, impact metrics and charts.

## P2: optional advanced features
GraphRAG, Phoenix tracing, memory layers, voice or vision (move up to P0 if the problem is about them).

## Cut order when behind
Charts, animations, critic loop, advanced retrieval. Never cut the working end-to-end path.

## Checkpoint rule
If the backend slice is not running by 1:45, reduce to 2 agents.
