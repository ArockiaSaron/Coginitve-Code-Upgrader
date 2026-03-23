from app.core.ai_client import generate


def generate_migration_plan(analysis_metrics: dict):
    prompt = f"""
You are a deterministic software migration planner.

Rules:
- Do not explain
- Return concise step-by-step modernization plan
- Focus on upgrade order

METRICS:
{analysis_metrics}
"""
    return generate(prompt)