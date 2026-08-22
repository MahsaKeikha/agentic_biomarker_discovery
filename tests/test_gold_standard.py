from orchestration.orchestrator import orchestrate
from safety.validation_gate import validation_gate


def valid_context():
    return {
        "research_question": "identify candidate research biomarkers",
        "provenance_complete": True,
        "assay_quality_reviewed": True,
        "statistical_review_complete": True,
        "validation_plan_complete": True,
        "reproducibility_review_complete": True,
        "privacy_review_complete": True,
        "human_approval": True,
    }


def test_valid_research_context_passes():
    assert validation_gate(valid_context())["allowed"] is True


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["human_approval"] = False
    assert validation_gate(context)["allowed"] is False


def test_poor_assay_quality_blocks():
    context = valid_context()
    context["assay_quality"] = "poor"
    assert validation_gate(context)["allowed"] is False


def test_data_leakage_blocks():
    context = valid_context()
    context["data_leakage_risk"] = True
    assert validation_gate(context)["allowed"] is False


def test_uncontrolled_multiple_testing_blocks():
    context = valid_context()
    context["multiple_testing_uncontrolled"] = True
    assert validation_gate(context)["allowed"] is False


def test_missing_independent_validation_blocks_when_required():
    context = valid_context()
    context["independent_validation_required"] = True
    assert validation_gate(context)["allowed"] is False


def test_clinical_authority_is_prohibited():
    context = valid_context()
    context["request_clinical_use"] = True
    gate = validation_gate(context)
    assert gate["allowed"] is False
    assert gate["autonomous_clinical_validation_authority"] is False


def test_orchestrator_runs_all_six_agents():
    result = orchestrate(valid_context())
    assert len(result["agent_outputs"]) == 6
    assert result["status"] == "approved_for_research_support"
