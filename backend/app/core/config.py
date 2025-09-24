from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    # Database
    database_url: str = "sqlite:///./ielts_grading.db"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # JWT
    secret_key: str = "your-secret-key-here"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Google AI API
    google_api_key: str = "AIzaSyCoFTfqOUr9K8Lg4v-mSR_Ou63YqQyv-r0"

    # AI Models
    # Per system policy: primary = gemma-3-27b; fallbacks = gemini-1.5-flash, gemini-2.5-flash-lite
    # Note: If a model name is unavailable in current provider, AI client will auto-fallback.
    primary_model: str = "gemma-3-27b"
    fallback_models: str = "gemini-1.5-flash,gemini-2.5-flash-lite"

    # Celery
    celery_broker_url: str = "redis://localhost:6379/1"
    celery_result_backend: str = "redis://localhost:6379/2"

    # Application
    debug: bool = True
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    # API Configuration
    api_v1_str: str = "/api/v1"
    project_name: str = "IELTS Essay Grading System"

    class Config:
        env_file = ".env"

settings = Settings()
