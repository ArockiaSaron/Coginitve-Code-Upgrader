def evaluate_risk(metrics, debt_score):
    risk = 0

    if metrics["complexity_score"] > 50:
        risk += 3

    if debt_score >= 5:
        risk += 2

    if metrics["loc"] > 1000:
        risk += 2

    return {
        "risk_score": risk,
        "level": "high" if risk >= 6 else "medium" if risk >= 3 else "low",
    }