from app.retrieval.keyword import build_keyword_query


def test_keyword_query_strips_punct():
    assert "?" not in build_keyword_query("What is KYC?", ["KYC", "NEFT"])
