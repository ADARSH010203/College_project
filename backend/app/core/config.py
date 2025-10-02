from typing import List, Union, Optional
from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl, validator

class Settings(BaseSettings):
    PROJECT_NAME: str = "Multi-domain Document Analysis"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "your-secret-key-here"  # Change in production
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []
    
    # Database
    MONGODB_URL: str = "mongodb://root:example@mongodb:27017"
    MONGODB_DATABASE: str = "document_analysis"
    
    # Redis
    REDIS_URL: str = "redis://redis:6379/0"
    
    # Storage
    S3_ENDPOINT: str = "minio:9000"
    S3_ACCESS_KEY: str = "minioadmin"
    S3_SECRET_KEY: str = "minioadmin"
    S3_BUCKET_NAME: str = "documents"
    S3_REGION: str = "us-east-1"
    S3_SECURE: bool = False
    
    # File upload
    MAX_UPLOAD_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_FILE_TYPES: List[str] = [
        "application/pdf",
        "image/jpeg",
        "image/png",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "text/plain"
    ]
    
    # LLM
    GROQ_API_KEY: str = ""
    
    # Chroma
    CHROMA_ENDPOINT: str = ""
    
    # Local storage path
    LOCAL_STORAGE_PATH: str = "./local_storage"
    TEMP_UPLOAD_DIR: str = "./uploads"
    
    @validator("BACKEND_CORS_ORIGINS")
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)
    
    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()