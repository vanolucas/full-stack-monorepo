from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class SharedSettings(BaseSettings):
    """Base settings shared across all services.

    Provides database configuration via environment variables.
    Service-specific settings (iris, ava, iris-mcp) compose with this
    via their dependencies module, since services use env_prefix for
    their own settings while shared settings read unprefixed env vars
    (DATABASE_URL).

    Auto-reads from .env file when present for local dev convenience.
    """

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    database_url: str
    database_echo: bool = False
    cors_allowed_origins: str = "http://localhost:5173"


@lru_cache
def get_shared_settings() -> SharedSettings:
    """Return a cached SharedSettings instance. Reads env/config once."""
    return SharedSettings()
