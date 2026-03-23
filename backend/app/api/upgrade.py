from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user

from app.background.upgrade_jobs import background_upgrade

from app.models.upgrade import UpgradeRun, FileUpgrade
from app.models.analysis import Analysis
from app.services.job_service import create_job
from app.core.ai_client import ai_available

router = APIRouter()


# =========================
# EXECUTE UPGRADE (ASYNC)
# =========================
@router.post("/run/{analysis_id}")
def execute_upgrade(
    analysis_id: str,
    background: BackgroundTasks,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    # AI HEALTH CHECK
    if not ai_available():
        raise HTTPException(
            status_code=503,
            detail="AI model is not running"
        )

    analysis = db.get(Analysis, analysis_id)

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    project_id = analysis.project_id

    job = create_job(db, "upgrade", project_id)

    background.add_task(
        background_upgrade,
        job.id,
        analysis_id,
        project_id,
    )

    return {
        "job_id": job.id,
        "status": "upgrade_started",
    }


# =========================
# FETCH RUN
# =========================
@router.get("/runs/{run_id}")
def get_run(
    run_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    run = db.get(UpgradeRun, run_id)

    if not run:
        raise HTTPException(status_code=404, detail="Run not found")

    return run


# =========================
# FETCH FILE UPGRADES
# =========================
@router.get("/runs/{run_id}/files")
def get_run_files(
    run_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return db.query(FileUpgrade).filter(
        FileUpgrade.run_id == run_id
    ).all()


# =========================
# RUNS PER PROJECT
# =========================
@router.get("/project/{project_id}")
def runs_for_project(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    runs = db.query(UpgradeRun).join(
        Analysis,
        UpgradeRun.analysis_id == Analysis.id
    ).filter(
        Analysis.project_id == project_id
    ).order_by(
        UpgradeRun.created_at.desc()
    ).all()

    return runs


# =========================
# DELETE RUN
# =========================
@router.delete("/runs/{run_id}")
def delete_run(
    run_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    r = db.get(UpgradeRun, run_id)

    if not r:
        raise HTTPException(status_code=404, detail="Run not found")

    db.delete(r)
    db.commit()

    return {"deleted": True}


# =========================
# RERUN UPGRADE
# =========================
@router.post("/rerun/{analysis_id}")
def rerun_upgrade(
    analysis_id: str,
    background: BackgroundTasks,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    # AI HEALTH CHECK
    if not ai_available():
        raise HTTPException(
            status_code=503,
            detail="AI model is not running"
        )

    analysis = db.get(Analysis, analysis_id)

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    project_id = analysis.project_id

    job = create_job(db, "upgrade", project_id)

    background.add_task(
        background_upgrade,
        job.id,
        analysis_id,
        project_id,
    )

    return {
        "job_id": job.id,
        "status": "upgrade_started",
    }