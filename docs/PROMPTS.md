# Copy-paste prompts for the event

1. **Kickoff** (paste the problem into docs/PROBLEM.md first)
   Follow HACKATHON_PROMPT.md. Do steps 1-3 for docs/PROBLEM.md: analysis, simplest architecture, and P0/P1/P2. Say whether MCP is needed (yes or no, with the reason). Include which optional packages from requirements-optional.txt are needed and why. Ask only essential questions. Wait for my approval before coding.

2. **Backend slice**
   Implement the approved P0 workflow end to end with LangGraph and an API endpoint, using real LLM calls. Label any mocked system. Add one test and run it.

3. **Tools and approval**
   Add the tools the design needs. Where there is a consequential action, add a human approval interrupt with SQLite checkpointing and approve/reject endpoints.

4. **UI**
   Build the frontend per frontend/CLAUDE.md using real SSE events.

5. **Validate**
   Run the application and test the complete business workflow, including failures, prompt injection and invalid input. Fix critical errors before anything else.

6. **Demo**
   Write docs/DEMO.md: problem and solution, architecture diagram, agent workflow diagram, sample input, expected output, business impact, what is mocked, and a 3-minute script.
