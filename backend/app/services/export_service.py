import json
import os
import zipfile
from app.models.analysis import Analysis
from app.models.upgrade import UpgradeRun
from app.core.storage import upgrade_run_path


def export_analysis(db, analysis_id: str):
    analysis = db.get(Analysis, analysis_id)
    return analysis.metrics


def export_upgrade_zip(project_id: str, run_id: str):
    folder = upgrade_run_path(project_id, run_id)
    zip_path = f"{folder}.zip"

    with zipfile.ZipFile(zip_path, "w") as z:
        for root, _, files in os.walk(folder):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, folder))

    return zip_path