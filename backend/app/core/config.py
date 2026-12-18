"""Application configuration loaded securely from environment variables."""
import os
from typing import List


def _load_dotenv_if_present(env_path: str = ".env") -> None:
    if not os.path.exists(env_path):
        return
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))


_load_dotenv_if_present()


class Settings:
    def __init__(self, database_url: str | None = None):
        self.app_name: str = os.getenv("APP_NAME", "HCL InterviewPro AI API")
        self.app_env: str = os.getenv("APP_ENV", "development")
        self.gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")
        self.gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
        self.database_url: str = database_url or os.getenv("DATABASE_URL", "sqlite:///./data/interviewpro.db")
        self.allowed_origins: str = os.getenv(
            "ALLOWED_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
        )

    @property
    def origins_list(self) -> List[str]:
        return [o.strip() for o in self.allowed_origins.split(",") if o.strip()]

    @property
    def sqlite_path(self) -> str:
        prefix = "sqlite:///"
        if self.database_url.startswith(prefix):
            return self.database_url[len(prefix):]
        return "./data/interviewpro.db"


settings = Settings()
