import os

# ================= EXTENSION MAP =================

EXT_MAP = {
    # ================= BACKEND
    ".py": ("python", "backend"),
    ".java": ("java", "backend"),
    ".go": ("go", "backend"),
    ".c": ("c", "backend"),
    ".cpp": ("cpp", "backend"),
    ".cc": ("cpp", "backend"),
    ".h": ("cpp", "backend"),
    ".hpp": ("cpp", "backend"),
    ".cs": ("csharp", "backend"),
    ".rs": ("rust", "backend"),
    ".php": ("php", "backend"),

    # ================= FRONTEND
    ".js": ("javascript", "frontend"),
    ".ts": ("typescript", "frontend"),
    ".jsx": ("javascript", "frontend"),
    ".tsx": ("typescript", "frontend"),
    ".vue": ("vue", "frontend"),
    ".html": ("html", "frontend"),
    ".css": ("css", "frontend"),

    # ================= CONFIG
    ".json": ("json", "config"),
    ".yaml": ("yaml", "config"),
    ".yml": ("yaml", "config"),
    ".toml": ("toml", "config"),
    ".ini": ("ini", "config"),

    # ================= INFRA
    ".tf": ("terraform", "infra"),

    # ================= SCRIPTS
    ".sh": ("bash", "script"),
    ".ps1": ("powershell", "script"),
}

# ================= SPECIAL FILENAMES =================

SPECIAL_FILES = {
    "dockerfile": ("docker", "infra"),
    "docker-compose.yml": ("docker", "infra"),
    "requirements.txt": ("requirements", "config"),
    "package.json": ("json", "config"),
    "pyproject.toml": ("python", "backend"),
    "pom.xml": ("java", "backend"),
}


def classify(path: str):
    filename = os.path.basename(path).lower()

    # special file match
    if filename in SPECIAL_FILES:
        return SPECIAL_FILES[filename]

    # extension match
    ext = os.path.splitext(filename)[1].lower()

    return EXT_MAP.get(ext, ("unknown", "other"))