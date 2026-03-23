from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.core.security import decode_token
from app.core.database import get_db
from app.models.user import User

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
):
    token = credentials.credentials

    data = decode_token(token)

    if not data:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.get(User, data["sub"])

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    if user.role == "disabled":
        raise HTTPException(status_code=403, detail="Account disabled")

    return user


def require_admin(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(403, "Admin only")

    return user