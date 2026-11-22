"""All settings and feature flags. Experiments are just different env/config values."""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=(".env", "../.env"), extra="ignore")

    database_url: str = "postgresql://banksaathi:banksaathi@localhost:5432/banksaathi"
    environment: str = "dev"
    debug_key: str = ""
    cors_origins: str = "http://localhost:3000"
    daily_request_cap: int = 500
    rate_limit: str = "10/minute"
    max_question_chars: int = 500

    # models
    # LLM: any OpenAI-compatible endpoint. Free options: ollama (local), gemini (free tier), groq (free tier)
    llm_provider: str = "ollama"  # ollama | gemini | groq | custom
    llm_base_url: str = ""  # optional override; defaults come from the provider
    llm_api_key: str = ""  # not needed for ollama
    llm_model: str = "qwen2.5:7b"
    judge_model: str = ""  # empty = same model as llm_model
    llm_price_in_per_mtok: float = 0.0  # free by default; set if you move to a paid model
    llm_price_out_per_mtok: float = 0.0
    llm_timeout: float = 120.0
    embed_model: str = "BAAI/bge-m3"
    rerank_model: str = "BAAI/bge-reranker-v2-m3"

    # retrieval feature flags
    use_rewrite: bool = True
    use_keyword: bool = True
    use_vector: bool = True
    use_rerank: bool = True
    candidates_per_search: int = 30
    fused_k: int = 40
    final_k: int = 5
    rrf_k: int = 60
    rerank_min_score: float | None = None
    chunker: str = "heading_500_75"

    # generation
    temperature: float = 0.2
    max_tokens: int = 700


@lru_cache
def get_settings() -> Settings:
    return Settings()
