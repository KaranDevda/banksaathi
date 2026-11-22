from fastapi import APIRouter, HTTPException

from app.db import connect

router = APIRouter()


@router.get("/health")
def health():
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
            chunks = conn.execute("SELECT count(*) AS n FROM chunks").fetchone()["n"]
    except Exception as e:
        raise HTTPException(503, f"database unavailable: {e.__class__.__name__}")
    return {"status": "OK", "db": "up", "chunks": chunks}
