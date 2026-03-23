from app.core.database import SessionLocal
from app.models.analysis import Analysis
from app.models.job import Job
from app.core.ai_client import generate
from sqlalchemy.orm.attributes import flag_modified
from app.core.prompt_policy import (
    architecture_prompt,
    risk_prompt,
    security_prompt,
    migration_prompt,
    impact_prompt,
)


def background_ai_retry(job_id: str, analysis_id: str):
    db = SessionLocal()

    try:
        job = db.get(Job, job_id)
        analysis = db.get(Analysis, analysis_id)

        if not analysis:
            job.status = "failed"
            db.commit()
            return

        architecture = analysis.metrics.get("architecture")
        total_risk = analysis.risk_score
        total_debt = analysis.tech_debt_score
        dependencies = analysis.metrics.get("dependencies", [])

        # =========================
        # Architecture Insight
        # =========================
        arch_ai = generate(architecture_prompt(architecture),temperature=0.1)

        # =========================
        # Risk Reasoning
        # =========================
        risk_ai = generate(risk_prompt(total_risk),temperature=0.1)

        # =========================
        # Security Guidance
        # =========================
        sec_ai = generate(security_prompt(total_risk),temperature=0.1)

        # =========================
        # Migration Plan
        # =========================
        migration_plan = generate(migration_prompt(architecture, dependencies, total_risk, total_debt),temperature=0.1)

        # =========================
        # Predicted Impact
        # =========================
        impact = generate(impact_prompt(total_risk, total_debt, len(dependencies)),temperature=0.1)

        # =========================
        # Update Metrics
        # =========================
        analysis.metrics["ai_architecture"] = arch_ai
        analysis.metrics["ai_risk"] = risk_ai
        analysis.metrics["ai_security"] = sec_ai
        analysis.metrics["migration_plan"] = migration_plan
        analysis.metrics["predicted_impact"] = impact

        analysis.metrics["ai_status"] = {
            "architecture": "ok",
            "risk": "ok",
            "security": "ok",
            "migration_plan": "ok",
            "impact": "ok",
        }

        flag_modified(analysis, "metrics")

        job.status = "completed"
        job.reference_id = analysis_id

        db.commit()

    except Exception:
        job.status = "failed"
        db.commit()

    finally:
        db.close()