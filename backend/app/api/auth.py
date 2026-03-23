from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.api.deps import get_current_user
from app.core.security import hash_password, verify_password, create_access_token
from app.schemas.auth import SignupRequest, LoginRequest
import uuid
from datetime import datetime, timedelta 

router = APIRouter()


@router.post("/signup")
def signup(data: SignupRequest, db: Session = Depends(get_db)):

    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(400, "User exists")

    user = User(
        name=data.name,
        email=data.email,
        password_hash=hash_password(data.password),
        role="user",
    )

    db.add(user)
    db.commit()

    return {"created": True}


@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == data.email).first()

    if not user:
        raise HTTPException(401, "Invalid credentials")

    if not verify_password(data.password, user.password_hash):
        raise HTTPException(401, "Invalid credentials")

    # block disabled users
    if user.role == "disabled":
        raise HTTPException(
            status_code=403,
            detail="Account disabled. Contact administrator."
        )

    token = create_access_token({
        "sub": user.id,
        "role": user.role,
    })

    return {
        "access_token": token,
        "role": user.role,
        "name": user.name
    }


@router.post("/forgot-password")
def forgot_password(email: str, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise HTTPException(404, "User not found")

    token = str(uuid.uuid4())

    user.reset_token = token
    user.reset_token_expiry = datetime.utcnow() + timedelta(minutes=30)

    db.commit()

    return {
        "reset_token": token,
        "message": "Use this token to reset password"
    }


@router.post("/reset-password")
def reset_password(
    token: str,
    new_password: str,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(User.reset_token == token).first()

    if not user:
        raise HTTPException(404, "Invalid token")

    if user.reset_token_expiry < datetime.utcnow():
        raise HTTPException(400, "Token expired")

    if not new_password:
        raise HTTPException(400, "Password cannot be empty")
    
    user.password_hash = hash_password(new_password)

    user.reset_token = None
    user.reset_token_expiry = None

    db.commit()

    return {"status": "password_updated"}


@router.delete("/delete-account")
def delete_account(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    account = db.get(User, user.id)

    if account.is_primary_admin:
        raise HTTPException(400, "Primary admin cannot delete account")

    db.delete(account)
    db.commit()

    return {"account_deleted": True}