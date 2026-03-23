from app.core.database import SessionLocal
from app.services.upgrade_service import run_upgrade
from app.models.job import Job
from app.core.ai_client import ai_available


def background_upgrade(job_id: str, analysis_id: str, project_id: str):
    db = SessionLocal()

    try:
        job = db.get(Job, job_id)

        # =========================
        # CHECK AI AVAILABILITY
        # =========================
        if not ai_available():
            job.status = "failed"
            job.meta = {
                "error": "AI model unavailable. Start AI service and retry upgrade."
            }
            db.commit()
            return

        # =========================
        # MARK JOB RUNNING
        # =========================
        job.status = "running"
        db.commit()

        # =========================
        # EXECUTE UPGRADE
        # =========================
        run = run_upgrade(db, analysis_id, project_id)

        # =========================
        # MARK JOB COMPLETED
        # =========================
        job = db.get(Job, job_id)

        job.status = "completed"
        job.reference_id = run.id

        job.meta = {
            "files_upgraded": run.summary.get("files_upgraded", 0),
            "average_confidence": run.summary.get("average_confidence", 0),
        }

        db.commit()

    except Exception as e:

        job = db.get(Job, job_id)

        job.status = "failed"
        job.meta = {
            "error": str(e)
        }

        db.commit()

    finally:
        db.close()