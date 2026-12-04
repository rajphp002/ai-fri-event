import pytest
from fastapi.testclient import TestClient

from backend.api.main import app
from backend.llm.registry import ROLES, model_for


def test_every_role_resolves():
    for role in ROLES:
        assert model_for(role)


def test_unapproved_model_rejected(monkeypatch):
    monkeypatch.setenv("LLM_MODEL_PLANNER", "some-other-model")
    with pytest.raises(ValueError):
        model_for("planner")


def test_health():
    assert TestClient(app).get("/health").json()["status"] == "ok"
