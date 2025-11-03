"""Configuration management using pydantic-settings."""

from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Odoo Configuration
    odoo_url: str = Field(..., description="Odoo instance URL")
    odoo_database: str = Field(..., description="Odoo database name")
    odoo_username: str = Field(..., description="Odoo username")
    odoo_password: SecretStr = Field(..., description="Odoo password")

    # Telegram Configuration
    telegram_bot_token: SecretStr = Field(..., description="Telegram bot token from BotFather")

    # n8n Configuration
    n8n_webhook_url: str = Field(..., description="n8n webhook URL")
    n8n_api_key: SecretStr = Field(..., description="n8n API key")

    # Application Settings
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        default="INFO", description="Logging level"
    )
    environment: Literal["development", "staging", "production"] = Field(
        default="development", description="Application environment"
    )


def get_settings() -> Settings:
    """Get application settings singleton."""
    return Settings()  # type: ignore[call-arg]
