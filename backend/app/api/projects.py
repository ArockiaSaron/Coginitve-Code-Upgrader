from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.project import Project
from app.utils.cleanup import delete_project_files

router = APIRouter()


# list projects
@router.get("/")
def list_projects(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Project).filter(Project.owner_id == user.id).all()


# project details
@router.get("/{project_id}")
def project_detail(project_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    p = db.get(Project, project_id)
    if not p:
        raise HTTPException(404)
    return p


# rename project
@router.patch("/{project_id}")
def rename_project(
    project_id: str,
    name: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    project = db.get(Project, project_id)

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if project.owner_id != user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    project.name = name
    db.commit()
    db.refresh(project)

    return {
        "id": project.id,
        "name": project.name,
        "owner_id": project.owner_id,
        "created_at": project.created_at,
    }

# delete project
@router.delete("/{project_id}")
def delete_project(project_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    p = db.get(Project, project_id)
    if not p:
        raise HTTPException(404)

    # delete filesystem data
    delete_project_files(project_id)

    db.delete(p)
    db.commit()

    return {"deleted": True}