"""One tiny LLM client for any OpenAI-compatible chat endpoint (Ollama, Gemini, Groq, ...). No SDK needed."""
import json
from collections.abc import AsyncIterator

import httpx

from app.config import Settings, get_settings

PRESETS = {
    "ollama": "http://localhost:11434/v1",
    "gemini": "https://generativelanguage.googleapis.com/v1beta/openai",
    "groq": "https://api.groq.com/openai/v1",
}


def endpoint(s: Settings) -> tuple[str, dict[str, str]]:
    base = (s.llm_base_url or PRESETS.get(s.llm_provider, "")).rstrip("/")
    if not base:
        raise ValueError("Set LLM_BASE_URL for provider 'custom'")
    headers = {"Authorization": f"Bearer {s.llm_api_key or 'ollama'}", "Content-Type": "application/json"}
    return base + "/chat/completions", headers


def _body(s: Settings, system: str, messages: list[dict], model: str | None, max_tokens: int,
          temperature: float, stream: bool) -> dict:
    body = {"model": model or s.llm_model, "temperature": temperature, "max_tokens": max_tokens, "stream": stream,
            "messages": [{"role": "system", "content": system}, *messages]}
    if stream:
        body["stream_options"] = {"include_usage": True}
    return body


def complete(system: str, messages: list[dict], s: Settings | None = None, model: str | None = None,
             max_tokens: int = 500, temperature: float = 0.0) -> tuple[str, dict]:
    s = s or get_settings()
    url, headers = endpoint(s)
    r = httpx.post(url, headers=headers, timeout=s.llm_timeout,
                   json=_body(s, system, messages, model, max_tokens, temperature, False))
    r.raise_for_status()
    d = r.json()
    u = d.get("usage") or {}
    return d["choices"][0]["message"]["content"] or "", {
        "input_tokens": u.get("prompt_tokens", 0), "output_tokens": u.get("completion_tokens", 0)}


def parse_sse_line(line: str) -> tuple[str, dict | None] | None:
    """Returns (text_delta, usage_or_None) for a 'data: {...}' line; None for anything else / [DONE]."""
    if not line.startswith("data:"):
        return None
    payload = line[5:].strip()
    if not payload or payload == "[DONE]":
        return None
    d = json.loads(payload)
    text = ""
    if d.get("choices"):
        text = (d["choices"][0].get("delta") or {}).get("content") or ""
    u = d.get("usage")
    usage = {"input_tokens": u.get("prompt_tokens", 0), "output_tokens": u.get("completion_tokens", 0)} if u else None
    return text, usage


async def stream(system: str, messages: list[dict], s: Settings | None = None,
                 max_tokens: int = 700, temperature: float = 0.2) -> AsyncIterator[str | dict]:
    """Yields text deltas, then a final {'usage': {...}}."""
    s = s or get_settings()
    url, headers = endpoint(s)
    usage = {"input_tokens": 0, "output_tokens": 0}
    async with httpx.AsyncClient(timeout=s.llm_timeout) as client:
        async with client.stream("POST", url, headers=headers,
                                 json=_body(s, system, messages, None, max_tokens, temperature, True)) as r:
            if r.status_code >= 400:
                await r.aread()
                r.raise_for_status()
            async for line in r.aiter_lines():
                parsed = parse_sse_line(line)
                if not parsed:
                    continue
                text, u = parsed
                if u:
                    usage = u
                if text:
                    yield text
    yield {"usage": usage}
