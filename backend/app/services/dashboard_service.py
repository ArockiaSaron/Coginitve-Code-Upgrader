from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.project import Project
from app.models.analysis import Analysis
from app.models.upgrade import UpgradeRun
from app.models.job import Job


# =====================================================
# GLOBAL DASHBOARD
# =====================================================

def global_dashboard(db: Session, user_id: str):

    project_count = db.query(Project).filter(
        Project.owner_id == user_id
    ).count()

    analysis_count = db.query(Analysis).join(Project).filter(
        Project.owner_id == user_id
    ).count()

    upgrade_count = db.query(UpgradeRun).join(Analysis).join(Project).filter(
        Project.owner_id == user_id
    ).count()

    jobs_completed = db.query(Job).filter(
        Job.status == "completed"
    ).count()

    jobs_failed = db.query(Job).filter(
        Job.status == "failed"
    ).count()

    return {
        "projects": project_count,
        "analyses": analysis_count,
        "upgrades": upgrade_count,
        "jobs_completed": jobs_completed,
        "jobs_failed": jobs_failed,
    }


# =====================================================
# PROJECT DASHBOARD
# =====================================================

def project_dashboard(db: Session, project_id: str):

    analyses = db.query(Analysis).filter(
        Analysis.project_id == project_id
    ).order_by(Analysis.created_at).all()

    risks = []
    debts = []
    timestamps = []

    for a in analyses:
        risks.append(int(a.risk_score or 0))
        debts.append(int(a.tech_debt_score or 0))
        timestamps.append(a.created_at)

    return {
        "analysis_count": len(analyses),
        "risk_series": risks,
        "debt_series": debts,
        "timestamps": timestamps,
    }


# =====================================================
# PROJECT ANALYSIS HISTORY
# =====================================================

def project_history(db: Session, project_id: str):

    analyses = db.query(Analysis).filter(
        Analysis.project_id == project_id
    ).order_by(
        Analysis.created_at.desc()
    ).all()

    return [
        {
            "analysis_id": a.id,
            "status": a.status,
            "risk": int(a.risk_score or 0),
            "debt": int(a.tech_debt_score or 0),
            "created_at": a.created_at,
        }
        for a in analyses
    ]


# =====================================================
# PROJECT UPGRADE HISTORY
# =====================================================

def upgrade_history(db: Session, project_id: str):

    runs = (
        db.query(UpgradeRun)
        .join(Analysis)
        .filter(Analysis.project_id == project_id)
        .order_by(UpgradeRun.created_at.desc())
        .all()
    )

    results = []

    for r in runs:

        summary = r.summary or {}

        results.append({
            "run_id": r.id,
            "status": r.status,
            "files_upgraded": summary.get("files_upgraded", 0),
            "confidence": summary.get("average_confidence", 0),
            "created_at": r.created_at,
        })

    return results