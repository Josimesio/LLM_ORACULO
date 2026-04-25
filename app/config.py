import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").lower()

    OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    APP_SECRET_KEY = os.getenv("APP_SECRET_KEY", "dev-secret-key")
