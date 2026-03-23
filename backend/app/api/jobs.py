from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.job import Job

router = APIRouter()


# =========================
# GET JOB
# =========================
@router.get("/{job_id}")
def get_job(
    job_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    job = db.get(Job, job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return job


# =========================
# JOBS BY PROJECT
# =========================
@router.get("/project/{project_id}")
def jobs_by_project(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    jobs = (
        db.query(Job)
        .filter(Job.project_id == project_id)
        .order_by(Job.created_at.desc())
        .all()
    )

    return jobs


# =========================
# JOB PROGRESS
# =========================
@router.get("/{job_id}/progress")
def job_progress(
    job_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    job = db.get(Job, job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    progress = 0

    if job.status == "pending":
        progress = 10
    elif job.status == "running":
        progress = 60
    elif job.status == "completed":
        progress = 100
    elif job.status == "failed":
        progress = 0
    elif job.status == "cancelled":
        progress = 0

    return {
        "job_id": job.id,
        "status": job.status,
        "progress": progress,
    }

# Cancel job
@router.post("/{job_id}/cancel")
def cancel_job(
    job_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    job = db.get(Job, job_id)

    if not job:
        raise HTTPException(404, "Job not found")

    if job.status in ["completed", "failed"]:
        return {"status": "job_already_finished"}

    job.status = "cancelled"

    db.commit()

    return {
        "job_id": job.id,
        "status": "cancelled"
    }

# Delete job
@router.delete("/{job_id}")
def delete_job(
    job_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    job = db.get(Job, job_id)

    if not job:
        raise HTTPException(404, "Job not found")

    db.delete(job)

    db.commit()

    return {"deleted": True}

#job logs

@router.get("/{job_id}/logs")
def job_logs(
    job_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    job = db.get(Job, job_id)

    if not job:
        raise HTTPException(404, "Job not found")

    return {
        "job_id": job.id,
        "logs": job.meta.get("logs", [])
    }