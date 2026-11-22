"""Text cleaning: NFC normalisation, whitespace, repeated header/footer removal."""
import hashlib
import re
import unicodedata
from collections import Counter

MIN_CHARS = 200


def normalise(text: str) -> str:
    text = unicodedata.normalize("NFC", text)  # Devanagari: combining marks stored consistently
    text = text.replace(" ", " ").replace("​", "")
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def remove_repeated_lines(text: str, min_repeats: int = 3) -> str:
    lines = text.split("\n")
    counts = Counter(l.strip() for l in lines if l.strip() and not l.startswith("#"))
    repeated = {l for l, c in counts.items() if c >= min_repeats and len(l) < 120}
    out = [
        l for l in lines
        if l.strip() not in repeated and not re.fullmatch(r"\s*(page\s*)?\d+(\s*of\s*\d+)?\s*", l, re.I)
    ]
    return "\n".join(out)


_NAV = re.compile(r"About Us Useful Information|हमारा परिचय उपयोग सूचना|Download the hindi font", re.I)
_INLINE_FAQ = re.compile(
    r"[ \t]+(?=(?:\*\*)?(?:Q\s*\d+\s*[.:)]|प्रश्न\s*\d+\s*[.:)]|Ans\s*[.:]|उत्तर\s*[.:]))"
    r"|(?<=[.?!\"”])[ \t]+(?=\d{1,3}\.\s+[A-Z][^\n]{8,200}?\?)"  # '... 2. What is X?' numbered questions
)


def strip_table_and_nav(text: str) -> str:
    """RBI pages are one big table: drop menu rows, pipe borders and empty table lines."""
    out = []
    for line in text.split("\n"):
        if _NAV.search(line):
            continue
        line = re.sub(r"^\s*\|\s*|\s*\|\s*$", "", line)
        if re.fullmatch(r"[\s|]*", line) and line.strip():
            continue
        out.append(line)
    return "\n".join(out)


def explode_inline_faq(text: str) -> str:
    """'Q 1. ...? Ans. ... Q 2. ...' on one line -> one Q / A per line (so the FAQ chunker can see them)."""
    return _INLINE_FAQ.sub("\n", text)


def clean(text: str) -> str | None:
    text = explode_inline_faq(strip_table_and_nav(normalise(text)))
    text = normalise(remove_repeated_lines(normalise(text)))
    return text if len(text) >= MIN_CHARS else None


def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
