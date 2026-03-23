import os
from typing import List


def scan_files(root: str) -> List[str]:
    files = []

    for base, _, filenames in os.walk(root):
        for name in filenames:
            path = os.path.join(base, name)
            files.append(path)

    return files