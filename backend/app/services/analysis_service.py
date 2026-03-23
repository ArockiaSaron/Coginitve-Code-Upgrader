import uuid
from sqlalchemy.orm import Session

from app.models.analysis import Analysis
from app.models.file import ProjectFile

from app.core.storage import save_zip, extract_zip
from app.engines.ingestion_engine import scan_files
from app.engines.file_classifier import classify
from app.engines.static_engine import analyze_code
from app.engines.tech_debt_engine import evaluate_tech_debt
from app.engines.risk_engine import evaluate_risk
from app.engines.security_engine import scan_security
from app.engines.architecture_engine import detect_architecture
from app.engines.diagram_engine import architecture_mermaid
from app.engines.code_graph_engine import dependency_graph
from app.engines.dependency_engine import parse_package_json, parse_requirements
from app.engines.difficulty_engine import difficulty_score

from app.utils.hashing import hash_content
from app.utils.ignore import load_ignore, should_ignore
from app.services.incremental_service import find_previous_file

from app.core.ai_client import generate
from app.core.prompt_policy import (
    architecture_prompt,
    risk_prompt,
    security_prompt,
    migration_prompt,
    impact_prompt,
)


def run_analysis(db: Session, project_id: str, zip_bytes: bytes):

    analysis = Analysis(
        id=str(uuid.uuid4()),
        project_id=project_id,
        status="running",
    )
    db.add(analysis)
    db.commit()

    zip_path = save_zip(project_id, zip_bytes)
    root = extract_zip(zip_path, project_id)

    paths = scan_files(root)
    ignore_rules = load_ignore(root)

    total_complexity = 0
    total_debt = 0
    total_risk = 0

    file_summaries = []
    dependencies = []

    for path in paths:
        if should_ignore(path, ignore_rules):
            continue

        try:
            with open(path, "r", errors="ignore") as f:
                content = f.read()
        except Exception:
            continue

        content_hash = hash_content(content)

        prev = find_previous_file(db, project_id, path, content_hash)

        if prev:
            pf = ProjectFile(
                analysis_id=analysis.id,
                path=path,
                language=prev.language,
                category=prev.category,
                content_hash=content_hash,
                metrics=prev.metrics,
                findings=prev.findings,
            )
            db.add(pf)

            file_summaries.append({"category": prev.category})

            total_complexity += prev.metrics.get("complexity_score", 0)
            total_debt += prev.findings["debt"]["debt_score"]
            total_risk += prev.findings["risk"]["risk_score"]
            continue

        language, category = classify(path)

        metrics = analyze_code(content)
        debt = evaluate_tech_debt(metrics, content)
        risk = evaluate_risk(metrics, debt["debt_score"])
        security = scan_security(content)

        if path.endswith("package.json"):
            dependencies.extend(parse_package_json(content))

        if path.endswith("requirements.txt"):
            dependencies.extend(parse_requirements(content))

        pf = ProjectFile(
            analysis_id=analysis.id,
            path=path,
            language=language,
            category=category,
            content_hash=content_hash,
            metrics=metrics,
            findings={
                "debt": debt,
                "risk": risk,
                "security": security,
            },
        )

        db.add(pf)
        file_summaries.append({"category": category})

        total_complexity += metrics["complexity_score"]
        total_debt += debt["debt_score"]
        total_risk += risk["risk_score"]

    # ===== Architecture =====
    architecture = detect_architecture(file_summaries)

    # ===== Diagrams =====
    diagram = architecture_mermaid({"architecture": architecture})
    graph = dependency_graph(dependencies)

    # ===== Difficulty =====
    difficulty = difficulty_score({
        "complexity": total_complexity,
        "dependencies": dependencies,
    })

    # ===== AI Calls (Resilient) =====

    arch_raw = generate(architecture_prompt(architecture))
    risk_raw = generate(risk_prompt(total_risk))
    sec_raw = generate(security_prompt(total_risk))
    migration_raw = generate(
        migration_prompt(architecture, dependencies, total_risk, total_debt)
    )
    impact_raw = generate(
        impact_prompt(total_risk, total_debt, len(dependencies))
    )

    ai_architecture = None if arch_raw == "AI_UNAVAILABLE" else arch_raw
    ai_risk = None if risk_raw == "AI_UNAVAILABLE" else risk_raw
    ai_security = None if sec_raw == "AI_UNAVAILABLE" else sec_raw
    migration_plan = None if migration_raw == "AI_UNAVAILABLE" else migration_raw
    impact = None if impact_raw == "AI_UNAVAILABLE" else impact_raw

    analysis.metrics = {
        "files": len(paths),
        "complexity": total_complexity,
        "architecture": architecture,
        "dependencies": dependencies,
        "ai_architecture": ai_architecture,
        "ai_risk": ai_risk,
        "ai_security": ai_security,
        "ai_status": {
            "architecture": "ok" if ai_architecture else "unavailable",
            "risk": "ok" if ai_risk else "unavailable",
            "security": "ok" if ai_security else "unavailable",
            "migration_plan": "ok" if migration_plan else "unavailable",
            "impact": "ok" if impact else "unavailable",
        },
        "architecture_diagram": diagram,
        "dependency_graph": graph,
        "migration_plan": migration_plan,
        "difficulty": difficulty,
        "predicted_impact": impact,
    }

    analysis.tech_debt_score = str(total_debt)
    analysis.risk_score = str(total_risk)
    analysis.status = "completed"

    db.commit()
    return analysis