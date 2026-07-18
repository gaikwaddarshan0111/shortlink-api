from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME : str = "ShortLink API"
    VERSION : str = "1.0.0"

    HOST : str = "127.0.0.1"
    PORT : int = 8000

    DEBUG : bool = True

    DB_HOST : str
    DB_PORT : int = 5432
    DB_NAME : str
    DB_USER : str
    DB_PASSWORD : str

    @computed_field
    @property

    def DATABASE_URL(self) -> str :
        return (
            f"postgrelsql+psycopg://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    model_config = SettingsConfigDict(
        env_file = ".env",
        case_sensitive = True
    )


settings = Settings()