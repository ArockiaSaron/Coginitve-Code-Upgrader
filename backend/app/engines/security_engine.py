import re


SECRET_PATTERNS = [
    r"api_key\s*=",
    r"secret\s*=",
    r"password\s*=",
    r"token\s*=",
]


DANGEROUS = [
    "eval(",
    "exec(",
    "subprocess.Popen",
]


def scan_security(content: str):
    issues = []

    for p in SECRET_PATTERNS:
        if re.search(p, content, re.IGNORECASE):
            issues.append("possible_secret")

    for d in DANGEROUS:
        if d in content:
            issues.append("dangerous_execution")

    return {
        "issues": issues,
        "severity": "high" if issues else "low",
    }