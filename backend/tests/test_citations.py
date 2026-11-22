from app.generation.citations import extract_citations, verify


def test_valid():
    a, c, nc = verify("Do X [1]. Do Y [2][3].", 5)
    assert c == [1, 2, 3] and not nc and a.startswith("Do X")


def test_invalid_removed():
    a, c, nc = verify("Fact [1]. Fake [9].", 5)
    assert c == [1] and "[9]" not in a and not nc


def test_no_citation_becomes_not_covered():
    _, c, nc = verify("Some claim without cites.", 5)
    assert nc and c == []


def test_not_covered_marker():
    a, c, nc = verify("NOT_COVERED", 5, "hi")
    assert nc and "RBI" in a


def test_all_invalid_is_not_covered():
    assert verify("Claim [7].", 5)[2]


def test_repeated():
    assert extract_citations("a [1] b [1][2] c [1]") == [1, 2]
