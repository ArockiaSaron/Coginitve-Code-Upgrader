from fastapi import APIRouter, UploadFile, File, Depends, BackgroundTasks
from sqlalchemy.orm import Session
import uuid

from app.models.job import Job
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.project import Project
from app.services.job_service import create_job
from app.background.analysis_jobs import background_analysis

router = APIRouter()


@router.post("/project/{project_name}")
async def upload_project_zip(
    project_name: str,
    file: UploadFile = File(...),
    background: BackgroundTasks = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    # Check existing project
    project = db.query(Project).filter(
        Project.name == project_name,
        Project.owner_id == user.id
    ).first()

    created = False

    if not project:
        project = Project(
            id=str(uuid.uuid4()),
            name=project_name,
            owner_id=user.id,
        )
        db.add(project)
        db.commit()
        created = True

    content = await file.read()

    # =========================
# PIPELINE LOCK
# =========================

    existing = db.query(Job).filter(
        Job.project_id == project.id,
        Job.status.in_(["pending", "running"])
    ).first()

    if existing:
        progress = 10

        if existing.status == "running":
            progress = 60

        return {
            "project_id": project.id,
            "job_id": existing.id,
            "status": existing.status,
            "progress": progress,
            "created": created
        }

    # Create job entry
    job = create_job(db, "analysis", project.id)

    # Start background analysis with job tracking
    background.add_task(
    background_analysis,
    job.id,
    project.id,
    content,
)

    return {
        "project_id": project.id,
        "job_id": job.id,
        "status": "analysis_started",
        "created": created
    }