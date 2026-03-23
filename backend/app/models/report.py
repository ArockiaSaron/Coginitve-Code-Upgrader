from sqlalchemy import Column, String, JSON, ForeignKey, DateTime
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class Report(Base):
    __tablename__ = "reports"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    project_id = Column(String, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)

    type = Column(String)
    content = Column(JSON)

    created_at = Column(DateTime(timezone=True), server_default=func.now())