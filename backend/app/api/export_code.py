from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import os
import zipfile
import shutil
import tempfile
import uuid

from app.core.database import get_db
from app.models.upgrade import FileUpgrade, UpgradeRun
from app.models.analysis import Analysis
from app.core.storage import source_path

router = APIRouter()


@router.get("/download-upgraded-code/{run_id}")
def download_upgraded_code(
    run_id: str,
    db: Session = Depends(get_db),
):
    """
    Download FULL project (original + upgraded files)
    """

    # ✅ Get run
    run = db.get(UpgradeRun, run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")

    # ✅ Get analysis → project
    analysis = db.get(Analysis, run.analysis_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    project_id = analysis.project_id

    # ✅ ORIGINAL PROJECT PATH (THIS WAS MISSING BEFORE)
    original_path = source_path(project_id)

    if not os.path.exists(original_path):
        raise HTTPException(status_code=404, detail="Original project files not found")

    # ✅ Get upgraded files
    files = db.query(FileUpgrade).filter(
        FileUpgrade.run_id == run_id
    ).all()

    # ✅ Create temp working directory
    base_path = os.path.join(tempfile.gettempdir(), f"upgrade_{uuid.uuid4()}")

    shutil.copytree(original_path, base_path)

    # ✅ Overwrite upgraded files
    for f in files:
        if not f.upgraded_code or not f.original_path:
            continue

        full_path = os.path.join(base_path, f.original_path)

        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        with open(full_path, "w", encoding="utf-8") as file:
            file.write(f.upgraded_code)

    # ✅ Create ZIP
    zip_path = os.path.join(tempfile.gettempdir(), f"{uuid.uuid4()}.zip")

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, _, filenames in os.walk(base_path):
            for file in filenames:
                full_file_path = os.path.join(root, file)
                arcname = os.path.relpath(full_file_path, base_path)
                zipf.write(full_file_path, arcname)

    return FileResponse(
        path=zip_path,
        filename="upgraded_code.zip",
        media_type="application/zip"
    )