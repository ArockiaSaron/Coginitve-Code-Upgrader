import os

from app.core.ai_client import generate
from app.utils.diff_utils import create_diff

from app.engines.pattern_upgrade_engine import apply_pattern_upgrade


# =====================================================
# FILE CATEGORY FILTER
# =====================================================

UPGRADEABLE = {"backend", "frontend", "script", "infra"}


def should_upgrade(file_record):
    return file_record["category"] in UPGRADEABLE


# =====================================================
# CLEAN AI OUTPUT
# =====================================================

def clean_llm_output(text: str):

    if not text:
        return text

    bad_tokens = [
        "```python",
        "```javascript",
        "```html",
        "```dockerfile",
        "```json",
        "```",
    ]

    for token in bad_tokens:
        text = text.replace(token, "")

    return text.strip()


# =====================================================
# AI MODERNIZATION PROMPT
# =====================================================

def ai_upgrade(original: str, language: str):

    prompt = f"""
You are a deterministic code modernization engine.

Rules:
- Preserve original behavior
- Only modify outdated syntax
- Do NOT rewrite entire files
- Do NOT add explanations
- Do NOT add markdown
- Return ONLY upgraded code

Language: {language}

Code:
{original}
"""

    upgraded = generate(prompt, temperature=0.1)

    if upgraded == "AI_UNAVAILABLE":
        return None

    return clean_llm_output(upgraded)


# =====================================================
# MAIN UPGRADE FUNCTION
# =====================================================

def upgrade_file(path: str, language: str):

    with open(path, "r", errors="ignore") as f:
        original = f.read()

    language = (language or "").lower()

    # -------------------------------------------------
    # PATTERN UPGRADE FIRST
    # -------------------------------------------------

    pattern_result = apply_pattern_upgrade(language, original)

    if pattern_result and pattern_result != original:

        diff = create_diff(original, pattern_result)

        return {
            "original": original,
            "upgraded": pattern_result,
            "diff": diff,
        }

    # -------------------------------------------------
    # AI FALLBACK
    # -------------------------------------------------

    upgraded = ai_upgrade(original, language)

    if not upgraded:
        return None

    diff = create_diff(original, upgraded)

    return {
        "original": original,
        "upgraded": upgraded,
        "diff": diff,
    }