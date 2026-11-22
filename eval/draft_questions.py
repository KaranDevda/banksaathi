"""Draft CANDIDATE golden questions from random chunks. Every row is verified=false until you review it.
Usage: python eval/draft_questions.py --n 100 > eval/datasets/candidates.jsonl"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from app.config import get_settings  # noqa: E402
from app.db import connect  # noqa: E402

PROMPT = """From this passage from an official Indian banking document, write ONE realistic customer question
in {lang} ({style}) that the passage answers, a short expected answer, and ONE exact key sentence copied
verbatim from the passage. JSON only: {{"question","expected_answer","gold_evidence":["..."]}}

Passage:
{text}"""
LANGS = [("en", "English", "plain English"), ("hi", "Hindi", "Devanagari script"),
         ("hinglish", "Hinglish", "Roman script mixing Hindi and English")]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100)
    n = ap.parse_args().n
    from app import llm
    s = get_settings()
    with connect() as conn:
        rows = conn.execute("SELECT c.text, c.document_id, d.category FROM chunks c JOIN documents d ON d.id=c.document_id "
                            "WHERE c.chunker=%s AND c.token_count > 60 ORDER BY random() LIMIT %s", (s.chunker, n)).fetchall()
    for i, r in enumerate(rows):
        code, lang, style = LANGS[i % 3] if i % 2 else LANGS[0]
        try:
            txt, _ = llm.complete("Reply with JSON only.", [{"role": "user", "content": PROMPT.format(
                lang=lang, style=style, text=r["text"])}], s, max_tokens=600, temperature=0.7)
            d = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
        except Exception:
            continue
        print(json.dumps({"id": f"cand{i:03d}", **d, "language": code, "category": r["category"], "answerable": True,
                          "gold_doc_ids": [r["document_id"]], "difficulty": "medium", "verified": False},
                         ensure_ascii=False))


if __name__ == "__main__":
    main()
