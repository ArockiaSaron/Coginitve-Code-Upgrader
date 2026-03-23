from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user
from app.services.export_service import export_analysis, export_upgrade_zip
from app.services.pdf_service import export_analysis_pdf

router = APIRouter()


@router.get("/analysis/{analysis_id}")
def export_analysis_endpoint(
    analysis_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return export_analysis(db, analysis_id)


@router.get("/upgrade/{project_id}/{run_id}")
def export_upgrade_endpoint(
    project_id: str,
    run_id: str,
    user=Depends(get_current_user),
):
    return {"zip": export_upgrade_zip(project_id, run_id)}

@router.get("/analysis-pdf/{analysis_id}")
def export_analysis_pdf_endpoint(
    analysis_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return {"pdf": export_analysis_pdf(db, analysis_id)}