from functools import lru_cache
import os

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="Langry ERP Backend", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    app_debug: bool = Field(default=True, alias="APP_DEBUG")
    app_port: int = Field(default=8000, alias="APP_PORT")
    database_url: str = Field(default="sqlite:///./langry.db", alias="DATABASE_URL")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    secret_key: str = Field(default="", alias="SECRET_KEY")
    api_tokens: str = Field(default="", alias="API_TOKENS")
    allow_insecure_dev_auth: bool = Field(default=False, alias="ALLOW_INSECURE_DEV_AUTH")
    cors_allow_origins: str = Field(default="http://localhost:3000", alias="CORS_ALLOW_ORIGINS")
    cors_allow_credentials: bool = Field(default=False, alias="CORS_ALLOW_CREDENTIALS")

    # Use ENV_FILE if set, otherwise default to Docker env path
    model_config = SettingsConfigDict(
        env_file=os.environ.get("ENV_FILE", "backend/deploy/env/api.env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

    def parsed_api_tokens(self) -> set[str]:
        return {token.strip() for token in self.api_tokens.split(",") if token.strip()}

    def parsed_cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_allow_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
