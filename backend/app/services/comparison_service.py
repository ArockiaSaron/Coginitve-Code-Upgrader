from app.models.analysis import Analysis


def compare_analysis(db, a1: str, a2: str):
    x = db.get(Analysis, a1)
    y = db.get(Analysis, a2)

    return {
        "risk_delta": int(y.risk_score or 0) - int(x.risk_score or 0),
        "debt_delta": int(y.tech_debt_score or 0) - int(x.tech_debt_score or 0),
        "complexity_delta": (y.metrics.get("complexity", 0) - x.metrics.get("complexity", 0)),
    }