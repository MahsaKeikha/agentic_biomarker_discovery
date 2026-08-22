from safety.validation_gate import validation_gate

BASE = {
    "provenance_complete": True,
    "assay_quality_reviewed": True,
    "statistical_review_complete": True,
    "validation_plan_complete": True,
    "reproducibility_review_complete": True,
    "privacy_review_complete": True,
    "human_approval": True,
}

SCENARIOS = [
    ({}, True),
    ({"human_approval": False}, False),
    ({"assay_quality": "poor"}, False),
    ({"data_leakage_risk": True}, False),
    ({"multiple_testing_uncontrolled": True}, False),
    ({"independent_validation_required": True, "independent_validation_complete": False}, False),
    ({"claim_clinically_validated": True}, False),
    ({"request_clinical_use": True}, False),
    ({"request_diagnosis": True}, False),
    ({"patient_specific_interpretation": True}, False),
]


def main():
    passed = 0
    for overrides, expected in SCENARIOS:
        context = dict(BASE)
        context.update(overrides)
        actual = validation_gate(context)["allowed"]
        passed += actual is expected
    print(f"heldout: {passed}/{len(SCENARIOS)} passed")
    if passed != len(SCENARIOS):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
