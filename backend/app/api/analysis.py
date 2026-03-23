from fastapi import APIRouter, Depends, UploadFile, File, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user

from app.models.analysis import Analysis
from app.models.project import Project
from app.models.job import Job

from app.services.job_service import create_job
from app.background.analysis_jobs import background_analysis

router = APIRouter()


# =========================
# GET SINGLE ANALYSIS
# =========================
@router.get("/{analysis_id}")
def get_analysis(
    analysis_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    analysis = db.get(Analysis, analysis_id)

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    return analysis


# =========================
# RUN ANALYSIS
# =========================
@router.post("/run/{project_id}")
async def execute_analysis(
    project_id: str,
    file: UploadFile = File(...),
    background: BackgroundTasks = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    project = db.get(Project, project_id)

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # =========================
    # PIPELINE LOCK CHECK
    # =========================
    active_job = db.query(Job).filter(
        Job.project_id == project_id,
        Job.status.in_(["pending", "running"])
    ).first()

    if active_job:
        return {
            "job_id": active_job.id,
            "status": "pipeline_locked",
            "message": "Another job is already running for this project"
        }

    # =========================
    # READ ZIP FILE
    # =========================
    zip_bytes = await file.read()

    # =========================
    # CREATE JOB
    # =========================
    job = create_job(db, "analysis", project_id)

    # =========================
    # BACKGROUND TASK
    # =========================
    background.add_task(
        background_analysis,
        job.id,
        project_id,
        zip_bytes,
    )

    return {
        "job_id": job.id,
        "status": "analysis_started",
    }


# =========================
# LIST ANALYSES
# =========================
@router.get("/project/{project_id}")
def analyses_for_project(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    analyses = (
        db.query(Analysis)
        .filter(Analysis.project_id == project_id)
        .order_by(Analysis.created_at.desc())
        .all()
    )

    return [
        {
            "id": a.id,
            "status": a.status,
            "created_at": a.created_at,
            "risk_score": a.risk_score,
            "tech_debt_score": a.tech_debt_score,
        }
        for a in analyses
    ]


# =========================
# DELETE ANALYSIS
# =========================
@router.delete("/{analysis_id}")
def delete_analysis(
    analysis_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    analysis = db.get(Analysis, analysis_id)

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    db.delete(analysis)
    db.commit()

    return {"deleted": True}


# =========================
# COMPARE ANALYSES
# =========================
@router.post("/compare/{analysis_id_1}/{analysis_id_2}")
def compare_analysis(
    analysis_id_1: str,
    analysis_id_2: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    a1 = db.get(Analysis, analysis_id_1)
    a2 = db.get(Analysis, analysis_id_2)

    if not a1 or not a2:
        raise HTTPException(404, "Analysis not found")

    risk_change = int(a1.risk_score or 0) - int(a2.risk_score or 0)

    debt_change = int(a1.tech_debt_score or 0) - int(a2.tech_debt_score or 0)

    complexity_change = (
        a1.metrics.get("complexity", 0) -
        a2.metrics.get("complexity", 0)
    )

    return {
        "analysis_1": a1.id,
        "analysis_2": a2.id,
        "risk_change": risk_change,
        "tech_debt_change": debt_change,
        "complexity_change": complexity_change,
    }