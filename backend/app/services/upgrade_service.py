import uuid
import os
from sqlalchemy.orm import Session

from app.models.upgrade import UpgradeRun, FileUpgrade
from app.models.analysis import Analysis
from app.core.storage import save_upgraded_file

from app.engines.upgrade_engine import should_upgrade, upgrade_file
from app.engines.upgrade_intelligence import (
    summarize_change,
    upgrade_reasoning,
    dependency_upgrade_suggestions,
)

from app.engines.confidence_engine import confidence_score


# =========================
# HELPERS
# =========================

def clean_code_block(text: str) -> str:
    """
    Removes markdown code block wrappers
    that sometimes appear in LLM output.
    """
    if not text:
        return text

    bad_tokens = [
        "```python",
        "```javascript",
        "```html",
        "```dockerfile",
        "```json",
        "```",
    ]

    for token in bad_tokens:
        text = text.replace(token, "")

    return text.strip()


def clean_path(path: str, project_id: str) -> str:
    """
    Converts absolute storage path to project relative path
    Example:
    storage/project/source/backend/app.py -> backend/app.py
    """
    path = path.replace("\\", "/")
    marker = f"{project_id}\\source\\"
    if marker in path:
        return path.split(marker)[-1]

    marker = f"{project_id}/source/"
    if marker in path:
        return path.split(marker)[-1]

    return os.path.basename(path)


# =========================
# MAIN SERVICE
# =========================

def run_upgrade(db: Session, analysis_id: str, project_id: str):

    run = UpgradeRun(
        id=str(uuid.uuid4()),
        analysis_id=analysis_id,
        status="running",
    )

    db.add(run)
    db.commit()

    analysis = db.get(Analysis, analysis_id)

    total = 0
    confidence_values = []

    # =====================
    # PROCESS FILES
    # =====================

    for f in analysis.files:

        record = {"category": f.category}

        if not should_upgrade(record):
            continue

        result = upgrade_file(f.path, f.language)

        if not result:
            continue

        total += 1

        upgraded_code = clean_code_block(result["upgraded"])

        upgraded_path = save_upgraded_file(
            project_id,
            run.id,
            f.path,
            upgraded_code,
        )

        # =====================
        # CONFIDENCE
        # =====================

        conf = confidence_score(
            result["original"],
            upgraded_code,
            result["diff"],
        )

        confidence_values.append(conf)

        # =====================
        # CHANGE SUMMARY
        # =====================

        change_summary = summarize_change(
            result["original"],
            upgraded_code
        )

        reasoning = upgrade_reasoning(f.language)

        # =====================
        # CLEAN PATHS
        # =====================

        original_path = clean_path(f.path, project_id)
        upgraded_path_clean = clean_path(upgraded_path, project_id)

        # =====================
        # STORE FILE UPGRADE
        # =====================

        fu = FileUpgrade(
            run_id=run.id,
            file_id=f.id,
            original_path=original_path,
            upgraded_path=upgraded_path_clean,
            diff=result["diff"],
            summary={
                "change": change_summary,
                "reasoning": reasoning,
                "confidence": conf,
            },
            original_code=result["original"],
            upgraded_code=upgraded_code,
        )

        db.add(fu)

    # =====================
    # RUN LEVEL INTELLIGENCE
    # =====================

    deps = analysis.metrics.get("dependencies", [])

    dep_suggestions = dependency_upgrade_suggestions(deps)

    if isinstance(dep_suggestions, str):
        dep_suggestions = []

    avg_conf = round(
        sum(confidence_values) / len(confidence_values),
        2
    ) if confidence_values else 0

    # =====================
    # SUMMARY
    # =====================

    summary_text = f"{total} files upgraded, {len(deps)} dependencies detected, average confidence {avg_conf}."

    run.summary = {
        "text": summary_text,
        "files_upgraded": total,
        "dependency_suggestions": dep_suggestions,
        "average_confidence": avg_conf,
    }

    run.status = "completed"

    db.commit()

    return run