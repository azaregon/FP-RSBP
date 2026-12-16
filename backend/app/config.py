"""Application configuration via environment variables."""

from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


def _default_data_dir() -> Path:
    """Resolve the latest canonical `v2/import/` directory by default."""
    # backend/app/config.py -> repo root is 3 levels up
    repo_root = Path(__file__).resolve().parents[2]
    candidate = repo_root / "v2" / "import"
    if candidate.exists():
        return candidate
    return Path("/app/import")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Study Path Planner API"
    app_version: str = "1.0.0"
    reasoning_mode: Literal["mock", "live"] = "live"
    data_dir: Path = _default_data_dir()

    # Optional Neo4j configuration (used by health check and LiveReasoningProvider)
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "studypath123"
    neo4j_enabled: bool = False

    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8080",
    ]


settings = Settings()
