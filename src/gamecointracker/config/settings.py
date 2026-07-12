from enum import StrEnum

from pydantic_settings import BaseSettings, SettingsConfigDict


class Environment(StrEnum):
    DEVELOPMENT = "development"
    TEST = "test"
    PRODUCTION = "production"


class ApplicationSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="GAMECOINTRACKER_",
        extra="ignore",
    )
    app_name: str = "GameCoinTracker"
    environment: Environment = Environment.DEVELOPMENT
    debug: bool = False


def get_settings() -> ApplicationSettings:
    return ApplicationSettings()
