# BankSaathi – rules for Claude
Project: Hinglish RAG assistant over official RBI/NPCI/DICGC documents, with an evaluation harness. Full plan: docs/SOP.md.
## Rules
- Work one phase at a time; plan before coding; simple readable code, type hints everywhere.
- NO LangChain/LlamaIndex in the core pipeline. Every module gets pytest tests; run them before saying done.
- Never invent numbers: every metric in README/docs must come from eval/results/ output.
- Never hardcode secrets; use .env via backend/app/config.py.
- Retrieval/generation options are feature flags in config (reproducible experiments).
- Add each design decision to docs/decisions.md.
