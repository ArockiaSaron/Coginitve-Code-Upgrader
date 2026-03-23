from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db

router = APIRouter()


@router.delete("/me")
def delete_account(db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.is_primary_admin:
        return {"error": "Primary admin cannot be deleted"}

    db.delete(user)
    db.commit()
    return {"account_deleted": True}