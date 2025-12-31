"""
Configuration centralisée de l'application
"""
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./smart_agri.db"
    
    # API
    API_V1_PREFIX: str = "/api/v1"
    
    # Application
    APP_NAME: str = "Smart Agriculture Decision System"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # CORS
    ALLOWED_ORIGINS: list = ["*"]
    
    class Config:
        env_file = ".env"

settings = Settings()