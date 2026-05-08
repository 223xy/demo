"""Application configuration via environment variables."""
import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Config:
    anthropic_api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    llm_model: str = os.getenv("LLM_MODEL", "claude-haiku-4-5-20251001")
    embedding_model: str = os.getenv(
        "EMBEDDING_MODEL", "all-MiniLM-L6-v2"
    )
    chroma_persist_dir: str = os.getenv(
        "CHROMA_PERSIST_DIR", str(Path(__file__).parent.parent.parent / "data" / "chroma")
    )
    docs_dir: str = os.getenv(
        "DOCS_DIR", str(Path(__file__).parent.parent.parent / "data" / "documents")
    )
    chunk_size: int = 500
    chunk_overlap: int = 100
    top_k_retrieve: int = 10
    max_iterations: int = 3


config = Config()
