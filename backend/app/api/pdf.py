from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import os

from app.core.database import get_db
from app.services.pdf_service import export_full_report_pdf

router = APIRouter()


@router.get("/download")
def download_full_pdf(
    project_id: str,
    analysis_id: str,
    run_id: str,
    db: Session = Depends(get_db),
):
    path = export_full_report_pdf(db, project_id, analysis_id, run_id)

    if not path or not os.path.exists(path):
        raise HTTPException(status_code=404, detail="PDF not found")

    return FileResponse(
        path=path,
        filename="full_report.pdf",
        media_type="application/pdf"
    )