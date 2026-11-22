from app.db import vec


def vector_search(conn, embedding: list[float], chunker: str, limit: int) -> list[dict]:
    q = vec(embedding)
    return conn.execute(
        """SELECT c.id, c.document_id, c.section, c.text, d.title, d.source_url, d.published_date,
                  1 - (c.embedding <=> %s::vector) AS score
           FROM chunks c JOIN documents d ON d.id = c.document_id
           WHERE c.chunker = %s ORDER BY c.embedding <=> %s::vector LIMIT %s""",
        (q, chunker, q, limit)).fetchall()
