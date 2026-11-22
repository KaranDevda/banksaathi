"""make inspect -> random chunks; make neighbours Q="..." -> 5 nearest chunks."""
import sys

from app.config import get_settings
from app.db import connect, vec


def main() -> None:
    chunker = get_settings().chunker
    with connect() as conn:
        if len(sys.argv) > 1:
            from app.index.embedder import embed_one
            q = vec(embed_one(sys.argv[1]))
            rows = conn.execute(
                """SELECT id, text, token_count, 1 - (embedding <=> %s::vector) AS sim FROM chunks
                   WHERE chunker=%s ORDER BY embedding <=> %s::vector LIMIT 5""", (q, chunker, q)).fetchall()
        else:
            rows = conn.execute(
                "SELECT id, text, token_count, 0 AS sim FROM chunks WHERE chunker=%s ORDER BY random() LIMIT 5",
                (chunker,)).fetchall()
    for r in rows:
        print(f"--- chunk {r['id']} | {r['token_count']} tokens | sim {r['sim']:.3f}\n{r['text'][:600]}\n")


if __name__ == "__main__":
    main()
