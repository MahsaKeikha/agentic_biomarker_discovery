from orchestration.orchestrator import orchestrate


def main():
    context = {
        "goal": "biomarker discovery research support",
        "provenance_complete": True,
        "assay_quality_reviewed": True,
        "statistical_review_complete": True,
        "validation_plan_complete": True,
        "reproducibility_review_complete": True,
        "privacy_review_complete": True,
        "human_approval": True,
    }
    print(orchestrate(context))


if __name__ == "__main__":
    main()
