"""FastAPI entry point. Run: uvicorn backend.api.main:app --reload"""

from fastapi import FastAPI

from backend.llm.registry import ROLES

app = FastAPI(title="AI Challenge Solution")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "roles": ROLES}
