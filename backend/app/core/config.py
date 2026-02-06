import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache
from typing import List, Optional
from pathlib import Path
import secrets

load_dotenv()

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
SESSION_SECRET_KEY = os.getenv("SESSION_SECRET_KEY")
FRONTEND_CALLBACK_URL = os.getenv("FRONTEND_CALLBACK_URL")

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI App"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = secrets.token_urlsafe(32)
    ALGORITHM: str = 'HS256'
    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str
    FRONTEND_URL: str
    FRONTEND_CALLBACK_URL: str
    BACKEND_URL: str

    DATABASE_URL: Optional[str] = None
    SQLITE_DB_NAME: str = "app.db"

    BACKEND_CORS_ORIGINS: List[str] = []

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL

        base_dir = Path.cwd()
        return f"sqlite:///{base_dir / self.SQLITE_DB_NAME}"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

@lru_cache()
def get_settings() -> Settings:
    # settings = Settings()
    # print(settings.model_dump())
    return Settings()
