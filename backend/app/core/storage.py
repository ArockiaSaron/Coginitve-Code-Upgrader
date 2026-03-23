import os
import zipfile
import uuid

BASE_STORAGE = "storage"


def ensure_storage():
    os.makedirs(BASE_STORAGE, exist_ok=True)


def project_storage_path(project_id: str) -> str:
    path = os.path.join(BASE_STORAGE, project_id)
    os.makedirs(path, exist_ok=True)
    return path


def source_path(project_id: str) -> str:
    path = os.path.join(project_storage_path(project_id), "source")
    os.makedirs(path, exist_ok=True)
    return path


def upgrade_run_path(project_id: str, run_id: str) -> str:
    path = os.path.join(project_storage_path(project_id), "upgrades", run_id)
    os.makedirs(path, exist_ok=True)
    return path


def save_zip(project_id: str, file_bytes: bytes) -> str:
    ensure_storage()
    folder = project_storage_path(project_id)

    zip_path = os.path.join(folder, f"{uuid.uuid4()}.zip")

    with open(zip_path, "wb") as f:
        f.write(file_bytes)

    return zip_path


def extract_zip(zip_path: str, project_id: str) -> str:
    extract_path = source_path(project_id)

    with zipfile.ZipFile(zip_path, "r") as z:
        z.extractall(extract_path)

    return extract_path


def save_upgraded_file(project_id: str, run_id: str, relative_path: str, content: str):
    base = upgrade_run_path(project_id, run_id)
    full = os.path.join(base, relative_path)

    os.makedirs(os.path.dirname(full), exist_ok=True)

    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

    return full