from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    database_url: str = "mysql+pymysql://root:password@localhost:3306/inventory_db"
    secret_key: str = "your-secret-key-here-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    cors_origins: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    environment: str = "development"

    class Config:
        env_file = ".env"


settings = Settings()