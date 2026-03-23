import fnmatch
import os


def load_ignore(root: str):
    path = os.path.join(root, ".upgradeignore")

    if not os.path.exists(path):
        return []

    with open(path) as f:
        return [l.strip() for l in f if l.strip()]


def should_ignore(path: str, rules: list[str]):
    for r in rules:
        if fnmatch.fnmatch(path, f"*{r}*"):
            return True
    return False