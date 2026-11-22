"""Streaming answer generation via the configured (free) LLM provider."""
from collections.abc import AsyncIterator

from app import llm
from app.config import Settings, get_settings
from app.generation.prompts import SYSTEM_TEMPLATE, format_sources


async def stream_answer(question: str, history: list[dict], chunks: list[dict],
                        s: Settings | None = None) -> AsyncIterator[str | dict]:
    """Yields text deltas, then a final dict {'usage': {...}}."""
    s = s or get_settings()
    messages = [{"role": t["role"], "content": t["content"]} for t in history[-4:]]
    messages.append({"role": "user", "content": question})
    system = SYSTEM_TEMPLATE.format(sources=format_sources(chunks))
    async for part in llm.stream(system, messages, s, s.max_tokens, s.temperature):
        yield part
