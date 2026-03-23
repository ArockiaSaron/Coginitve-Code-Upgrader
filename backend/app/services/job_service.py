import uuid
from sqlalchemy.orm import Session
from app.models.job import Job


def create_job(db: Session, type: str, project_id: str):
    job = Job(
        id=str(uuid.uuid4()),
        type=type,
        status="pending",
        project_id=project_id,
    )
    db.add(job)
    db.commit()
    return job


def start_job(db: Session, job_id: str):
    job = db.get(Job, job_id)
    job.status = "running"
    db.commit()


def finish_job(db: Session, job_id: str, reference_id: str):
    job = db.get(Job, job_id)
    job.status = "completed"
    job.reference_id = reference_id
    db.commit()


def fail_job(db: Session, job_id: str, error: str):
    job = db.get(Job, job_id)
    job.status = "failed"
    job.meta = {"error": error}
    db.commit()

def log_job(db: Session, job_id: str, message: str):

    job = db.get(Job, job_id)

    if not job:
        return

    if not job.meta:
        job.meta = {}

    logs = job.meta.get("logs", [])

    logs.append(message)

    job.meta["logs"] = logs

    db.commit()