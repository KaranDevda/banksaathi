"""Chunk + embed + store, idempotent per (document, chunker).
Usage: python -m app.index.indexer [--chunker heading_500_75] [--rebuild]"""
import argparse

from app.config import get_settings
from app.db import connect, vec
from app.index.chunker import bge_token_counter, chunk_document
from app.index.embedder import embed


def index_all(chunker: str, rebuild: bool = False) -> None:
    count = bge_token_counter()
    with connect() as conn:
        if rebuild:
            conn.execute("DELETE FROM chunks WHERE chunker = %s", (chunker,))
        docs = conn.execute(
            """SELECT d.id, d.title, d.text FROM documents d
               WHERE NOT EXISTS (SELECT 1 FROM chunks c WHERE c.document_id = d.id AND c.chunker = %s)""",
            (chunker,)).fetchall()
        print(f"{len(docs)} documents to index with {chunker}")
        for d in docs:
            chunks = chunk_document(d["text"], d["title"], chunker, count)
            if not chunks:
                continue
            vectors = embed([c.text for c in chunks])
            with conn.transaction():
                for c, v in zip(chunks, vectors, strict=True):
                    conn.execute(
                        """INSERT INTO chunks (document_id, chunk_index, section, text, token_count, chunker, embedding)
                           VALUES (%s,%s,%s,%s,%s,%s,%s::vector) ON CONFLICT DO NOTHING""",
                        (d["id"], c.index, c.section, c.text, c.token_count, chunker, vec(v)))
            print(f"  doc {d['id']}: {len(chunks)} chunks")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--chunker", default=get_settings().chunker)
    ap.add_argument("--rebuild", action="store_true")
    a = ap.parse_args()
    index_all(a.chunker, a.rebuild)
