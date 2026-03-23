from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)

    owner_id = Column(String, ForeignKey("users.id"), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    analyses = relationship("Analysis",
        back_populates="project",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    jobs = relationship("Job",
        cascade="all, delete-orphan",
        passive_deletes=True
    )