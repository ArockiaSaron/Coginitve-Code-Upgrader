from sqlalchemy.orm import Session

from app.services.analysis_service import run_analysis
from app.services.upgrade_service import run_upgrade
from app.services.job_service import start_job, finish_job, fail_job


def background_analysis(db: Session, job_id: str, project_id: str, zip_bytes: bytes):
    try:
        start_job(db, job_id)
        analysis = run_analysis(db, project_id, zip_bytes)
        finish_job(db, job_id, analysis.id)
    except Exception as e:
        fail_job(db, job_id, str(e))


def background_upgrade(db: Session, job_id: str, analysis_id: str, project_id: str):
    try:
        start_job(db, job_id)
        run = run_upgrade(db, analysis_id, project_id)
        finish_job(db, job_id, run.id)
    except Exception as e:
        fail_job(db, job_id, str(e))