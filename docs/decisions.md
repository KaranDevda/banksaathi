# Design decisions
1. **No framework (LangChain/LlamaIndex)** — write retrieval, fusion and prompting directly to understand each step; modules are small so swapping later is easy.
2. **PostgreSQL + pgvector** — vectors, FTS and metadata in one DB I already know; alternative Qdrant/Pinecone add a service.
3. **Postgres FTS with `simple` config** — avoids English stemming mangling Hindi/Hinglish tokens; ParadeDB BM25 is the upgrade path. Query terms are OR-ed so long natural queries still match.
4. **bge-m3 embeddings, normalised** — multilingual (Hindi+English), 1024-d, CPU; normalising makes cosine == dot product.
5. **RRF over score fusion** — vector and ts_rank scores live on different scales; ranks do not. k=60.
6. **Cross-encoder rerank on ~40 candidates** — accurate but slow, so only on the fused shortlist.
7. **Verify citations in code** — checks every [n] maps to a real source; no valid citation → safe "not covered". Limit: does not check support (the judge does, Phase 5).
8. **Plain-text streaming with [n] markers** — streams smoother than JSON. NOT_COVERED prefix is held back in the SSE stream until it can't be the marker.
9. **Evidence labelled by text, not chunk id** — survives re-chunking; fuzzy match tolerates whitespace differences.
10. **Dev/test split (40/80), test frozen** — prevents tuning on the test set.
11. **Free LLMs instead of Claude API (budget = ₹0)** — one OpenAI-compatible client (`app/llm.py`) works with Ollama (local), Gemini free tier or Groq free tier; swap via `LLM_PROVIDER`. Judge defaults to the same model unless `JUDGE_MODEL` is set (a larger free model, e.g. on Groq/Gemini, is better). A weaker judge makes the 30-answer manual agreement check MORE important; report it honestly.
12. **`chunker` column** — multiple chunking strategies coexist for E4/E5 experiments without deleting data.
13. **Own `query_logs` table for tracing** — simple; stores stages, timings, tokens, prompt version.
