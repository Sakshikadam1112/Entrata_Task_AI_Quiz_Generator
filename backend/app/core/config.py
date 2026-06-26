"""Application configuration loaded from environment variables."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for the FastAPI application."""

    app_name: str = Field(default="AI-Powered Knowledge Quiz Builder", alias="APP_NAME")
    app_version: str = Field(default="0.1.0", alias="APP_VERSION")
    app_env: str = Field(default="development", alias="APP_ENV")
    api_prefix: str = Field(default="/api/v1", alias="API_PREFIX")

    mongodb_url: str = Field(default="", alias="MONGODB_URL")
    database_name: str = Field(default="knowledge_quiz_builder", alias="DATABASE_NAME")

    jwt_secret_key: str = Field(default="change-me-in-env", alias="JWT_SECRET_KEY")
    jwt_algorithm: str = Field(default="HS256", alias="JWT_ALGORITHM")
    access_token_expire_minutes: int = Field(default=60, alias="ACCESS_TOKEN_EXPIRE_MINUTES")

    groq_api_key: str = Field(default="", alias="GROQ_API_KEY")
    groq_model: str = Field(default="llama-3.3-70b-versatile", alias="GROQ_MODEL")
    groq_temperature: float = Field(default=0.4, alias="GROQ_TEMPERATURE")
    groq_max_tokens: int = Field(default=4000, alias="GROQ_MAX_TOKENS")
    groq_timeout: float = Field(default=30.0, alias="GROQ_TIMEOUT")
    groq_api_url: str = Field(
        default="https://api.groq.com/openai/v1/chat/completions",
        alias="GROQ_API_URL",
    )
    wikipedia_api_url: str = Field(
        default="https://en.wikipedia.org/w/api.php",
        alias="WIKIPEDIA_API_URL",
    )
    wikipedia_api_base: str = Field(
        default="https://en.wikipedia.org/api/rest_v1",
        alias="WIKIPEDIA_API_BASE",
    )
    wikipedia_max_content_length: int = Field(default=4000, alias="WIKIPEDIA_MAX_CONTENT_LENGTH")
    wikipedia_timeout: float = Field(default=15.0, alias="WIKIPEDIA_TIMEOUT")

    frontend_url: str = Field(default="http://localhost:5173", alias="FRONTEND_URL")
    cors_allowed_origins: str = Field(
        default="http://localhost:5173,http://127.0.0.1:5173",
        alias="CORS_ALLOWED_ORIGINS",
    )
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    @property
    def allowed_origins(self) -> list[str]:
        """Return CORS origins as a normalized list."""
        origins = [origin.strip() for origin in self.cors_allowed_origins.split(",")]
        origins.append(self.frontend_url)
        return sorted({origin for origin in origins if origin})


@lru_cache
def get_settings() -> Settings:
    """Return a cached settings instance."""
    return Settings()


settings = get_settings()
