import shutil
import os


def delete_project_files(project_id: str):
    base_path = "storage/projects"

    project_path = os.path.join(base_path, project_id)

    if os.path.exists(project_path):
        shutil.rmtree(project_path)