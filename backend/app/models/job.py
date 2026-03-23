from sqlalchemy import Column, String, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    type = Column(String)  # analysis | upgrade
    status = Column(String, default="pending")

    project_id = Column(
        String,
        ForeignKey("projects.id", ondelete="CASCADE")
    )

    reference_id = Column(String)

    meta = Column(JSON, default={})

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="jobs")