from sqlalchemy import Column, String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    project_id = Column(
        String,
        ForeignKey("projects.id", ondelete="CASCADE"),
        nullable=False
    )

    status = Column(String, default="pending")

    metrics = Column(JSON, default={})
    risk_score = Column(String)
    tech_debt_score = Column(String)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship(
        "Project",
        back_populates="analyses"
    )

    files = relationship(
        "ProjectFile",
        back_populates="analysis",
        cascade="all, delete-orphan",
        passive_deletes=True
    )