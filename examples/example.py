from orchestration.orchestrator import orchestrate

context = {
    "research_question": "identify candidate research biomarkers",
    "provenance_complete": True,
    "assay_quality_reviewed": True,
    "statistical_review_complete": True,
    "validation_plan_complete": True,
    "reproducibility_review_complete": True,
    "privacy_review_complete": True,
    "human_approval": True,
}

print(orchestrate(context))
