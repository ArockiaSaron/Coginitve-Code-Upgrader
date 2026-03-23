import json


def parse_package_json(content: str):
    try:
        data = json.loads(content)
        return list((data.get("dependencies") or {}).keys())
    except Exception:
        return []


def parse_requirements(content: str):
    deps = []
    for line in content.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            deps.append(line)
    return deps