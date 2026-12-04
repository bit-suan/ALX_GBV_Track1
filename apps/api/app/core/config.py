from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Environment-driven configuration for Kelela API (NFR-01, NFR-10, NFR-13)."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    kelela_env: str = Field(default="development")
    kelela_synthetic_mode: bool = Field(default=True)
    database_url: str = Field(
        default="postgresql+psycopg://kelela_dev:change_me_local_only@localhost:5432/kelela_dev"
    )
    session_secret_key: str = Field(default="local-dev-session-secret-replace-me")
    csrf_secret_key: str = Field(default="local-dev-csrf-secret-replace-me")
    allowed_origins: str = Field(default="http://localhost:5173")

    directory_expiry_days: int = Field(default=90, ge=1)
    emergency_number_max_age_days: int = Field(default=90, ge=1)
    referral_no_response_hours: int = Field(default=48, ge=1)

    ai_provider: str = Field(default="disabled")
    addis_ai_api_key: str = Field(default="")
    english_llm_api_key: str = Field(default="")

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
