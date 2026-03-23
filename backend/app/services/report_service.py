import json
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.report import Report
from app.models.analysis import Analysis
from app.models.project import Project
from app.models.upgrade import FileUpgrade, UpgradeRun

from app.engines.reporting_engine import (
    build_project_report,
    build_upgrade_report,
    executive_summary,
)


def generate_reports(db: Session, project_id: str, analysis_id: str, run_id: str):

    # =========================
    # VALIDATE INPUTS
    # =========================

    project = db.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    analysis = db.get(Analysis, analysis_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    run = db.get(UpgradeRun, run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Upgrade run not found")

    # =========================
    # FETCH UPGRADE FILE DATA
    # =========================

    file_upgrades = db.query(FileUpgrade).filter(
        FileUpgrade.run_id == run_id
    ).all()

    # =========================
    # CORE REPORTS
    # =========================

    project_report = build_project_report(project, analysis)

    upgrade_report = build_upgrade_report(run, file_upgrades)

    exec_summary = executive_summary(project_report, upgrade_report)

    # =========================
    # MIGRATION PLAN
    # =========================

    migration_plan = None
    impact = None

    if analysis.metrics:
        migration_plan = analysis.metrics.get("migration_plan")
        impact = analysis.metrics.get("predicted_impact")

    try:
        if isinstance(migration_plan, str):
            migration_plan = json.loads(migration_plan)
    except Exception:
        migration_plan = None

    try:
        if isinstance(impact, str):
            impact = json.loads(impact)
    except Exception:
        impact = None

    # =========================
    # MODERNIZATION SCORE
    # =========================

    risk = int(analysis.risk_score or 0)
    debt = int(analysis.tech_debt_score or 0)
    upgraded_files = len(file_upgrades)

    modernization_score = max(
        0,
        100 - (risk * 5) - (debt * 2)
    )

    modernization_summary = {
        "modernization_score": modernization_score,
        "files_upgraded": upgraded_files,
        "risk_score": risk,
        "tech_debt_score": debt,
    }

    # =========================
    # REPORT TYPES
    # =========================

    reports = [
        ("project_report", project_report),
        ("upgrade_report", upgrade_report),
        ("executive_summary", exec_summary),
        ("migration_plan", migration_plan),
        ("modernization_summary", modernization_summary),
    ]

    saved = []

    # =========================
    # REMOVE OLD REPORTS
    # =========================

    db.query(Report).filter(
        Report.project_id == project_id
    ).delete()

    db.commit()

    # =========================
    # SAVE REPORTS
    # =========================

    for rtype, content in reports:

        r = Report(
            project_id=project_id,
            type=rtype,
            content=content,
        )

        db.add(r)
        saved.append(r)

    db.commit()

    return saved