"""After you have READ datasets/REVIEW.md, mark the questions you accept as verified.
  python eval/mark_verified.py --confirm-i-read-every-question                # accept all
  python eval/mark_verified.py --confirm-i-read-every-question --reject d012 t044   # accept all except these
Rejected rows are deleted from the file. To fix a row instead, edit the JSONL by hand first."""
import argparse
import json
from pathlib import Path

D = Path(__file__).resolve().parent / "datasets"
ap = argparse.ArgumentParser()
ap.add_argument("--confirm-i-read-every-question", action="store_true", required=True)
ap.add_argument("--reject", nargs="*", default=[])
a = ap.parse_args()
for name in ("golden_v1_dev.jsonl", "golden_v1_test.jsonl"):
    p = D / name
    kept = []
    for line in p.read_text().splitlines():
        r = json.loads(line)
        if r["id"] in a.reject:
            continue
        r["verified"], r["drafted_by"] = True, "claude draft, reviewed by human"
        kept.append(r)
    p.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in kept) + "\n")
    print(name, "->", len(kept), "verified rows")
