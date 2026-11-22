# Golden dataset
Files: `golden_v1_dev.jsonl` (40, tune on this) and `golden_v1_test.jsonl` (80, FROZEN, report only).
Record format: see docs/SOP.md Phase 5. Rows with `"verified": false` are skipped by run_eval.py.
Workflow: write ~40 yourself, `python eval/draft_questions.py` for candidates, review/edit each, then set verified true.
`example.jsonl` below is a format sample only (placeholder evidence) — not a real test set.
