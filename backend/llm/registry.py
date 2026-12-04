"""Model inventory and per-role model selection. The only place model IDs live."""

import os

# Placeholders: replace with the model IDs of your environment.
MODELS = [
    "planner-model-id",
    "worker-model-id",
    "small-model-id",
    "fallback-model-id",
    "embedding-model-id",
]

ROLES = {
    "planner": "planner-model-id",
    "worker": "worker-model-id",
    "router": "small-model-id",
    "extractor": "small-model-id",
    "critic": "planner-model-id",
    "fallback": "fallback-model-id",
    "embedding": "embedding-model-id",
}


def model_for(role: str) -> str:
    """Return the model for a role. Override with env, e.g. LLM_MODEL_PLANNER."""
    if role not in ROLES:
        raise ValueError(f"Unknown role '{role}'. Known: {', '.join(ROLES)}")
    model = os.getenv(f"LLM_MODEL_{role.upper()}") or ROLES[role]
    if model not in MODELS:
        raise ValueError(f"Model '{model}' is not in the approved inventory.")
    return model
