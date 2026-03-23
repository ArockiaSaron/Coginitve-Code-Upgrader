from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.file import ProjectFile

router = APIRouter()


@router.get("/{analysis_id}/files")
def list_analysis_files(
    analysis_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    files = db.query(ProjectFile).filter(
        ProjectFile.analysis_id == analysis_id
    ).all()

    if not files:
        raise HTTPException(404, "No files")

    grouped = {}

    for f in files:
        grouped.setdefault(f.category, []).append({
            "path": f.path,
            "language": f.language,
        })

    return grouped