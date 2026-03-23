from app.core.database import SessionLocal
from app.services.report_service import generate_reports
from app.models.job import Job


def background_report_generation(job_id, project_id, analysis_id, run_id):
    db = SessionLocal()

    try:
        reports = generate_reports(db, project_id, analysis_id, run_id)

        job = db.get(Job, job_id)
        job.status = "completed"
        job.reference_id = reports[0].id if reports else None

        db.commit()

    except Exception:
        job = db.get(Job, job_id)
        job.status = "failed"
        db.commit()

    finally:
        db.close()