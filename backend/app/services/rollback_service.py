from app.core.storage import upgrade_run_path


def restore_upgrade(project_id: str, run_id: str):
    # simple flag approach (v1)
    return {
        "restored_run": run_id,
        "path": upgrade_run_path(project_id, run_id),
    }