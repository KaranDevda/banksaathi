"""Cross-encoder rerank with bge-reranker-v2-m3."""
from functools import lru_cache

from app.config import get_settings


@lru_cache
def _model():
    from sentence_transformers import CrossEncoder
    return CrossEncoder(get_settings().rerank_model)


def rerank(question: str, candidates: list[dict], top: int) -> list[dict]:
    if not candidates:
        return []
    scores = _model().predict([(question, c["text"]) for c in candidates])
    ranked = sorted(zip(candidates, scores, strict=True), key=lambda x: x[1], reverse=True)
    return [{**c, "rerank": float(s)} for c, s in ranked[:top]]
