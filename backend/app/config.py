"""Konfigurasi aplikasi dari environment variable.

Nilai rahasia seperti API key hanya dibaca dari environment atau file
.env lokal. File .env tidak pernah masuk repo, contohnya ada di
.env.example pada root proyek.
"""

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

LlmProvider = Literal["mock", "deepseek", "qwen", "openai"]
EmbeddingProvider = Literal["mock", "openai"]


class Settings(BaseSettings):
    """Pengaturan backend dengan nilai bawaan yang aman untuk demo."""

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "UMKM AI Assistant"
    app_environment: Literal["development", "test", "production"] = "development"

    database_url: str = (
        "postgresql://umkm:umkm@localhost:5432/umkm_ai_assistant"
    )

    # Folder with the business documents, relative to backend/.
    documents_dir: str = "../data/contoh-bengkel"

    llm_provider: LlmProvider = "mock"
    llm_api_key: SecretStr | None = None
    llm_model: str = ""

    embedding_provider: EmbeddingProvider = "mock"
    embedding_api_key: SecretStr | None = None
    embedding_model: str = ""

    admin_username: str = "admin"
    admin_password: SecretStr | None = None

    n8n_booking_webhook_url: str = ""

    max_tokens_per_conversation: int = Field(default=4000, gt=0)
    rate_limit_per_minute: int = Field(default=20, gt=0)

    cors_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:3000"]
    )

    @property
    def uses_mock_llm(self) -> bool:
        """True bila jawaban dibuat tanpa API berbayar."""

        return self.llm_provider == "mock"


@lru_cache
def get_settings() -> Settings:
    """Ambil pengaturan sekali, lalu pakai ulang selama proses berjalan."""

    return Settings()
