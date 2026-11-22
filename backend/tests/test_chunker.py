from app.index.chunker import chunk_document, faq_chunks, heading_chunks, is_faq

FAQ = """# FAQs
Q1. What is KYC?
KYC means Know Your Customer. It is mandatory.
Q2. What documents are needed?
Aadhaar or passport.
Q3. केवाईसी क्या है?
यह ग्राहक की पहचान है।
"""


def test_faq():
    assert is_faq(FAQ)
    c = faq_chunks(FAQ, "RBI FAQ")
    assert len(c) == 3 and c[0].text.startswith("Document: RBI FAQ | Section: What is KYC?")
    assert "यह ग्राहक की पहचान है" in c[2].text


def test_heading_split_with_overlap_and_header():
    body = " ".join(f"w{i}" for i in range(300))
    text = f"# Scheme\n## Clause 8\n{body}\n## Clause 9\nShort clause."
    c = heading_chunks(text, "Ombudsman Scheme", size=120, overlap=20)
    assert len(c) >= 4
    assert all(x.text.startswith("Document: Ombudsman Scheme | Section:") for x in c)
    assert "Scheme > Clause 9" in [x.section for x in c]
    assert all(x.token_count <= 125 for x in c)
    first, second = c[0].text.split(), c[1].text.split()
    assert set(first[-15:]) & set(second)  # overlap exists


def test_no_header_ablation():
    c = chunk_document("# A\nSome long enough text here.", "T", "heading_500_75_nohdr")
    assert not c[0].text.startswith("Document:")
