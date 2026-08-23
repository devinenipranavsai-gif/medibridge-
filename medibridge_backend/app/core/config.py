"""
Application Configuration Module
Using Pydantic v2 and pydantic-settings for robust environment configuration.
"""
from typing import List, Union
from pydantic import AnyHttpUrl, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "MediBridge AI Backend"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    PORT: int = 8000
    HOST: str = "0.0.0.0"

    # Database
    DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/medibridge_db"
    DATABASE_URL_TEST: str = "sqlite:///./test.db"

    # Security & JWT
    JWT_SECRET: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    # AI Service Configuration
    AI_PROVIDER: str = "gemini"  # "gemini" or "mock"
    AI_API_KEY: str = ""
    AI_MODEL_NAME: str = "gemini-3.7-flash"

    # External APIs
    MAPS_API_KEY: str = ""
    GPS_SIMULATION_SPEED_MULTIPLIER: float = 1.0

    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "*"
    ]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True
    )


settings = Settings()
