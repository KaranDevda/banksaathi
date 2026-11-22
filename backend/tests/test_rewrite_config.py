from app.config import Settings
from app.retrieval.rewrite import parse_rewrite


def test_parse_ok():
    r = parse_rewrite('{"language":"hinglish","search_query_en":"UPI time limit","keywords":["UPI"]}', "q")
    assert r.language == "hinglish" and r.keywords == ["UPI"]


def test_parse_fallback():
    r = parse_rewrite("not json", "केवाईसी?")
    assert r.search_query_en == "केवाईसी?" and r.language == "hi"


def test_flags_default_on():
    s = Settings()
    assert s.use_rewrite and s.use_keyword and s.use_rerank and s.final_k == 5


def test_sse_parsing():
    from app.llm import parse_sse_line
    assert parse_sse_line('data: {"choices":[{"delta":{"content":"Hi"}}]}') == ("Hi", None)
    assert parse_sse_line("data: [DONE]") is None
    assert parse_sse_line(": keepalive") is None
    t, u = parse_sse_line('data: {"choices":[],"usage":{"prompt_tokens":5,"completion_tokens":2}}')
    assert t == "" and u == {"input_tokens": 5, "output_tokens": 2}


def test_endpoint_presets():
    from app.llm import endpoint
    assert endpoint(Settings(llm_provider="ollama"))[0] == "http://localhost:11434/v1/chat/completions"
    assert "generativelanguage" in endpoint(Settings(llm_provider="gemini", llm_api_key="k"))[0]
