from app.services.analysis_service import run_analysis
from app.core.database import SessionLocal
from app.models.job import Job
from app.services.job_service import log_job


def background_analysis(job_id: str, project_id: str, zip_bytes: bytes):

    db = SessionLocal()

    try:

        job = db.get(Job, job_id)

        if not job:
            return

        log_job(db, job_id, "Job started")

        if job.status == "cancelled":
            log_job(db, job_id, "Job cancelled before start")
            return

        job.status = "running"
        db.commit()

        log_job(db, job_id, "Running project analysis")

        analysis = run_analysis(db, project_id, zip_bytes)

        job = db.get(Job, job_id)

        if job.status == "cancelled":
            log_job(db, job_id, "Job cancelled during execution")
            return

        job.status = "completed"
        job.reference_id = analysis.id

        log_job(db, job_id, "Analysis completed")

        db.commit()

    except Exception as e:

        job = db.get(Job, job_id)

        if job:
            job.status = "failed"
            job.meta = {"error": str(e)}

            log_job(db, job_id, f"Error: {str(e)}")

            db.commit()

    finally:
        db.close()