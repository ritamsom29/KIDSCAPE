import os
from functools import lru_cache
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


class Settings:
    def __init__(self) -> None:
        self.APP_NAME: str = os.getenv("APP_NAME", "KIDSCAPE API")
        self.ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
        self.JWT_SECRET_KEY: str = os.getenv(
            "JWT_SECRET_KEY", "kidscape-dev-secret-change-in-production-9f4c2a"
        )
        self.JWT_ALGORITHM: str = "HS256"
        self.ACCESS_TOKEN_EXPIRE_MINUTES: int = int(
            os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "10080")
        )

        raw_origins = os.getenv(
            "CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
        )
        self.CORS_ORIGINS: list[str] = [
            o.strip().rstrip("/") for o in raw_origins.split(",") if o.strip()
        ]
        self.ALLOW_DEMO_LOGIN: bool = (
            os.getenv("ALLOW_DEMO_LOGIN", "false").strip().lower() == "true"
        )
        self.ADMIN_EMAIL: str = os.getenv("ADMIN_EMAIL", "admin@kidscape.app").strip().lower()
        self.ADMIN_PASSWORD: str = os.getenv("ADMIN_PASSWORD", "admin123")

        db_url = os.getenv("DATABASE_URL", "").strip()
        if db_url.startswith("postgres://"):
            db_url = db_url.replace("postgres://", "postgresql+psycopg2://", 1)
        elif db_url.startswith("postgresql://"):
            db_url = db_url.replace("postgresql://", "postgresql+psycopg2://", 1)
        self.DATABASE_URL: str = db_url or f"sqlite:///{(BASE_DIR / 'kidscape.db').as_posix()}"
        self.IS_POSTGRES: bool = self.DATABASE_URL.startswith("postgresql")

        self.STORAGE_MODE: str = os.getenv("STORAGE_MODE", "auto").lower()
        self.R2_ACCOUNT_ID: str = os.getenv("R2_ACCOUNT_ID", "").strip()
        self.R2_ACCESS_KEY_ID: str = os.getenv("R2_ACCESS_KEY_ID", "").strip()
        self.R2_SECRET_ACCESS_KEY: str = os.getenv("R2_SECRET_ACCESS_KEY", "").strip()
        self.R2_BUCKET_NAME: str = os.getenv("R2_BUCKET_NAME", "kidscape-library").strip()
        self.R2_PUBLIC_URL: str = os.getenv("R2_PUBLIC_URL", "").rstrip("/")

        self.LOCAL_STORAGE_DIR: Path = BASE_DIR / "storage" / "kidscape-library"
        self.LOCAL_STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    @property
    def r2_configured(self) -> bool:
        if self.STORAGE_MODE == "local":
            return False
        return bool(
            self.R2_ACCOUNT_ID
            and self.R2_ACCESS_KEY_ID
            and self.R2_SECRET_ACCESS_KEY
            and self.R2_BUCKET_NAME
        )


@lru_cache()
def get_settings() -> Settings:
    return Settings()
