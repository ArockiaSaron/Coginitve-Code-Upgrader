import os
from dotenv import load_dotenv

# LOAD .env
load_dotenv()


class Settings:
    APP_NAME: str = "Cognitive Code Upgrader"

    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./app.db"
    )

    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret")

    # =====================
    # AI MODE
    # =====================
    USE_CLOUD: bool = os.getenv("USE_CLOUD", "false").lower() == "true"

    # =====================
    # LOCAL MODEL
    # =====================
    LOCAL_MODEL: str = os.getenv("LOCAL_MODEL", "qwen2.5-coder:1.5b")

    # =====================
    # CLOUD
    # =====================
    OPENROUTER_API_KEY: str | None = os.getenv("OPENROUTER_API_KEY")
    CLOUD_MODEL: str = os.getenv("CLOUD_MODEL", "qwen/qwen3-coder:free")

    FALLBACK_MODELS: list[str] = (
        os.getenv("FALLBACK_MODELS", "").split(",")
        if os.getenv("FALLBACK_MODELS")
        else []
    )

    # =====================
    # DETERMINISM
    # =====================
    AI_TEMPERATURE: float = float(os.getenv("AI_TEMPERATURE", "0"))
    AI_TOP_P: float = float(os.getenv("AI_TOP_P", "1"))
    AI_MAX_TOKENS: int = int(os.getenv("AI_MAX_TOKENS", "4000"))


settings = Settings()