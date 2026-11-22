import re

_DEV = re.compile(r"[ऀ-ॿ]")
_LAT = re.compile(r"[A-Za-z]")


def detect_script(text: str) -> str:
    d, l = len(_DEV.findall(text)), len(_LAT.findall(text))
    if d == 0 and l == 0:
        return "none"
    return "devanagari" if d > l else "latin"


def language_match(expected: str, answer: str) -> bool | None:
    """en/hinglish -> Latin script, hi -> Devanagari. Hinglish vs English needs the judge."""
    s = detect_script(answer)
    if s == "none":
        return None
    return s == "devanagari" if expected == "hi" else s == "latin"
