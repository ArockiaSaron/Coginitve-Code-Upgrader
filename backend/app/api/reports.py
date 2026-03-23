from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user

from app.services.report_service import generate_reports
from app.models.report import Report
from app.services.job_service import create_job
from app.core.ai_client import ai_available

from app.background.report_jobs import background_report_generation

router = APIRouter()


# =========================
# GENERATE REPORTS (ASYNC)
# =========================
@router.post("/generate")
def generate(
    project_id: str,
    analysis_id: str,
    run_id: str,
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

    # create job
    job = create_job(db, "report", project_id)

    background.add_task(
        background_report_generation,
        job.id,
        project_id,
        analysis_id,
        run_id,
    )

    return {
        "job_id": job.id,
        "status": "report_generation_started"
    }


# =========================
# LIST PROJECT REPORTS
# =========================
@router.get("/project/{project_id}")
def project_reports(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return db.query(Report).filter(
        Report.project_id == project_id
    ).all()


# =========================
# GET SINGLE REPORT
# =========================
@router.get("/{report_id}")
def get_report(
    report_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    report = db.get(Report, report_id)

    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    return report


# =========================
# LATEST REPORT
# =========================
@router.get("/project/{project_id}/latest")
def latest_report(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return db.query(Report).filter(
        Report.project_id == project_id
    ).order_by(
        Report.created_at.desc()
    ).first()

# =========================
# DELETE REPORT
# =========================

@router.delete("/{report_id}")
def delete_report(
    report_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    report = db.get(Report, report_id)

    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    db.delete(report)
    db.commit()

    return {"deleted": True}

@router.delete("/project/{project_id}")
def delete_project_reports(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    db.query(Report).filter(
        Report.project_id == project_id
    ).delete()

    db.commit()

    return {"deleted": True}