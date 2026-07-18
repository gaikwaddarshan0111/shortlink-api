from pydantic_settings import BaseSettings, SettingConfigDict


class Settings(BaseSettings):
    APP_NAME : str = "ShortLink API"
    VERSION : str = "1.0.0"

    HOST : str = "127.0.0.1"
    PORT : int = 8000

    DEBUG : bool = True

    model_config = SettingConfigDict(
        env_file = ".env",
        case_sensitive = True
    )


settings = Settings()