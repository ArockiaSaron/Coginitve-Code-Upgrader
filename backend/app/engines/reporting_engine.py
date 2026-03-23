def build_project_report(project, analysis):

    metrics = analysis.metrics or {}

    metrics = dict(metrics)

    # remove internal AI status field
    metrics.pop("ai_status", None)

    return {
        "project_id": project.id,
        "analysis_id": analysis.id,
        "metrics": metrics,
        "risk": int(analysis.risk_score or 0),
        "tech_debt": int(analysis.tech_debt_score or 0),
    }


def build_upgrade_report(run, file_upgrades):

    return {
        "run_id": run.id,
        "files_upgraded": len(file_upgrades),
        "summary": run.summary,
    }


def executive_summary(project_report, upgrade_report):

    files = upgrade_report.get("files_upgraded", 0)
    risk = project_report.get("risk", 0)
    debt = project_report.get("tech_debt", 0)

    return {
        "text": f"{files} files upgraded. Risk score {risk}. Technical debt score {debt}."
    }