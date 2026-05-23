import os
from typing import List

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    ANTHROPIC_API_KEY: str

    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = "pdf_chatbot"
    MONGODB_USERNAME: str = ""
    MONGODB_PASSWORD: str = ""

    PDF_SERVICE_URL: str = "http://localhost:8001"
    PDF_SERVICE_TIMEOUT: int = 30

    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173"
    ]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: List[str] = ["GET", "POST", "PUT", "DELETE"]
    CORS_ALLOW_HEADERS: List[str] = ["*"]

    UPLOAD_FOLDER: str = "app/uploads"
    MAX_UPLOAD_SIZE: int = 52428800

    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"

    VECTOR_STORE_TYPE: str = "chroma"
    EMBEDDINGS_MODEL: str = "text-embedding-3-small"
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

    @property
    def mongodb_url_with_auth(self) -> str:
        # If credentials already in URL (MongoDB Atlas format), use as-is
        if "@" in self.MONGODB_URL:
            return self.MONGODB_URL

        # For local MongoDB with separate credentials
        if self.MONGODB_USERNAME and self.MONGODB_PASSWORD:
            if self.MONGODB_URL.startswith("mongodb+srv://"):
                return self.MONGODB_URL.replace(
                    "mongodb+srv://",
                    f"mongodb+srv://{self.MONGODB_USERNAME}:{self.MONGODB_PASSWORD}@"
                )
            else:
                return self.MONGODB_URL.replace(
                    "mongodb://",
                    f"mongodb://{self.MONGODB_USERNAME}:{self.MONGODB_PASSWORD}@"
                )
        return self.MONGODB_URL


settings = Settings()
