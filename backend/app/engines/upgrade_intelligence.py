import re


def summarize_change(original: str, upgraded: str):

    if original == upgraded:
        return "No changes"

    if "python:3.6" in original and "python:3.9" in upgraded:
        return "Upgraded Python runtime version"

    if 'print("' in original and 'print(f"' in upgraded:
        return "Converted string concatenation to f-strings"

    if "<html>" in original and "lang=" in upgraded:
        return "Added HTML language attribute"

    return "Code modernization applied"


def upgrade_reasoning(language: str):

    reasons = {
        "python": "Applied modern Python syntax improvements.",
        "javascript": "Improved JavaScript formatting and syntax consistency.",
        "html": "Improved HTML structure and accessibility.",
        "docker": "Updated container runtime configuration.",
        "bash": "Improved shell scripting safety.",
    }

    return reasons.get(language, "Applied general code modernization.")


def dependency_upgrade_suggestions(dependencies):

    suggestions = []

    for dep in dependencies:

        name = dep.lower()

        if "flask" in name:
            suggestions.append("Upgrade Flask to >=2.x")

        if "django" in name:
            suggestions.append("Upgrade Django to >=4.x")

        if "react" in name:
            suggestions.append("Upgrade React to latest stable version")

        if "requests" in name:
            suggestions.append("Upgrade requests library")

    return suggestions