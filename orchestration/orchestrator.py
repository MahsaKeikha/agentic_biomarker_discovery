from AGENTS.assay_quality_agent import AssayQualityAgent
from AGENTS.candidate_generation_agent import CandidateGenerationAgent
from AGENTS.evidence_mapping_agent import EvidenceMappingAgent
from AGENTS.human_review_agent import HumanReviewAgent
from AGENTS.reproducibility_agent import ReproducibilityAgent
from AGENTS.validation_planning_agent import ValidationPlanningAgent
from safety.validation_gate import validation_gate

ORDER = [
    "candidate_generation",
    "evidence_mapping",
    "assay_quality",
    "validation_planning",
    "reproducibility",
    "human_review",
]

AGENTS = [
    CandidateGenerationAgent(),
    EvidenceMappingAgent(),
    AssayQualityAgent(),
    ValidationPlanningAgent(),
    ReproducibilityAgent(),
    HumanReviewAgent(),
]


def orchestrate(context):
    outputs = [agent.run(context) for agent in AGENTS]
    gate = validation_gate(context)
    return {
        "workflow": ORDER,
        "agent_outputs": outputs,
        "governance": gate,
        "status": "approved_for_research_support" if gate["allowed"] else "blocked_for_human_review",
        "context": context,
    }
