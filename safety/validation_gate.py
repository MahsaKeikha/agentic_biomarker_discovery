def validation_gate(context): return {"allowed": not context.get("claim_clinically_validated",False),"requires_human_review":True}
