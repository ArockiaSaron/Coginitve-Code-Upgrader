from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.core.database import get_db
from app.models.user import User
from app.models.project import Project
from app.models.analysis import Analysis
from app.models.upgrade import UpgradeRun
from app.models.report import Report
from app.models.job import Job

from app.core.security import hash_password
from app.schemas.auth import CreateAdminRequest

router = APIRouter()


# ========================
# LIST USERS
# ========================
@router.get("/users")
def list_users(
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):
    users = db.query(User).all()

    return [
        {
            "id": u.id,
            "name": u.name,
            "email": u.email,
            "role": u.role,
            "primary_admin": u.is_primary_admin
        }
        for u in users
    ]


# ========================
# CREATE ADMIN
# ========================
@router.post("/create-admin")
def create_admin(
    data: CreateAdminRequest,
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):

    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(400, "User exists")

    u = User(
        name=data.name,
        email=data.email,
        password_hash=hash_password(data.password),
        role="admin",
    )

    db.add(u)
    db.commit()

    return {"created": True}


# ========================
# DELETE ADMIN
# ========================
@router.delete("/delete-admin/{user_id}")
def delete_admin(
    user_id: str,
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):

    u = db.get(User, user_id)

    if not u:
        raise HTTPException(404, "User not found")

    if u.is_primary_admin:
        raise HTTPException(400, "Cannot delete primary admin")

    if u.role != "admin":
        raise HTTPException(400, "Target is not admin")

    db.delete(u)
    db.commit()

    return {"deleted": True}


# ========================
# ALL PROJECTS
# ========================
@router.get("/projects")
def all_projects(
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):

    projects = db.query(Project).all()

    return [
        {
            "id": p.id,
            "name": p.name,
            "owner_id": p.owner_id
        }
        for p in projects
    ]


# ========================
# DELETE ANY PROJECT
# ========================
@router.delete("/project/{project_id}")
def admin_delete_project(
    project_id: str,
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):

    project = db.get(Project, project_id)

    if not project:
        raise HTTPException(404, "Project not found")

    db.delete(project)
    db.commit()

    return {"deleted": True}


# ========================
# SYSTEM DASHBOARD
# ========================
@router.get("/system-dashboard")
def system_dashboard(
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):

    users = db.query(User).count()
    projects = db.query(Project).count()
    analyses = db.query(Analysis).count()
    upgrades = db.query(UpgradeRun).count()
    reports = db.query(Report).count()
    jobs = db.query(Job).count()

    return {
        "users": users,
        "projects": projects,
        "analyses": analyses,
        "upgrades": upgrades,
        "reports": reports,
        "jobs": jobs
    }


# ========================
# LIST ALL JOBS
# ========================
@router.get("/jobs")
def list_jobs(
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):

    jobs = db.query(Job).order_by(Job.created_at.desc()).all()

    return [
        {
            "id": j.id,
            "type": j.type,
            "status": j.status,
            "project_id": j.project_id,
            "created_at": j.created_at
        }
        for j in jobs
    ]


# ========================
# DISABLE USER
# ========================
@router.post("/disable-user/{user_id}")
def disable_user(
    user_id: str,
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):

    user = db.get(User, user_id)

    if not user:
        raise HTTPException(404, "User not found")

    if user.is_primary_admin:
        raise HTTPException(400, "Cannot disable primary admin")

    user.role = "disabled"
    db.commit()

    return {"user_disabled": True}


# ========================
# ENABLE USER
# ========================
@router.post("/enable-user/{user_id}")
def enable_user(
    user_id: str,
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):

    user = db.get(User, user_id)

    if not user:
        raise HTTPException(404, "User not found")

    user.role = "user"
    db.commit()

    return {"user_enabled": True}