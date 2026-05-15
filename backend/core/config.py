import os
from dataclasses import dataclass

@dataclass
class Settings:
    APP_NAME: str = "Brewed Haven Cafe API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

    # JWT
    JWT_SECRET: str = os.getenv("JWT_SECRET", "brewed-haven-super-secret-2024")
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60 * 24  # 24 hours

    # Database
    DB_PATH: str = os.getenv("DB_PATH", "cafe.db")

    # CORS
    ALLOWED_ORIGINS: list = None

    def __post_init__(self):
        self.ALLOWED_ORIGINS = os.getenv(
            "ALLOWED_ORIGINS", "http://localhost:3000"
        ).split(",")


settings = Settings()
