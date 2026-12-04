"""Connectivity test for the configured model.

    python test_model.py              normal test, certificate verification ON
    python test_model.py --insecure   temporary SSL diagnostic only (isolated environment)
"""

import sys

import httpx
from langchain_openai import ChatOpenAI

from backend.llm.factory import get_llm, settings
from backend.llm.registry import model_for


def main() -> None:
    if "--insecure" not in sys.argv:
        print(get_llm("worker").invoke("Hi").content)
        return

    print("WARNING: certificate verification is OFF. Your API key could be intercepted.")
    base_url, key = settings()
    with httpx.Client(verify=False) as client:
        llm = ChatOpenAI(base_url=base_url, api_key=key, model=model_for("worker"), http_client=client)
        print(llm.invoke("Hi").content)


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as error:
        sys.exit(str(error))
