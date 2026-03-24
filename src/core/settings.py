from enum import StrEnum
from pydantic import (
    Field,
    HttpUrl,
    TypeAdapter,
    SecretStr
)
from dotenv import find_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseType(StrEnum):
    SQLITE = "sqlite" 
    POSTGRES = "postgres"
    MONGO = "mongo"


def check_str_is_http(x: str) -> str:
    http_url_adapter = TypeAdapter(HttpUrl)
    return str(http_url_adapter.validate_python(x))


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=find_dotenv(),
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",
        validate_default=False
    )
    MODE: str | None = None

    HOST: str = None
    PORT: int = None
    GRACEFUL_SHUTDOWN_TIMEOUT: int = None

    DEFAULT_MODEL: str | None = None

    OLLAMA_MODEL: str | None = None

    # POSTGRESS CONFIG
    POSTGRES_APPLICATION_NAME: str = None

    POSTGRES_USER: str | None = None
    POSTGRES_PASSWORD: SecretStr | None = None
    POSTGRES_HOST: str | None = None
    POSTGRES_PORT: int | None = None
    POSTGRES_DB: str | None = None

    POSTGRES_MIN_CONNECTION_PER_POOL: int = None
    POSTGRES_MAX_CONNECTION_PER_POOL: int = None


settings = Settings()
