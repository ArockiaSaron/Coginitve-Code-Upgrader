from app.models.migration_plan import MigrationPlan


def save_plan(db, project_id: str, content: str):
    p = MigrationPlan(project_id=project_id, content=content)
    db.add(p)
    db.commit()
    return p