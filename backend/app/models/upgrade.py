from sqlalchemy import Column, String, ForeignKey, DateTime, JSON, Text
from sqlalchemy.sql import func
import uuid
from app.core.database import Base


class UpgradeRun(Base):
    __tablename__ = "upgrade_runs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_id = Column(String, ForeignKey("analyses.id", ondelete="CASCADE"), nullable=False)

    status = Column(String, default="pending")
    summary = Column(JSON, default={})

    created_at = Column(DateTime(timezone=True), server_default=func.now())


class FileUpgrade(Base):
    __tablename__ = "file_upgrades"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    run_id = Column(String, ForeignKey("upgrade_runs.id", ondelete="CASCADE"), nullable=False)

    file_id = Column(String)

    original_code = Column(Text)
    upgraded_code = Column(Text)
    
    original_path = Column(String)
    upgraded_path = Column(String)

    diff = Column(JSON)
    summary = Column(JSON)