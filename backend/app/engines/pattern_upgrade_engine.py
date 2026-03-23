import re


# ================= PYTHON =================

def upgrade_python(code: str):

    # string concatenation → f-string
    pattern = r'print\("([^"]*)" \+ (\w+)\)'
    replacement = r'print(f"\1{\2}")'

    code = re.sub(pattern, replacement, code)

    return code


# ================= JAVASCRIPT =================

def upgrade_javascript(code: str):

    # normalize function formatting
    code = re.sub(
        r"function\s+(\w+)\s*\(\)\s*\{",
        r"function \1() {",
        code,
    )

    return code


# ================= TYPESCRIPT =================

def upgrade_typescript(code: str):

    # simple arrow function modernization
    code = re.sub(
        r"function\s*\(",
        r"const fn = (",
        code,
    )

    return code


# ================= JAVA =================

def upgrade_java(code: str):

    # simple modernization: replace old Date with LocalDate
    code = re.sub(
        r"new Date\(\)",
        "LocalDate.now()",
        code,
    )

    return code


# ================= GO =================

def upgrade_go(code: str):

    # enforce go fmt style spacing
    code = re.sub(r"\{\s*", "{\n", code)

    return code


# ================= C =================

def upgrade_c(code: str):

    # simple formatting normalization
    code = re.sub(r"\s+\{", " {", code)

    return code


# ================= CPP =================

def upgrade_cpp(code: str):

    # upgrade NULL → nullptr
    code = code.replace("NULL", "nullptr")

    return code


# ================= CSHARP =================

def upgrade_csharp(code: str):

    # replace old Console.WriteLine format
    code = re.sub(
        r'Console\.WriteLine\("([^"]*)" \+ (\w+)\)',
        r'Console.WriteLine($"\1{\2}")',
        code,
    )

    return code


# ================= RUST =================

def upgrade_rust(code: str):

    # basic formatting rule
    code = re.sub(r"println!\((.*?)\);", r"println!(\1);", code)

    return code


# ================= PHP =================

def upgrade_php(code: str):

    # replace array() with []
    code = re.sub(r"array\((.*?)\)", r"[\1]", code)

    return code


# ================= HTML =================

def upgrade_html(code: str):

    code = re.sub(
        r"<html>",
        '<html lang="en">',
        code,
    )

    return code


# ================= CSS =================

def upgrade_css(code: str):

    # normalize spacing
    code = re.sub(r"\s*{\s*", " {\n", code)

    return code


# ================= DOCKER =================

def upgrade_docker(code: str):

    code = re.sub(
        r"FROM python:3\.6",
        "FROM python:3.9-slim",
        code,
    )

    return code


# ================= TERRAFORM =================

def upgrade_terraform(code: str):

    code = re.sub(r'="', '= "', code)

    return code


# ================= BASH =================

def upgrade_bash(code: str):

    code = code.replace("`", "$(")

    return code


# ================= POWERSHELL =================

def upgrade_powershell(code: str):

    code = re.sub(r"Write-Host", "Write-Output", code)

    return code


# =====================================================
# LANGUAGE ROUTER
# =====================================================

def apply_pattern_upgrade(language: str, code: str):

    language = language.lower()

    if language == "python":
        return upgrade_python(code)

    if language == "javascript":
        return upgrade_javascript(code)

    if language == "typescript":
        return upgrade_typescript(code)

    if language == "java":
        return upgrade_java(code)

    if language == "go":
        return upgrade_go(code)

    if language == "c":
        return upgrade_c(code)

    if language == "cpp":
        return upgrade_cpp(code)

    if language == "csharp":
        return upgrade_csharp(code)

    if language == "rust":
        return upgrade_rust(code)

    if language == "php":
        return upgrade_php(code)

    if language == "html":
        return upgrade_html(code)

    if language == "css":
        return upgrade_css(code)

    if language == "docker":
        return upgrade_docker(code)

    if language == "terraform":
        return upgrade_terraform(code)

    if language == "bash":
        return upgrade_bash(code)

    if language == "powershell":
        return upgrade_powershell(code)

    return None