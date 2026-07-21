from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Automação de Atendimento no Telegram"
    app_version: str = "0.2.0"
    database_url: str
    automacao_telegram_bot_token: str = "not-configured"
    automacao_telegram_bot_username: str = "not-configured"
    automacao_telegram_webhook_secret: str
    log_level: str = "INFO"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
