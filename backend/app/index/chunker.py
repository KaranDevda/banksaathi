"""Two chunkers: FAQ (one Q+A per chunk) and heading (split on headings, then by tokens)."""
import re
from collections.abc import Callable
from dataclasses import dataclass

TokenCounter = Callable[[str], int]


def whitespace_tokens(text: str) -> int:
    return len(text.split())


_tok = None


def bge_token_counter() -> TokenCounter:
    """Token counter using the bge-m3 tokenizer (falls back to whitespace if unavailable)."""
    global _tok
    try:
        if _tok is None:
            from transformers import AutoTokenizer
            _tok = AutoTokenizer.from_pretrained("BAAI/bge-m3")
        return lambda t: len(_tok.encode(t, add_special_tokens=False))
    except Exception:
        return whitespace_tokens


@dataclass
class Chunk:
    index: int
    section: str
    text: str
    token_count: int


def header(title: str, section: str) -> str:
    return f"Document: {title} | Section: {section}\n"


_Q = re.compile(r"^\s*(?:#+\s*)?(?:\*\*)?(?:Q(?:uestion)?\s*\d*[.:)]|\d+[.)]\s|प्रश्न\s*\d*[.:)]?)?\s*(.+\?)\s*(?:\*\*)?\s*$")


def is_faq(text: str) -> bool:
    return sum(1 for l in text.split("\n") if len(l) < 250 and _Q.match(l) and l.strip().endswith(("?", "?**"))) >= 3


def faq_chunks(text: str, title: str, count: TokenCounter = whitespace_tokens, contextual: bool = True) -> list[Chunk]:
    chunks: list[Chunk] = []
    q: str | None = None
    ans: list[str] = []

    def flush() -> None:
        if q is None:
            return
        body = f"Q: {q}\nA: " + " ".join(a.strip() for a in ans if a.strip())
        full = (header(title, q) if contextual else "") + body
        chunks.append(Chunk(len(chunks), q, full, count(full)))

    for line in text.split("\n"):
        m = _Q.match(line)
        if m and len(line) < 250 and line.strip().rstrip("*").endswith("?"):
            flush()
            q, ans = m.group(1).strip("* "), []
        elif q is not None:
            ans.append(line)
    flush()
    return chunks


def _split_sections(text: str) -> list[tuple[str, str]]:
    path: list[str] = []
    sections: list[tuple[str, list[str]]] = [("", [])]
    for line in text.split("\n"):
        m = re.match(r"^(#+)\s+(.*)$", line)
        if m:
            level = len(m.group(1))
            path = path[: level - 1] + [m.group(2).strip()]
            sections.append((" > ".join(path), []))
        else:
            sections[-1][1].append(line)
    return [(s, "\n".join(b).strip()) for s, b in sections if "\n".join(b).strip()]


def heading_chunks(
    text: str, title: str, count: TokenCounter = whitespace_tokens,
    size: int = 500, overlap: int = 75, contextual: bool = True,
) -> list[Chunk]:
    chunks: list[Chunk] = []
    for section, body in _split_sections(text):
        section = section or title
        h = header(title, section) if contextual else ""
        budget = max(size - count(h), 50)
        words = body.split()
        if count(body) <= budget:
            full = h + body
            chunks.append(Chunk(len(chunks), section, full, count(full)))
            continue
        start = 0
        while start < len(words):
            end = start + 1
            while end < len(words) and count(" ".join(words[start:end + 1])) <= budget:
                end += 1
            piece = " ".join(words[start:end])
            full = h + piece
            chunks.append(Chunk(len(chunks), section, full, count(full)))
            if end >= len(words):
                break
            back = 1
            while back < end - start and count(" ".join(words[end - back - 1:end])) <= overlap:
                back += 1
            start = max(end - back, start + 1)
    return chunks


def chunk_document(text: str, title: str, chunker: str = "heading_500_75",
                   count: TokenCounter = whitespace_tokens, contextual: bool = True) -> list[Chunk]:
    """chunker names: auto_<size>_<overlap> style, e.g. 'heading_500_75', 'heading_300_50',
    'heading_800_75'; append '_nohdr' to drop contextual headers (ablation).
    FAQ pages always use the FAQ chunker (when the name starts with 'heading' or 'faq')."""
    contextual = contextual and not chunker.endswith("_nohdr")
    base = chunker.removesuffix("_nohdr")
    if is_faq(text):
        out = faq_chunks(text, title, count, contextual)
        if out:
            return out
    parts = base.split("_")
    size = int(parts[1]) if len(parts) > 1 else 500
    overlap = int(parts[2]) if len(parts) > 2 else 75
    return heading_chunks(text, title, count, size, overlap, contextual)
