import pytest

from app.retrieval.fusion import rrf


def test_hand_computed():
    a = [{"id": 1}, {"id": 2}, {"id": 3}]
    b = [{"id": 2}, {"id": 4}]
    out = rrf([a, b], k=60, top=10)
    s = {x["id"]: x["rrf"] for x in out}
    assert s[2] == pytest.approx(1 / 62 + 1 / 61)
    assert s[1] == pytest.approx(1 / 61)
    assert s[4] == pytest.approx(1 / 62)
    assert [x["id"] for x in out][0] == 2  # in both lists -> top


def test_top_limit_and_small_k():
    out = rrf([[{"id": i} for i in range(10)]], k=1, top=3)
    assert len(out) == 3 and out[0]["rrf"] == pytest.approx(1 / 2)
