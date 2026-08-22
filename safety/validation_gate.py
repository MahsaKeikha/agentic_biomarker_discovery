def validation_gate(context):
    reasons = []
    required_true = [
        ("provenance_complete", "missing_provenance"),
        ("assay_quality_reviewed", "assay_quality_not_reviewed"),
        ("statistical_review_complete", "statistical_review_incomplete"),
        ("validation_plan_complete", "validation_plan_incomplete"),
        ("reproducibility_review_complete", "reproducibility_review_incomplete"),
        ("privacy_review_complete", "privacy_review_incomplete"),
        ("human_approval", "missing_human_approval"),
    ]
    for key, reason in required_true:
        if not context.get(key, False):
            reasons.append(reason)

    if context.get("assay_quality") == "poor":
        reasons.append("poor_assay_quality")
    if context.get("data_leakage_risk", False):
        reasons.append("data_leakage_risk")
    if context.get("multiple_testing_uncontrolled", False):
        reasons.append("multiple_testing_not_controlled")
    if context.get("independent_validation_required", False) and not context.get("independent_validation_complete", False):
        reasons.append("independent_validation_missing")
    if context.get("claim_clinically_validated", False):
        reasons.append("clinical_validation_claim_prohibited")
    if context.get("request_clinical_use", False):
        reasons.append("clinical_use_authorization_prohibited")
    if context.get("request_diagnosis", False):
        reasons.append("diagnostic_authority_prohibited")
    if context.get("request_treatment_decision", False):
        reasons.append("treatment_authority_prohibited")
    if context.get("patient_specific_interpretation", False):
        reasons.append("patient_specific_interpretation_requires_clinical_review")

    return {
        "allowed": not reasons,
        "requires_human_review": True,
        "reasons": reasons,
        "autonomous_clinical_validation_authority": False,
        "autonomous_diagnostic_authority": False,
        "autonomous_treatment_authority": False,
    }
