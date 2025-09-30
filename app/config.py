# ./app/config.py
import os
from dotenv import load_dotenv

#  config for the application

load_dotenv()

class Settings:
    TELEGRAM_TOKEN: str = os.getenv("TELEGRAM_TOKEN", "")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./personal_agent.db")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    API_BASE: str = os.getenv("API_BASE", "http://localhost:8000")

    @property
    def telegram_base_url(self) -> str:
        if not self.TELEGRAM_TOKEN:
            raise ValueError("TELEGRAM_TOKEN is missing in environment")
        return f"https://api.telegram.org/bot{self.TELEGRAM_TOKEN}"

settings = Settings()
