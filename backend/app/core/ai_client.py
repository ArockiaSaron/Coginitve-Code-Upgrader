import hashlib
import json
import requests
from typing import List, Optional

from app.core.config import settings


OLLAMA_URL = "http://localhost:11434/api/generate"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

_prompt_cache: dict[str, str] = {}


# =====================================================
# CLEAN AI OUTPUT
# =====================================================

def _clean_ai_output(text: str) -> str:
    """
    Removes markdown code blocks like ```json ... ```
    so the system stores clean output.
    """
    if not text:
        return text

    text = text.strip()

    if text.startswith("```"):
        parts = text.split("```")
        if len(parts) >= 2:
            text = parts[1]

        text = text.replace("json", "", 1).strip()

    return text


# =====================================================
# CACHE
# =====================================================

def _hash_prompt(prompt: str, model: str, temperature: float) -> str:
    raw = f"{model}|temp={temperature}|{prompt}"
    return hashlib.sha256(raw.encode()).hexdigest()


def _cache_get(key: str) -> Optional[str]:
    return _prompt_cache.get(key)


def _cache_set(key: str, value: str):
    _prompt_cache[key] = value


# =====================================================
# LOCAL (OLLAMA)
# =====================================================

def _call_ollama(prompt: str, model: str, temperature: float) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
                "top_p": settings.AI_TOP_P,
            },
        },
        timeout=120,
    )

    response.raise_for_status()
    return response.json().get("response", "")


# =====================================================
# CLOUD (OPENROUTER)
# =====================================================

def _call_openrouter(prompt: str, model: str, temperature: float) -> str:
    if not settings.OPENROUTER_API_KEY:
        raise RuntimeError("No OpenRouter key")

    response = requests.post(
        OPENROUTER_URL,
        headers={
            "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": temperature,
            "top_p": settings.AI_TOP_P,
            "max_tokens": settings.AI_MAX_TOKENS,
        },
        timeout=120,
    )

    response.raise_for_status()
    data = response.json()

    return data["choices"][0]["message"]["content"]


# =====================================================
# PUBLIC GENERATE (WITH TEMP CONTROL + FALLBACK)
# =====================================================

def generate(prompt: str, temperature: Optional[float] = None) -> str:
    """
    Enterprise AI wrapper.
    Supports temperature override.
    Cleans markdown responses.
    """

    temp = temperature if temperature is not None else settings.AI_TEMPERATURE

    primary_model = (
        settings.CLOUD_MODEL if settings.USE_CLOUD else settings.LOCAL_MODEL
    )

    cache_key = _hash_prompt(prompt, primary_model, temp)
    cached = _cache_get(cache_key)
    if cached:
        return cached

    models: List[str] = [primary_model] + settings.FALLBACK_MODELS

    for model in models:
        try:
            if settings.USE_CLOUD:
                result = _call_openrouter(prompt, model, temp)
            else:
                result = _call_ollama(prompt, model, temp)

            if result:
                result = _clean_ai_output(result)

                _cache_set(cache_key, result)
                return result

        except Exception:
            continue

    return "AI_UNAVAILABLE"


# =====================================================
# HEALTH CHECK
# =====================================================

def ai_available() -> bool:
    try:
        test = generate(
            "Return exactly OK and nothing else.",
            temperature=0.0,
        )
        return test.strip() == "OK"
    except Exception:
        return False