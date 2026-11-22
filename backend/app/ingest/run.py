"""Ingestion: fetch -> parse -> clean -> dedupe -> store. Idempotent. `--report` prints stats.
Usage: python -m app.ingest.run [--limit N] [--report]"""
import argparse
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin, urlparse

import yaml

from app.db import connect
from app.ingest.clean import clean, content_hash
from app.ingest.fetch import Fetcher
from app.ingest.parse import parse_html, parse_pdf, published_date

SOURCES = Path(__file__).parent / "sources.yaml"
OUT = Path(__file__).resolve().parents[3] / "data" / "processed" / "documents.jsonl"


def expand(entry: dict, fetcher: Fetcher) -> list[dict]:
    entries = [entry]
    if entry.get("follow_links") and entry["type"] == "html":
        raw = fetcher.get(entry["url"])
        if raw:
            prefix = entry.get("link_prefix", "")
            hrefs = re.findall(r'href=["\']([^"\']+)["\']', raw.decode("utf-8", "replace"))
            seen = {entry["url"]}
            for h in hrefs:
                u = urljoin(entry["url"], h.split("#")[0])
                if u in seen or urlparse(u).netloc != urlparse(entry["url"]).netloc or not u.startswith(prefix):
                    continue
                seen.add(u)
                t = "pdf" if u.lower().endswith(".pdf") else "html"
                entries.append({**entry, "url": u, "type": t, "follow_links": False})
    return entries


def ingest(limit: int | None = None) -> None:
    sources = yaml.safe_load(SOURCES.read_text())["sources"][: limit or None]
    fetcher = Fetcher()
    docs: list[dict] = []
    for s in sources:
        for e in expand(s, fetcher):
            if e.get("path"):  # manually downloaded file (for sites that block bots); url = official source
                lp = Path(__file__).resolve().parents[3] / e["path"]
                raw = lp.read_bytes() if lp.exists() else None
                if raw is None:
                    print("MISSING LOCAL FILE (download it in your browser):", e["path"], "<-", e["url"])
                    continue
            else:
                raw = fetcher.get(e["url"])
            if raw is None:
                print("FAILED", e["url"])
                continue
            try:
                title, text = parse_pdf(raw) if e["type"] == "pdf" else parse_html(raw)
            except Exception as exc:  # parse errors are logged, not fatal
                print("PARSE-FAIL", e["url"], exc)
                continue
            cleaned = clean(text)
            if cleaned is None:
                print("TOO-SHORT", e["url"])
                continue
            docs.append({
                "title": e.get("title") or title, "source_url": e["url"], "doc_type": e["type"],
                "language": e["language"], "category": e.get("category"), "source": e.get("source"),
                "published_date": published_date(cleaned), "content_hash": content_hash(cleaned),
                "text": cleaned,
            })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w") as f:
        for d in docs:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
    inserted = 0
    with connect() as conn:
        for d in docs:
            cur = conn.execute(
                """INSERT INTO documents (title, source_url, doc_type, language, category, source,
                   published_date, content_hash, text)
                   VALUES (%(title)s,%(source_url)s,%(doc_type)s,%(language)s,%(category)s,%(source)s,
                   %(published_date)s,%(content_hash)s,%(text)s)
                   ON CONFLICT DO NOTHING""", d)
            inserted += cur.rowcount
    print(f"parsed {len(docs)} docs, inserted {inserted} new")


def report() -> None:
    with connect() as conn:
        for col in ("source", "language", "category"):
            rows = conn.execute(f"SELECT {col} AS k, count(*) AS n FROM documents GROUP BY 1 ORDER BY 2 DESC").fetchall()
            print(f"by {col}:", {r["k"]: r["n"] for r in rows})
        for label, order in (("shortest", "ASC"), ("longest", "DESC")):
            r = conn.execute(f"SELECT title, length(text) AS n FROM documents ORDER BY 2 {order} LIMIT 3").fetchall()
            print(label, [(x["title"][:50], x["n"]) for x in r])
    failed = Path(OUT.parents[1] / "failed_urls.jsonl")
    if failed.exists():
        c = Counter(json.loads(l)["reason"] for l in failed.read_text().splitlines())
        print("failed URLs by reason:", dict(c))
        print(failed.read_text())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    ingest(a.limit)
    if a.report or True:
        report()
