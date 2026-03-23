from fastapi import APIRouter, Depends
from app.api.deps import get_current_user
from app.services.rollback_service import restore_upgrade

router = APIRouter()


@router.post("/{project_id}/{run_id}")
def rollback(project_id: str, run_id: str, user=Depends(get_current_user)):
    return restore_upgrade(project_id, run_id)