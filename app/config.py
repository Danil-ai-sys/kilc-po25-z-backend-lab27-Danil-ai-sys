from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "My API"
    database_url: str = "sqlite:///app.db"
    secret_key: str                       # no default: the app does not start without it
    access_token_minutes: int = 15        # short: it cannot be taken back
    refresh_token_days: int = 7           # long: kept in the database, can be taken back


settings = Settings()
