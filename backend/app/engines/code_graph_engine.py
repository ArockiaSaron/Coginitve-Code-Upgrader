def dependency_graph(dependencies: list[str]):
    lines = ["flowchart LR"]

    for i, d in enumerate(dependencies):
        lines.append(f"A --> D{i}[{d}]")

    return "\n".join(lines)