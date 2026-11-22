import unicodedata

from app.ingest.clean import clean, normalise, remove_repeated_lines


def test_nfc():
    decomposed = unicodedata.normalize("NFD", "क़")
    assert unicodedata.normalize("NFC", normalise(decomposed)) == normalise(decomposed)


def test_repeated_and_pagenums():
    t = "\n".join(["Header", "body one", "Header", "Page 2 of 9", "body two", "Header"])
    out = remove_repeated_lines(t)
    assert "Header" not in out and "Page 2" not in out and "body one" in out


def test_drop_near_empty():
    assert clean("tiny") is None
    assert clean("word " * 100) is not None


def test_explode_inline_faq_and_chunking():
    from app.index.chunker import chunk_document, is_faq
    from app.ingest.clean import explode_inline_faq, strip_table_and_nav

    raw = "| About Us Useful Information FAQs |\n| Q 1. What is KYC? Ans. A process. Q 2. Is KYC mandatory? Ans. Yes. Q 3. Who does it? Ans. Banks. |"
    t = explode_inline_faq(strip_table_and_nav(raw))
    assert "About Us" not in t and t.count("\nQ ") >= 2
    assert is_faq(t)
    assert len(chunk_document(t, "KYC FAQ")) == 3


def test_hindi_inline_faq():
    from app.ingest.clean import explode_inline_faq
    t = explode_inline_faq("**प्रश्न 1. केवाईसी क्या है?** **उत्तर.** पहचान। **प्रश्न 2. क्या अनिवार्य है?** **उत्तर.** हाँ।")
    assert t.count("\n") >= 3
