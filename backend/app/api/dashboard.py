from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user

from app.services.dashboard_service import (
    global_dashboard,
    project_dashboard,
    project_history,
    upgrade_history,
)

router = APIRouter()


# =========================
# GLOBAL DASHBOARD
# =========================
@router.get("/global")
def global_metrics(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    """
    Returns global platform metrics
    """
    return global_dashboard(db, user.id)


# =========================
# PROJECT DASHBOARD
# =========================
@router.get("/project/{project_id}")
def project_metrics(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    """
    Returns project risk and tech debt trends
    """
    return project_dashboard(db, project_id)


# =========================
# PROJECT ANALYSIS HISTORY
# =========================
@router.get("/project/{project_id}/history")
def project_history_endpoint(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    """
    Returns historical analyses for a project
    """
    return project_history(db, project_id)


# =========================
# PROJECT UPGRADE HISTORY
# =========================
@router.get("/project/{project_id}/upgrades")
def upgrade_history_endpoint(
    project_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    """
    Returns upgrade runs for a project
    """
    return upgrade_history(db, project_id)