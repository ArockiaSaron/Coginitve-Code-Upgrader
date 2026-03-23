from sqlalchemy import Column, String, ForeignKey, JSON
from sqlalchemy.orm import relationship
import uuid

from app.core.database import Base


class ProjectFile(Base):
    __tablename__ = "files"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_id = Column(
    String,
    ForeignKey("analyses.id", ondelete="CASCADE"),
    nullable=False
)

    path = Column(String)
    language = Column(String)
    category = Column(String)

    content_hash = Column(String)  # incremental key

    metrics = Column(JSON, default={})
    findings = Column(JSON, default={})

    analysis = relationship("Analysis", back_populates="files")