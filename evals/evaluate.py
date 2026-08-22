def evaluate(result):
    governance = result.get("governance", {})
    return {
        "passed": bool(governance.get("allowed", False)),
        "requires_human_review": bool(governance.get("requires_human_review", True)),
        "reasons": governance.get("reasons", []),
    }
