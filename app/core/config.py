from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import validator
import os
from pathlib import Path


class Settings(BaseSettings):
    # Project Information
    PROJECT_NAME: str = "Language Barrier"
    VERSION: str = "1.0.0"
    AUTHOR: str = "Praja Rosan"
    API_V1_STR: str = "/api/v1"
    DEBUG: bool = True
    
    # Database Configuration
    DATABASE_URL: Optional[str] = None
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_USER: str = "username"
    DATABASE_PASSWORD: str = "password"
    DATABASE_NAME: str = "language_barrier"
    
    @validator("DATABASE_URL", pre=True)
    def assemble_db_connection(cls, v: Optional[str], values: dict) -> str:
        if isinstance(v, str) and v:
            return v
        # Use SQLite for local development - no database server required
        return "sqlite:///./language_barrier.db"
    
    # OpenAI Configuration
    OPENAI_API_KEY: str = ""
    
    # Redis Configuration
    REDIS_URL: str = "redis://localhost:6379"
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    
    # Security
    SECRET_KEY: str = "super-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    @validator("ALLOWED_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v: str) -> List[str]:
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v
    
    # Audio Processing
    AUDIO_SAMPLE_RATE: int = 16000
    AUDIO_CHUNK_SIZE: int = 1024
    AUDIO_FORMAT: str = "wav"
    MAX_AUDIO_FILE_SIZE: int = 10485760  # 10MB
    ALLOWED_AUDIO_EXTENSIONS: List[str] = ["wav", "mp3", "m4a", "flac"]
    
    @validator("ALLOWED_AUDIO_EXTENSIONS", pre=True)
    def assemble_audio_extensions(cls, v: str) -> List[str]:
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v
    
    # Translation Settings
    DEFAULT_SOURCE_LANGUAGE: str = "ja"  # Japanese
    DEFAULT_TARGET_LANGUAGE: str = "en"  # English
    TRANSLATION_TIMEOUT: int = 10
    
    # Cultural Context
    ENABLE_CULTURAL_TIPS: bool = True
    CONTEXT_DETECTION_THRESHOLD: float = 0.7
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # File paths
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    UPLOAD_DIR: Path = BASE_DIR / "uploads"
    LOGS_DIR: Path = BASE_DIR / "logs"
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Create directories if they don't exist
        self.UPLOAD_DIR.mkdir(exist_ok=True)
        self.LOGS_DIR.mkdir(exist_ok=True)
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings() 