def difficulty_score(metrics: dict):
    complexity = metrics.get("complexity", 0)
    deps = len(metrics.get("dependencies", []))

    score = (complexity * 0.6) + (deps * 2)

    if score < 50:
        return "low"
    if score < 150:
        return "medium"
    return "high"