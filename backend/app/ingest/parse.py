"""Parse raw HTML (trafilatura) and PDF (PyMuPDF) into markdown-ish text with # headings."""
import re


def parse_html(raw: bytes) -> tuple[str, str]:
    import trafilatura

    html = raw.decode("utf-8", errors="replace")
    text = trafilatura.extract(
        html, output_format="markdown", include_formatting=True, include_tables=True,
        favor_recall=True,
    ) or ""
    meta = trafilatura.extract_metadata(html)
    title = (meta.title if meta and meta.title else "") or _first_heading(text) or "Untitled"
    return title.strip(), text


def parse_pdf(raw: bytes) -> tuple[str, str]:
    import fitz  # PyMuPDF

    doc = fitz.open(stream=raw, filetype="pdf")
    parts: list[str] = []
    for page in doc:
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                spans = line["spans"]
                t = "".join(s["text"] for s in spans).strip()
                if not t:
                    continue
                if _is_heading(t, spans):
                    t = "## " + t
                parts.append(t)
    text = "\n".join(parts)
    title = (doc.metadata or {}).get("title") or _first_heading(text) or (parts[0] if parts else "Untitled")
    return title.strip().lstrip("# "), text


def _is_heading(t: str, spans: list[dict]) -> bool:
    bold = all(s["flags"] & 16 for s in spans)
    return len(t) < 100 and (bold or re.match(r"^(chapter|section|part)\s+[\dIVX]+", t, re.I) is not None)


def _first_heading(text: str) -> str | None:
    m = re.search(r"^#+\s*(.+)$", text, re.M)
    return m.group(1) if m else None


def published_date(text: str) -> str | None:
    m = re.search(r"\b(\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4})\b", text[:3000])
    return m.group(1) if m else None
