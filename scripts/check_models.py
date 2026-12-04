"""List the model IDs the gateway really offers and flag mismatches.

    python -m scripts.check_models
"""

from backend.llm.factory import http_clients, settings
from backend.llm.registry import MODELS, ROLES


def main() -> None:
    base_url, key = settings()
    client, _ = http_clients()
    response = client.get(f"{base_url.rstrip('/')}/models", headers={"Authorization": f"Bearer {key}"}, timeout=30)
    response.raise_for_status()
    live = sorted(m["id"] for m in response.json()["data"])
    print("Gateway models:", *live, sep="\n  ")
    print("In registry but not on gateway:", *[m for m in MODELS if m not in live], sep="\n  ")
    print("Roles using a missing model:", [r for r, m in ROLES.items() if m not in live] or "none")


if __name__ == "__main__":
    main()
