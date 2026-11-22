"""Verify [n] markers in code (not by the LLM)."""
import re

from app.generation.prompts import NOT_COVERED_REPLY

NOT_COVERED = "NOT_COVERED"
_MARK = re.compile(r"\[(\d+)\]")


def is_not_covered(answer: str) -> bool:
    return answer.strip().startswith(NOT_COVERED)


def extract_citations(answer: str) -> list[int]:
    seen: list[int] = []
    for m in _MARK.finditer(answer):
        n = int(m.group(1))
        if n not in seen:
            seen.append(n)
    return seen


def verify(answer: str, n_sources: int, language: str = "en") -> tuple[str, list[int], bool]:
    """Returns (final_answer, valid_citation_numbers, not_covered)."""
    safe = NOT_COVERED_REPLY.get(language, NOT_COVERED_REPLY["en"])
    if is_not_covered(answer):
        return safe, [], True
    cleaned = _MARK.sub(lambda m: m.group(0) if 1 <= int(m.group(1)) <= n_sources else "", answer)
    cleaned = re.sub(r"[ \t]+([.,;।])", r"\1", cleaned).strip()
    valid = extract_citations(cleaned)
    if not valid:
        return safe, [], True
    return cleaned, valid, False
