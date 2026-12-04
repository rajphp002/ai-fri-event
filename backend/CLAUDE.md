# Backend conventions
- Typed LangGraph state; each node returns a partial state update.
- Every agent file states: objective, input, output (Pydantic), allowed tools, stop condition.
- Use `get_llm(role, schema=Model)` for structured output.
- Use deterministic code for rules, scoring and policy; LLMs for language and judgement.
- Each node emits an event (node, status, summary, latency, error) to the audit table and SSE stream.
- Human approval: LangGraph `interrupt` with a SQLite checkpointer; resume by thread_id.
- Tools: typed arguments, validation, audit entry; separate read and write tools. Use FastMCP only if the MCP rule in the root CLAUDE.md applies.
- Do not log chain-of-thought or unredacted sensitive data.
