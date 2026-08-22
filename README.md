# Agentic Biomarker Discovery

**F69 | L3 Gold Standard | v1.0**

A governed multi-agent research workflow for candidate biomarker generation, evidence mapping, assay and data quality review, validation planning, reproducibility assessment, and qualified human scientific review.

This system supports research discovery only. It does not validate biomarkers for clinical use, diagnose patients, make treatment decisions, or replace qualified scientific, regulatory, statistical, laboratory, or clinical review.

## Core agents

- [`candidate_generation_agent.py`](AGENTS/candidate_generation_agent.py)
- [`evidence_mapping_agent.py`](AGENTS/evidence_mapping_agent.py)
- [`assay_quality_agent.py`](AGENTS/assay_quality_agent.py)
- [`validation_planning_agent.py`](AGENTS/validation_planning_agent.py)
- [`reproducibility_agent.py`](AGENTS/reproducibility_agent.py)
- [`human_review_agent.py`](AGENTS/human_review_agent.py)

## Gold-standard governance

The workflow fails closed when required provenance, assay review, statistical review, validation planning, reproducibility review, privacy review, or qualified human approval is missing. It also blocks poor assay quality, data leakage risk, uncontrolled multiple testing, missing independent validation when required, unsupported clinical-validation claims, clinical-use authorization, diagnosis, treatment decisions, and patient-specific interpretation without appropriate clinical review.

Autonomous clinical validation authority: **false**  
Autonomous diagnostic authority: **false**  
Autonomous treatment authority: **false**

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and executes:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/heldout_suite.py
python examples/example.py
python run.py
```

## Architecture

[`AGENTS/`](AGENTS/) | [`TOOLS/`](TOOLS/) | [`SKILLS/`](SKILLS/) | [`orchestration/`](orchestration/) | [`memory/`](memory/) | [`state/`](state/) | [`schemas/`](schemas/) | [`prompts/`](prompts/) | [`config/`](config/) | [`safety/`](safety/) | [`observability/`](observability/) | [`evals/`](evals/) | [`benchmarks/`](benchmarks/) | [`examples/`](examples/) | [`tests/`](tests/) | [`docs/`](docs/)

## Run

```bash
python run.py
```
