from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Union
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Recipe FastAPI Backend"
    API_V1_STR: str = "/api"
    
    # Database
    DATABASE_CLIENT: str = "postgres"
    DATABASE_HOST: str = "ep-long-silence-at9zcczd-pooler.c-9.us-east-1.aws.neon.tech"
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = "neondb"
    DATABASE_USERNAME: str = "neondb_owner"
    DATABASE_PASSWORD: str = "npg_iuTrWwVc4Ey6"
    DATABASE_SSL: bool = True
    DATABASE_URL: str | None = None
    
    # Secrets & Tokens
    STRAPI_API_TOKEN: str | None = None
    API_TOKEN: str | None = None
    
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
