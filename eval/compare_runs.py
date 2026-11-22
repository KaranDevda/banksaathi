"""Print a markdown table of all runs in eval/results/ (numbers come only from summary.json)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "results"
COLS = [("recall@5", "Recall@5"), ("mrr", "MRR"), ("faithfulness", "Faithful."), ("correctness_pass", "Correct."),
        ("refusal_accuracy", "Refusal"), ("latency_p95_ms", "p95 ms"), ("cost_per_query_usd", "$/query")]


def fmt(v) -> str:
    return "–" if v is None else (f"{v:.3f}" if isinstance(v, float) and v < 100 else str(v))


def main() -> None:
    dataset = sys.argv[1] if len(sys.argv) > 1 else None
    rows = []
    for p in sorted(ROOT.glob("*/summary.json")):
        s = json.loads(p.read_text())
        if dataset and dataset not in s["dataset"]:
            continue
        rows.append(s)
    print("| Run | Dataset | " + " | ".join(c[1] for c in COLS) + " |")
    print("|" + "---|" * (len(COLS) + 2))
    for s in rows:
        print(f"| {s['run']} | {s['dataset']} | " + " | ".join(fmt(s["overall"].get(k)) for k, _ in COLS) + " |")
    print("\nPer language (recall@5 / refusal / language match):")
    for s in rows:
        print(f"- {s['run']}: " + "; ".join(
            f"{l}: {fmt(v.get('recall@5'))}/{fmt(v.get('refusal_accuracy'))}/{fmt(v.get('language_match'))}"
            for l, v in s["by_language"].items()))


if __name__ == "__main__":
    main()
