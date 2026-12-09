from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Union
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Recipe FastAPI Backend"
    API_V1_STR: str = "/api"

    # Database
    DATABASE_CLIENT: str = "postgres"
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = "app_db"
    DATABASE_USERNAME: str = "postgres"
    DATABASE_PASSWORD: str = "postgres"
    DATABASE_SSL: bool = False
    DATABASE_URL: str | None = None

    # Secrets & Tokens
    API_TOKEN: str | None = None
    STRAPI_API_TOKEN: str | None = None  # legacy compatibility only

    # Web Push (VAPID)
    VAPID_PUBLIC_KEY: str | None = None
    VAPID_PRIVATE_KEY: str | None = None
    VAPID_CLAIM_EMAIL: str = "mailto:admin@example.com"
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

    def get_database_url(self, async_driver: bool = True) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        
        driver = "postgresql+asyncpg" if async_driver else "postgresql+psycopg2"
        ssl_param = "?ssl=require" if self.DATABASE_SSL else ""
        
        return f"{driver}://{self.DATABASE_USERNAME}:{self.DATABASE_PASSWORD}@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}{ssl_param}"

settings = Settings()
