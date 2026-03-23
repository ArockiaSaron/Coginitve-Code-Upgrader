from sqlalchemy import Column, String
import uuid
from app.core.database import Base


class MigrationPlan(Base):
    __tablename__ = "migration_plans"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    project_id = Column(String)
    content = Column(String)