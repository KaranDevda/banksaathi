import asyncio
import json
import time
from datetime import date

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.config import get_settings
from app.generation.citations import verify
from app.generation.generator import stream_answer
from app.generation.prompts import PROMPT_VERSION
from app.observability.logger import log_query
from app.retrieval.pipeline import retrieve

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)
_daily = {"day": date.today(), "n": 0}


class Turn(BaseModel):
    role: str = Field(pattern="^(user|assistant)$")
    content: str = Field(max_length=2000)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)
    history: list[Turn] = []


def sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


def check_daily_cap() -> None:
    if _daily["day"] != date.today():
        _daily.update(day=date.today(), n=0)
    if _daily["n"] >= get_settings().daily_request_cap:
        raise HTTPException(429, "Daily request limit reached. Please try again tomorrow.")
    _daily["n"] += 1


@router.post("/chat")
@limiter.limit(get_settings().rate_limit)
async def chat(request: Request, body: ChatRequest):
    s = get_settings()
    if len(body.question) > s.max_question_chars:
        raise HTTPException(422, "Question too long")
    check_daily_cap()
    history = [t.model_dump() for t in body.history[-4:]]  # last two turns = 4 messages

    async def events():
        t0 = time.perf_counter()
        try:
            res = await asyncio.to_thread(retrieve, body.question, history, s)
        except Exception as e:
            yield sse("error", {"message": f"Retrieval failed: {e.__class__.__name__}"})
            return
        sources = [{"n": i, "title": c["title"], "section": c.get("section"), "url": c["source_url"],
                    "date": c.get("published_date"), "text": c["text"]} for i, c in enumerate(res.chunks, 1)]
        yield sse("sources", {"sources": sources})
        raw, usage, first = "", {}, None
        try:
            async for part in stream_answer(body.question, history, res.chunks, s):
                if isinstance(part, dict):
                    usage = part["usage"]
                    continue
                if first is None:
                    first = round((time.perf_counter() - t0) * 1000)
                raw += part
                if not raw.lstrip().startswith("NOT_COVERED"[: len(raw.lstrip())]) or len(raw) > 12:
                    yield sse("token", {"text": part})
        except Exception as e:
            yield sse("error", {"message": f"Generation failed: {e.__class__.__name__}"})
            return
        final, cited, nc = verify(raw, len(res.chunks), res.rewrite.language)
        qid = await asyncio.to_thread(
            log_query, question=body.question, language=res.rewrite.language, rewrite=res.rewrite.model_dump(),
            stages=res.stages, timings=res.timings, answer=final, cited=cited, not_covered=nc,
            prompt_version=PROMPT_VERSION, input_tokens=usage.get("input_tokens"),
            output_tokens=usage.get("output_tokens"))
        yield sse("done", {"answer": final, "cited": cited, "not_covered": nc, "query_id": qid,
                           "prompt_version": PROMPT_VERSION, "first_token_ms": first,
                           "total_ms": round((time.perf_counter() - t0) * 1000), "timings": res.timings})

    return StreamingResponse(events(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})
