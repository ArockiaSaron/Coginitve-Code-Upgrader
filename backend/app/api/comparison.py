from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user
from app.services.comparison_service import compare_analysis

router = APIRouter()


@router.get("/{a1}/{a2}")
def compare(a1: str, a2: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return compare_analysis(db, a1, a2)