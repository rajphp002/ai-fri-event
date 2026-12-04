# ai-fri-event

## Setup
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp -n .env.example .env     # then paste your key into .env

## Check
    pytest -q
    python -m scripts.check_models
    python test_model.py

## At the event
Paste the problem into docs/PROBLEM.md, then follow docs/PROMPTS.md (prompt 1 starts HACKATHON_PROMPT.md).

## Public copy
Set LLM_API_KEY and LLM_BASE_URL in .env, and put your model IDs in backend/llm/registry.py.
