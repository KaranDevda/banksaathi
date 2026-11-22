"""Run one config over a dataset. Caches pipeline outputs so re-judging doesn't re-run retrieval.
Usage: python ../eval/run_eval.py --config ../eval/configs/e1_hybrid.yaml --dataset ../eval/datasets/golden_v1_dev.jsonl
       [--no-judge] [--limit N] [--refresh]"""
import argparse
import asyncio
import json
import statistics
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "backend"))
sys.path.insert(0, str(ROOT))

from app.config import Settings  # noqa: E402
from app.generation.citations import verify  # noqa: E402
from app.generation.generator import stream_answer  # noqa: E402
from app.generation.prompts import PROMPT_VERSION  # noqa: E402
from app.retrieval.pipeline import retrieve  # noqa: E402
from metrics.judge import judge_answer, score_claims  # noqa: E402
from metrics.language import language_match  # noqa: E402
from metrics.retrieval import first_hit_rank, mrr, recall_at  # noqa: E402

# Cost/query uses llm_price_*_per_mtok from config (0 for free providers).


def pct(xs: list[float]) -> float | None:
    return round(sum(xs) / len(xs), 4) if xs else None


def q95(xs: list[float]) -> float | None:
    return round(statistics.quantiles(xs, n=20)[18], 1) if len(xs) >= 2 else (xs[0] if xs else None)


async def run_pipeline(q: dict, s: Settings) -> dict:
    import time
    t0 = time.perf_counter()
    res = await asyncio.to_thread(retrieve, q["question"], q.get("history", []), s)
    raw, usage, first = "", {}, None
    async for p in stream_answer(q["question"], q.get("history", []), res.chunks, s):
        if isinstance(p, dict):
            usage = p["usage"]
        else:
            first = first or (time.perf_counter() - t0) * 1000
            raw += p
    final, cited, nc = verify(raw, len(res.chunks), res.rewrite.language)
    return {"chunks": [c["text"] for c in res.chunks], "answer": final, "cited": cited, "not_covered": nc,
            "first_token_ms": first, "timings": res.timings, "usage": usage, "rw_usage": res.usage}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--no-judge", action="store_true")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--include-unverified", action="store_true",
                    help="SMOKE TEST ONLY: also run drafts that are not human-verified; results are not reportable")
    a = ap.parse_args()

    cfg = yaml.safe_load(Path(a.config).read_text())
    name = cfg.pop("name", Path(a.config).stem)
    s = Settings(**cfg)
    ds = Path(a.dataset)
    rows = [json.loads(l) for l in ds.read_text().splitlines() if l.strip()]
    if not a.include_unverified:
        rows = [r for r in rows if r.get("verified", True)]
    rows = rows[: a.limit]
    out_dir = ROOT / "results" / f"{name}__{ds.stem}"
    out_dir.mkdir(parents=True, exist_ok=True)
    cache_path = out_dir / "pipeline_cache.json"
    cache = {} if a.refresh or not cache_path.exists() else json.loads(cache_path.read_text())

    for r in rows:
        if r["id"] not in cache:
            print("pipeline", r["id"])
            cache[r["id"]] = asyncio.run(run_pipeline(r, s))
            cache_path.write_text(json.dumps(cache, ensure_ascii=False))

    use_judge = not a.no_judge

    per_q = []
    for r in rows:
        c = cache[r["id"]]
        ans = r.get("answerable", True)
        ev = r.get("gold_evidence", [])
        rec = {"id": r["id"], "language": r["language"], "category": r.get("category"), "answerable": ans,
               "not_covered": c["not_covered"], "latency_ms": c["first_token_ms"],
               "rank": first_hit_rank(c["chunks"], ev) if ans else None,
               "lang_match": language_match(r["language"], c["answer"]) if not c["not_covered"] else None,
               "answer": c["answer"]}
        u, ru = c["usage"], c["rw_usage"]
        rec["cost_usd"] = ((u.get("input_tokens", 0) + ru.get("input_tokens", 0)) * s.llm_price_in_per_mtok +
                           (u.get("output_tokens", 0) + ru.get("output_tokens", 0)) * s.llm_price_out_per_mtok) / 1e6
        if use_judge and ans and not c["not_covered"]:
            j = judge_answer(s, r["question"], r.get("expected_answer", ""), c["chunks"], c["answer"])
            rec["faithfulness"], rec["citation_precision"] = score_claims(j)
            rec["correctness"] = j.get("correctness")
            rec["judge_reasoning"] = j.get("reasoning")
        per_q.append(rec)

    import pandas as pd
    df = pd.DataFrame(per_q)
    df.to_csv(out_dir / "per_question.csv", index=False)

    def summarise(d: "pd.DataFrame") -> dict:
        a_ = d[d.answerable]
        u_ = d[~d.answerable]
        ranks = [None if pd.isna(x) else int(x) for x in a_["rank"]]
        out = {
            "n": len(d), "recall@5": round(recall_at(ranks, 5), 4), "recall@20": round(recall_at(ranks, 20), 4),
            "mrr": round(mrr(ranks), 4),
            "refusal_accuracy": pct([bool(x) for x in u_.not_covered]) if len(u_) else None,
            "false_refusal_rate": pct([bool(x) for x in a_.not_covered]) if len(a_) else None,
            "language_match": pct([bool(x) for x in d.lang_match.dropna()]),
            "latency_p50_ms": round(statistics.median(d.latency_ms.dropna()), 1) if d.latency_ms.notna().any() else None,
            "latency_p95_ms": q95(list(d.latency_ms.dropna())),
            "cost_per_query_usd": round(d.cost_usd.mean(), 6),
        }
        if "faithfulness" in d:
            out["faithfulness"] = pct(list(d.faithfulness.dropna()))
            out["citation_precision"] = pct(list(d.citation_precision.dropna()))
            out["correctness_mean"] = pct(list(d.correctness.dropna()))
            out["correctness_pass"] = pct([x >= 4 for x in d.correctness.dropna()])
        return out

    summary = {"reportable": not a.include_unverified, "run": name, "dataset": ds.name, "config": cfg, "prompt_version": PROMPT_VERSION,
               "overall": summarise(df),
               "by_language": {lang: summarise(g) for lang, g in df.groupby("language")}}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps(summary["overall"], indent=2))


if __name__ == "__main__":
    main()
