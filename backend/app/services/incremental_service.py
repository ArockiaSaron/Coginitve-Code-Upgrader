from sqlalchemy.orm import Session
from app.models.file import ProjectFile


def find_previous_file(db: Session, project_id: str, path: str, content_hash: str):
    q = (
        db.query(ProjectFile)
        .join(ProjectFile.analysis)
        .filter(ProjectFile.path == path)
        .filter(ProjectFile.content_hash == content_hash)
        .order_by(ProjectFile.analysis_id.desc())
    )

    return q.first()