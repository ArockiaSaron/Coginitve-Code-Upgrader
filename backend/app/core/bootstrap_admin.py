from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password


DEFAULT_ADMIN_EMAIL = "admin@admin.com"
DEFAULT_ADMIN_PASSWORD = "admin123"
DEFAULT_ADMIN_NAME = "Primary Admin"


def ensure_primary_admin(db: Session):

    existing = db.query(User).filter(User.is_primary_admin == True).first()

    if existing:
        return

    admin = User(
        name=DEFAULT_ADMIN_NAME,
        email=DEFAULT_ADMIN_EMAIL,
        password_hash=hash_password(DEFAULT_ADMIN_PASSWORD),
        role="admin",
        is_primary_admin=True,
    )

    db.add(admin)
    db.commit()