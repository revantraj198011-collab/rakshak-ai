from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://rakshak:rakshak@postgres:5432/rakshak"
    virustotal_api_key: str | None = None
    sandbox_service_url: str = "http://sandbox:8080"
    report_threshold: float = 7.0
    rate_limit_per_minute: int = 60

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
