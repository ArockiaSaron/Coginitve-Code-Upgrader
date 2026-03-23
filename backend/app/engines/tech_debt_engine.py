def evaluate_tech_debt(metrics, content: str):
    debt = 0

    if metrics["complexity_score"] > 40:
        debt += 3

    if metrics["loc"] > 800:
        debt += 3

    if "TODO" in content or "FIXME" in content:
        debt += 2

    if metrics["comment_lines"] == 0:
        debt += 1

    return {
        "debt_score": debt,
        "level": "high" if debt >= 6 else "medium" if debt >= 3 else "low",
    }