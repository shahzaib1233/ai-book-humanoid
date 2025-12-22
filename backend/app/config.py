import os
from dotenv import load_dotenv
from typing import Optional

# Load environment variables
load_dotenv()

class Config:
    """Configuration class to manage environment variables and application settings."""

    # API Keys
    COHERE_API_KEY: str = os.getenv("COHERE_API_KEY", "")
    QDRANT_URL: str = os.getenv("QDRANT_URL", "")
    QDRANT_API_KEY: str = os.getenv("QDRANT_API_KEY", "")
    NEON_DATABASE_URL: str = os.getenv("NEON_DATABASE_URL", "")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "")

    # Application Settings
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "info")
    MAX_CONTENT_LENGTH: int = int(os.getenv("MAX_CONTENT_LENGTH", "10000"))
    DEFAULT_TOP_K: int = int(os.getenv("DEFAULT_TOP_K", "5"))
    SESSION_EXPIRY_DAYS: int = int(os.getenv("SESSION_EXPIRY_DAYS", "30"))

    # Cohere Settings
    COHERE_CHAT_MODEL: Optional[str] = os.getenv("COHERE_CHAT_MODEL")
    COHERE_TEMPERATURE: float = float(os.getenv("COHERE_TEMPERATURE", "0.3"))
    COHERE_MAX_TOKENS: int = int(os.getenv("COHERE_MAX_TOKENS", "500"))

    # Validation
    @classmethod
    def validate(cls) -> list[str]:
        """Validate that required environment variables are set."""
        errors = []

        if not cls.COHERE_API_KEY:
            errors.append("COHERE_API_KEY is not set")
        if not cls.QDRANT_URL:
            errors.append("QDRANT_URL is not set")
        if not cls.NEON_DATABASE_URL:
            errors.append("NEON_DATABASE_URL is not set")
        if not cls.SECRET_KEY:
            errors.append("SECRET_KEY is not set")

        return errors