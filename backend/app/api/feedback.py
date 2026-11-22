from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.db import connect

router = APIRouter()


class Feedback(BaseModel):
    query_id: int
    rating: int = Field(ge=-1, le=1)
    comment: str | None = Field(default=None, max_length=1000)


@router.post("/feedback")
def feedback(body: Feedback):
    with connect() as conn:
        conn.execute("UPDATE query_logs SET feedback=%s, feedback_comment=%s WHERE id=%s",
                     (body.rating, body.comment, body.query_id))
    return {"ok": True}
