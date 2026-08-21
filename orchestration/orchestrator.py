ORDER=["candidate_generation","evidence_mapping","assay_quality","validation_planning","reproducibility","human_review"]
def orchestrate(context): return {"workflow":ORDER,"context":context,"status":"review_required"}
