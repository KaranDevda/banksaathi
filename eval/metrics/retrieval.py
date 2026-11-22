"""Retrieval metrics. Evidence is labelled by TEXT (not chunk id); a chunk hits if it contains the
evidence sentence (exact after normalisation, or fuzzy >= threshold)."""
import re
from difflib import SequenceMatcher


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip().lower()


def contains_evidence(chunk_text: str, evidence: str, threshold: float = 0.85) -> bool:
    c, e = norm(chunk_text), norm(evidence)
    if not e:
        return False
    if e in c:
        return True
    m = SequenceMatcher(None, c, e, autojunk=False).find_longest_match(0, len(c), 0, len(e))
    if m.size / len(e) >= threshold:
        return True
    # fuzzy: best window of len(e) characters
    step = max(len(e) // 4, 1)
    for i in range(0, max(len(c) - len(e) // 2, 1), step):
        if SequenceMatcher(None, c[i:i + int(len(e) * 1.2)], e, autojunk=False).ratio() >= threshold:
            return True
    return False


def first_hit_rank(chunks: list[str], evidence: list[str]) -> int | None:
    for rank, c in enumerate(chunks, start=1):
        if any(contains_evidence(c, e) for e in evidence):
            return rank
    return None


def recall_at(ranks: list[int | None], k: int) -> float:
    return sum(1 for r in ranks if r is not None and r <= k) / len(ranks) if ranks else 0.0


def mrr(ranks: list[int | None]) -> float:
    return sum(1 / r for r in ranks if r) / len(ranks) if ranks else 0.0
