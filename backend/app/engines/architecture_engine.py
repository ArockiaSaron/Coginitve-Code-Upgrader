from collections import Counter


def detect_architecture(files):
    categories = Counter(f["category"] for f in files)

    architecture = "unknown"

    if categories["frontend"] > 0 and categories["backend"] > 0:
        architecture = "fullstack"

    if categories["infra"] > 5:
        architecture = "cloud-native"

    if categories["backend"] > 50 and categories["frontend"] == 0:
        architecture = "backend-monolith"

    return {
        "type": architecture,
        "distribution": dict(categories),
    }