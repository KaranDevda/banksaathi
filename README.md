# 🏦 BankSaathi — Hinglish RAG assistant for Indian banking

Ask about KYC, UPI disputes, ombudsman complaints or deposit insurance in **English, Hindi or Hinglish**; get answers
with clickable citations from official RBI / NPCI / DICGC documents, verified in code.

> Metrics are intentionally **not** listed here until you run Phase 5. Every number in this README must come from `eval/results/`.

## Architecture
Indexing: collect → parse/clean (NFC) → chunk (FAQ / heading + contextual header) → bge-m3 embed → Postgres+pgvector.
Query: rewrite (LLM) → vector + keyword search (top 30 each) → RRF → bge-reranker-v2-m3 (top 5) → LLM answers
only from sources → code verifies `[n]` citations → SSE stream. See `docs/SOP.md` and `docs/decisions.md`.

## Run locally
```bash
cp .env.example .env            # pick a FREE LLM: Ollama (local) or Gemini/Groq free key
make setup && make db && make migrate
make ingest && make index       # edit backend/app/ingest/sources.yaml first: VERIFY every URL / robots.txt
make dev                        # API on :8000 (/docs, /health, /debug/retrieve?q=...)
make web                        # UI on :3000
make test && make lint
```
(Docker not installed? Use any Postgres 16 with the `pgvector` extension and set `DATABASE_URL`.)

## Evaluate
```bash
make index ARGS="--chunker heading_300_50"      # extra chunkers for E4/E5 (heading_800_75, heading_500_75_nohdr)
make eval CFG=e0_vector DS=golden_v1_dev        # one run; configs in eval/configs/
make compare                                    # markdown table from summary.json files
python eval/export_results.py                   # feeds the web "How it works" page
python eval/draft_questions.py --n 100 > eval/datasets/candidates.jsonl   # UNVERIFIED drafts; review each
```
Datasets: you must write/verify `golden_v1_dev.jsonl` (40) and `golden_v1_test.jsonl` (80, freeze it). `eval/datasets/example.jsonl` is only a format sample.

## Stack
Python, FastAPI, psycopg3 (no ORM), PostgreSQL+pgvector, bge-m3, bge-reranker-v2-m3, a free LLM via an OpenAI-compatible API (Ollama / Gemini / Groq), Next.js + Tailwind. No LangChain/LlamaIndex, on purpose.

## Limitations / future work
Voice input, more sources, fine-tuned embeddings, multi-document reasoning. General information only — not financial or legal advice.
