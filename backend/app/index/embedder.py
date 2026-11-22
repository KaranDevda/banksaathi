"""bge-m3 embeddings (1024-d, normalised so cosine similarity == dot product)."""
from functools import lru_cache

from app.config import get_settings


@lru_cache
def _model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(get_settings().embed_model)


def embed(texts: list[str], batch_size: int = 32) -> list[list[float]]:
    out = _model().encode(texts, batch_size=batch_size, normalize_embeddings=True, show_progress_bar=False)
    return out.tolist()


def embed_one(text: str) -> list[float]:
    return embed([text])[0]
