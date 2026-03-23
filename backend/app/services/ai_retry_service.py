from sqlalchemy.orm import Session
from app.models.analysis import Analysis
from app.core.ai_client import generate


def retry_ai_for_analysis(db: Session, analysis_id: str):
    analysis = db.get(Analysis, analysis_id)

    if not analysis:
        return None

    metrics = analysis.metrics or {}

    architecture = metrics.get("architecture")
    total_risk = int(analysis.risk_score or 0)

    # ===== retry AI =====

    arch_ai = generate(f"""
Return concise architecture insight only.

ARCHITECTURE:
{architecture}
""")

    risk_ai = generate(f"""
Return concise risk reasoning only.

TOTAL_RISK_SCORE: {total_risk}
""")

    sec_ai = generate(f"""
Return concise mitigation guidance only.

SECURITY_PRESENT: {total_risk > 0}
""")

    # ===== update metrics =====

    metrics["ai_architecture"] = None if arch_ai == "AI_UNAVAILABLE" else arch_ai
    metrics["ai_risk"] = None if risk_ai == "AI_UNAVAILABLE" else risk_ai
    metrics["ai_security"] = None if sec_ai == "AI_UNAVAILABLE" else sec_ai

    metrics["ai_status"] = {
        "architecture": "ok" if metrics["ai_architecture"] else "unavailable",
        "risk": "ok" if metrics["ai_risk"] else "unavailable",
        "security": "ok" if metrics["ai_security"] else "unavailable",
    }

    analysis.metrics = metrics
    db.commit()

    return analysis