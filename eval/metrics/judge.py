"""Sonnet judge: faithfulness, citation precision, correctness. Returns JSON with reasoning."""
import json
import re

JUDGE_SYSTEM = """You are a strict evaluator of a RAG system's answers. Reply with JSON ONLY."""

PROMPT = """Question: {question}
Expected answer (reference): {expected}

Sources the assistant saw:
{sources}

Assistant answer:
{answer}

Evaluate and return JSON:
{{"reasoning": "<brief>",
 "claims": [{{"claim": "...", "cited": [n,...], "supported_by_cited": true|false, "supported_by_any_source": true|false}}],
 "correctness": <1-5 vs expected answer>,
 "hinglish_ok": true|false|null  // true if answer is natural Roman-script Hinglish (null if not applicable)
}}"""


def parse_json(raw: str) -> dict:
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        return json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError:
        return {}


def judge_answer(settings, question: str, expected: str, sources: list[str], answer: str) -> dict:
    from app import llm

    src = "\n".join(f"[{i}] {s}" for i, s in enumerate(sources, 1))
    text, usage = llm.complete(
        JUDGE_SYSTEM, [{"role": "user", "content": PROMPT.format(
            question=question, expected=expected, sources=src, answer=answer)}],
        settings, model=settings.judge_model or settings.llm_model, max_tokens=1500, temperature=0)
    out = parse_json(text)
    out["_usage"] = usage
    return out


def score_claims(j: dict) -> tuple[float | None, float | None]:
    claims = j.get("claims") or []
    if not claims:
        return None, None
    faith = sum(1 for c in claims if c.get("supported_by_any_source")) / len(claims)
    cited = [c for c in claims if c.get("cited")]
    prec = sum(1 for c in cited if c.get("supported_by_cited")) / len(cited) if cited else None
    return faith, prec
