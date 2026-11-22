"""Query rewrite with Claude Haiku -> validated JSON; falls back to the original question."""
import json
import re

from pydantic import BaseModel, ValidationError

from app.config import get_settings


class Rewrite(BaseModel):
    language: str = "en"  # en | hi | hinglish
    search_query_en: str
    keywords: list[str] = []


PROMPT = """You prepare search queries for a retrieval system over official Indian banking documents (RBI, NPCI, DICGC).
Given the chat history and the latest user question (English, Hindi or Hinglish), reply with JSON ONLY:
{"language": "en" | "hi" | "hinglish", "search_query_en": "<standalone English search query>", "keywords": ["<exact terms like KYC, NEFT, Ombudsman>"]}
Resolve follow-ups using the history. Do not answer the question."""


def fallback(question: str) -> Rewrite:
    lang = "hi" if re.search(r"[ऀ-ॿ]", question) else "en"
    return Rewrite(language=lang, search_query_en=question, keywords=[])


def parse_rewrite(raw: str, question: str) -> Rewrite:
    try:
        m = re.search(r"\{.*\}", raw, re.S)
        r = Rewrite.model_validate(json.loads(m.group(0) if m else raw))
        if r.language not in ("en", "hi", "hinglish"):
            r.language = "en"
        return r
    except (ValidationError, ValueError):
        return fallback(question)


def rewrite_query(question: str, history: list[dict]) -> tuple[Rewrite, dict]:
    from app import llm

    s = get_settings()
    hist = "\n".join(f"{t['role']}: {t['content']}" for t in history[-4:])
    try:
        text, usage = llm.complete(
            PROMPT, [{"role": "user", "content": f"History:\n{hist}\n\nQuestion: {question}"}],
            s, max_tokens=300, temperature=0)
        return parse_rewrite(text, question), usage
    except Exception:  # LLM down / rate-limited: degrade gracefully to the raw question
        return fallback(question), {}
