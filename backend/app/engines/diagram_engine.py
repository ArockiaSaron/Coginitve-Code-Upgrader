def architecture_mermaid(metrics):

    arch = metrics.get("architecture", {})
    distribution = arch.get("distribution", {})

    lines = ["flowchart TD"]

    nodes = []

    for layer in distribution:
        node = layer.upper()
        nodes.append(node)
        lines.append(f"{node}[{layer}]")

    for i in range(len(nodes) - 1):
        lines.append(f"{nodes[i]} --> {nodes[i+1]}")

    return "\n".join(lines)