from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.analysis import Analysis
from app.services.job_service import create_job
from app.background.ai_jobs import background_ai_retry
from app.core.ai_client import ai_available

router = APIRouter()


@router.post("/retry/{analysis_id}")
def retry_ai(
    analysis_id: str,
    background: BackgroundTasks,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    # Check AI availability FIRST
    if not ai_available():
        return {
            "error": "AI_UNAVAILABLE",
            "message": "AI model is not running. Start model and retry."
        }

    analysis = db.get(Analysis, analysis_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    # Create job only if AI is available
    job = create_job(db, "ai_retry", analysis.project_id)

    background.add_task(
        background_ai_retry,
        job.id,
        analysis_id
    )

    return {
        "job_id": job.id,
        "status": "started"
    }