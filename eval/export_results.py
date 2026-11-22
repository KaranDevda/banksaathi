"""Collect eval/results/*/summary.json into frontend/public/results.json for the How-it-works page."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
runs = [json.loads(p.read_text()) for p in sorted((root / "results").glob("*/summary.json"))]
out = root.parent / "frontend" / "public" / "results.json"
out.write_text(json.dumps({"runs": runs}, indent=2, ensure_ascii=False))
print("wrote", out, len(runs), "runs")
