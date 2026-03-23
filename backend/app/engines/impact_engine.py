from app.core.ai_client import generate


def predict_upgrade_impact(metrics: dict):
    prompt = f"""
You are a deterministic modernization impact predictor.

Rules:
Return concise expected impact only.

METRICS:
{metrics}
"""
    return generate(prompt)