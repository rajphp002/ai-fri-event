"""Central LLM factory. Agents must get every model from here."""

import logging
import os
import ssl
import time
from functools import lru_cache
from pathlib import Path

import httpx
import truststore
from dotenv import load_dotenv
from langchain_core.callbacks import BaseCallbackHandler
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from backend.llm.registry import model_for

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
log = logging.getLogger("llm")


class UsageLogger(BaseCallbackHandler):
    """Logs latency and token usage per call, without prompt content."""

    def __init__(self, role: str, model: str):
        self.role, self.model, self.starts = role, model, {}

    def on_chat_model_start(self, serialized, messages, *, run_id, **kwargs):
        self.starts[run_id] = time.perf_counter()

    def on_llm_end(self, response, *, run_id, **kwargs):
        seconds = time.perf_counter() - self.starts.pop(run_id, time.perf_counter())
        usage = (response.llm_output or {}).get("token_usage")
        log.info("role=%s model=%s latency=%.2fs usage=%s", self.role, self.model, seconds, usage)

    def on_llm_error(self, error, *, run_id, **kwargs):
        self.starts.pop(run_id, None)
        log.error("role=%s model=%s error=%s", self.role, self.model, type(error).__name__)


def settings() -> tuple[str, str]:
    key = os.getenv("LLM_API_KEY")
    if not key:
        raise RuntimeError("LLM_API_KEY is empty. Paste it into .env.")
    base_url = os.getenv("LLM_BASE_URL")
    if not base_url:
        raise RuntimeError("LLM_BASE_URL is empty. Set it in .env.")
    return base_url, key


def ssl_context() -> ssl.SSLContext:
    """Verification is always on: custom CA bundle if given, else the system store."""
    if bundle := os.getenv("CA_BUNDLE"):
        return ssl.create_default_context(cafile=bundle)
    return truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)


@lru_cache
def http_clients() -> tuple[httpx.Client, httpx.AsyncClient]:
    context = ssl_context()
    return httpx.Client(verify=context), httpx.AsyncClient(verify=context)


def _chat(role: str, model: str, schema, **kwargs):
    base_url, key = settings()
    client, async_client = http_clients()
    llm = ChatOpenAI(
        base_url=base_url,
        api_key=key,
        model=model,
        timeout=60,
        max_retries=2,
        http_client=client,
        http_async_client=async_client,
        callbacks=[UsageLogger(role, model)],
        **kwargs,
    )
    return llm.with_structured_output(schema) if schema else llm


def get_llm(role: str = "worker", schema=None, **kwargs):
    """Chat model for a role, with fallback. Pass a Pydantic class for structured output.

    Extra kwargs (temperature, max_tokens, ...) go to ChatOpenAI.
    """
    primary = _chat(role, model_for(role), schema, **kwargs)
    return primary.with_fallbacks([_chat("fallback", model_for("fallback"), schema, **kwargs)])


def get_embeddings() -> OpenAIEmbeddings:
    base_url, key = settings()
    client, async_client = http_clients()
    return OpenAIEmbeddings(
        base_url=base_url,
        api_key=key,
        model=model_for("embedding"),
        http_client=client,
        http_async_client=async_client,
        check_embedding_ctx_length=False,
    )
