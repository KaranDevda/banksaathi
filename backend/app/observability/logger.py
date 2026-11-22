import json

from app.db import connect


def log_query(**f) -> int | None:
    try:
        with connect() as conn:
            row = conn.execute(
                """INSERT INTO query_logs (question, language, rewrite, stages, timings, answer, cited,
                   not_covered, prompt_version, input_tokens, output_tokens)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) RETURNING id""",
                (f["question"], f.get("language"), json.dumps(f.get("rewrite")), json.dumps(f.get("stages"), default=str),
                 json.dumps(f.get("timings")), f.get("answer"), json.dumps(f.get("cited")),
                 f.get("not_covered"), f.get("prompt_version"), f.get("input_tokens"),
                 f.get("output_tokens"))).fetchone()
            return row["id"]
    except Exception:
        return None
