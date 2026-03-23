import difflib


def create_diff(old: str, new: str):
    diff = difflib.unified_diff(
        old.splitlines(),
        new.splitlines(),
        lineterm="",
    )

    return list(diff)