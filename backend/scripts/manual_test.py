"""Runs ~20 manual questions through retrieval + generation and prints answers with sources."""
import asyncio

from app.generation.citations import verify
from app.generation.generator import stream_answer
from app.retrieval.pipeline import retrieve

QUESTIONS = [
    ("What documents are required for KYC?", []),
    ("How do I file a complaint with the RBI Ombudsman?", []),
    ("What is the DICGC deposit insurance limit?", []),
    ("What is the time limit for UPI dispute resolution?", []),
    ("What are my rights as a bank customer?", []),
    ("Can I complain online about my bank?", []),
    ("How long does a bank have to reply to my complaint?", []),
    ("What happens to my deposits if my bank fails?", []),
    ("केवाईसी के लिए कौन से दस्तावेज़ चाहिए?", []),
    ("यूपीआई से गलत खाते में पैसे चले गए तो क्या करें?", []),
    ("बैंक डूबने पर मेरी जमा राशि का क्या होगा?", []),
    ("लोकपाल में शिकायत कैसे करें?", []),
    ("UPI se galat account mein paise chale gaye, ab kya karu?", []),
    ("Bank ne meri complaint ka reply nahi diya, kya karu?", []),
    ("KYC update kaise karte hain?", []),
    ("DICGC kitne paise tak insure karta hai?", []),
    ("aur iska time limit?", [{"role": "user", "content": "UPI se galat paise chale gaye, kya karu?"},
                              {"role": "assistant", "content": "Apne bank mein complaint karein [1]."}]),
    ("Best stock to buy this month?", []),
    ("Which bank has the best FD rate right now?", []),
    ("Who won the cricket world cup?", []),
]


async def main() -> None:
    for q, hist in QUESTIONS:
        r = retrieve(q, hist)
        raw = ""
        async for p in stream_answer(q, hist, r.chunks):
            if isinstance(p, str):
                raw += p
        ans, cited, nc = verify(raw, len(r.chunks), r.rewrite.language)
        print(f"\n=== {q}\nlang={r.rewrite.language} rewrite={r.rewrite.search_query_en!r} not_covered={nc}\n{ans}")
        for n in cited:
            c = r.chunks[n - 1]
            print(f"  [{n}] {c['title']} — {c['source_url']}")


if __name__ == "__main__":
    asyncio.run(main())
