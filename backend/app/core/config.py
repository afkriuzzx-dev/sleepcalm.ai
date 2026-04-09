from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Sleep Calm Premium AI"
    app_env: str = "development"
    app_base_url: str = "http://localhost:8000"
    jwt_secret: str = "change-me-now"
    jwt_expire_minutes: int = 1440
    database_url: str = "sqlite:///./sleepcalm_premium.db"
    openai_api_key: str = ""
    openai_model: str = "gpt-4.1-mini"
    stripe_secret_key: str = ""
    stripe_price_id: str = ""

    model_config = SettingsConfigDict(env_file='.env', extra='ignore')


@lru_cache
def get_settings() -> Settings:
    return Settings()
