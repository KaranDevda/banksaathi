import re


def build_keyword_query(search_query: str, keywords: list[str]) -> str:
    q = " ".join([search_query, *keywords])
    return re.sub(r"[^\w\s]", " ", q)  # strip punctuation; websearch_to_tsquery is ANDed, so use OR below


def keyword_search(conn, query: str, chunker: str, limit: int) -> list[dict]:
    terms = [t for t in query.split() if len(t) > 2]
    if not terms:
        return []
    ors = " or ".join(dict.fromkeys(t.lower() for t in terms))
    return conn.execute(
        """SELECT c.id, c.document_id, c.section, c.text, d.title, d.source_url, d.published_date,
                  ts_rank_cd(c.tsv, websearch_to_tsquery('simple', %s)) AS score
           FROM chunks c JOIN documents d ON d.id = c.document_id
           WHERE c.chunker = %s AND c.tsv @@ websearch_to_tsquery('simple', %s)
           ORDER BY score DESC LIMIT %s""", (ors, chunker, ors, limit)).fetchall()
