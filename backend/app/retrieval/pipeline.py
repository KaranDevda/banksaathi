"""retrieve(question, history, settings) -> final chunks + per-stage debug info and timings."""
import time
from dataclasses import dataclass, field

from app.config import Settings, get_settings
from app.db import connect
from app.retrieval.fusion import rrf
from app.retrieval.keyword import build_keyword_query, keyword_search
from app.retrieval.rewrite import Rewrite, fallback, rewrite_query


@dataclass
class RetrievalResult:
    chunks: list[dict]
    rewrite: Rewrite
    stages: dict = field(default_factory=dict)
    timings: dict = field(default_factory=dict)
    usage: dict = field(default_factory=dict)


def _slim(rows: list[dict]) -> list[dict]:
    return [{k: v for k, v in r.items() if k != "text"} | {"preview": r["text"][:120]} for r in rows]


def retrieve(question: str, history: list[dict] | None = None, s: Settings | None = None) -> RetrievalResult:
    s = s or get_settings()
    history = history or []
    t: dict[str, float] = {}
    stages: dict = {}

    def timed(name: str, t0: float) -> None:
        t[name] = round((time.perf_counter() - t0) * 1000, 1)

    t0 = time.perf_counter()
    usage: dict = {}
    if s.use_rewrite:
        rw, usage = rewrite_query(question, history)
    else:
        rw = fallback(question)
    timed("rewrite_ms", t0)

    lists: list[list[dict]] = []
    with connect() as conn:
        if s.use_vector:
            from app.index.embedder import embed
            from app.retrieval.vector import vector_search
            t0 = time.perf_counter()
            texts = [question] if rw.search_query_en == question else [question, rw.search_query_en]
            for emb in embed(texts):
                lists.append(vector_search(conn, emb, s.chunker, s.candidates_per_search))
            timed("vector_ms", t0)
            stages["vector"] = [_slim(l) for l in lists]
        if s.use_keyword:
            t0 = time.perf_counter()
            kw = keyword_search(conn, build_keyword_query(rw.search_query_en, rw.keywords), s.chunker,
                                s.candidates_per_search)
            lists.append(kw)
            timed("keyword_ms", t0)
            stages["keyword"] = _slim(kw)

    t0 = time.perf_counter()
    fused = rrf(lists, s.rrf_k, s.fused_k)
    timed("fusion_ms", t0)
    stages["fused"] = _slim(fused)

    if s.use_rerank:
        from app.retrieval.rerank import rerank
        t0 = time.perf_counter()
        final = rerank(rw.search_query_en, fused, s.final_k)
        timed("rerank_ms", t0)
        if s.rerank_min_score is not None:
            final = [c for c in final if c["rerank"] >= s.rerank_min_score]
    else:
        final = fused[: s.final_k]
    stages["final"] = _slim(final)
    t["retrieval_total_ms"] = round(sum(v for k, v in t.items()), 1)
    return RetrievalResult(final, rw, stages, t, usage)
