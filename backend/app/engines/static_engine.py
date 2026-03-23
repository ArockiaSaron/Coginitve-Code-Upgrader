import re


def analyze_code(content: str):
    lines = content.splitlines()

    loc = len(lines)
    blank = sum(1 for l in lines if not l.strip())
    comments = sum(1 for l in lines if l.strip().startswith("#") or l.strip().startswith("//"))

    functions = len(re.findall(r"\bdef\b|\bfunction\b", content))
    classes = len(re.findall(r"\bclass\b", content))
    imports = len(re.findall(r"\bimport\b|\brequire\b|\bfrom\b", content))

    complexity = functions * 2 + classes * 3 + imports

    return {
        "loc": loc,
        "blank_lines": blank,
        "comment_lines": comments,
        "functions": functions,
        "classes": classes,
        "imports": imports,
        "complexity_score": complexity,
    }