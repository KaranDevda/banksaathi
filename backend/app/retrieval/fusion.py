"""Reciprocal Rank Fusion: score(d) = sum over lists of 1 / (k + rank), rank starting at 1."""


def rrf(ranked_lists: list[list[dict]], k: int = 60, top: int = 40) -> list[dict]:
    scores: dict[int, float] = {}
    items: dict[int, dict] = {}
    for lst in ranked_lists:
        for rank, item in enumerate(lst, start=1):
            scores[item["id"]] = scores.get(item["id"], 0.0) + 1.0 / (k + rank)
            items.setdefault(item["id"], item)
    ordered = sorted(scores, key=lambda i: scores[i], reverse=True)[:top]
    return [{**items[i], "rrf": scores[i]} for i in ordered]
