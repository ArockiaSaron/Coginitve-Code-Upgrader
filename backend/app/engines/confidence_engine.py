from app.core.ai_client import generate


def heuristic_score(diff: str):
    size = len(diff)

    if size < 200:
        return 0.9
    if size < 1000:
        return 0.7
    return 0.5


def ai_confidence(original: str, upgraded: str):
    prompt = f"""
You are a deterministic upgrade safety evaluator.

Rules:
- Return a single number between 0 and 1
- Do not explain

ORIGINAL LENGTH: {len(original)}
UPGRADED LENGTH: {len(upgraded)}
"""
    return generate(prompt)


def confidence_score(original: str, upgraded: str, diff: str):
    h = heuristic_score(diff)

    ai = ai_confidence(original, upgraded)

    try:
        ai_val = float(ai)
    except:
        ai_val = 0.5

    return round((h + ai_val) / 2, 2)