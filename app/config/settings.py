from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import computed_field

class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    # --------------------------
    # Application
    # --------------------------
    app_name: str = "GenAI Investment Platform"
    app_env: str = "development"
    log_level: str = "INFO"

    # --------------------------
    # PostgreSQL
    # --------------------------
    db_host: str
    db_port: int = 5432
    db_name: str
    db_user: str
    db_password: str

    # --------------------------
    # Google
    # --------------------------
    google_credentials_path: str

    # --------------------------
    # OpenAI
    # --------------------------
    openai_api_key: str = ""
    openai_model: str = "gpt-5"

    @computed_field
    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg://"
            f"{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}"
            f"/{self.db_name}"
        )


settings = Settings()