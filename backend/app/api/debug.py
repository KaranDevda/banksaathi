from fastapi import APIRouter, Header, HTTPException

from app.config import get_settings
from app.retrieval.pipeline import retrieve

router = APIRouter()


@router.get("/debug/retrieve")
def debug_retrieve(q: str, x_debug_key: str | None = Header(default=None)):
    s = get_settings()
    if s.environment != "dev" and (not s.debug_key or x_debug_key != s.debug_key):
        raise HTTPException(404)
    r = retrieve(q, [], s)
    return {"rewrite": r.rewrite.model_dump(), "timings": r.timings, "stages": r.stages}
