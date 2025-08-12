from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # 應用程式基本設定
    app_name: str = "FastAPI JWT SQLite Demo"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # JWT 設定
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # 資料庫設定
    database_url: str = "sqlite:///./app.db"
    
    # 安全設定
    cors_origins: list = ["*"]
    
    class Config:
        env_file = ".env"


settings = Settings()
