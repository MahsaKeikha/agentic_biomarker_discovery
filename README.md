# Agentic Biomarker Discovery

F70 in the Agentic AI Library.

A standalone multi-agent research workflow for candidate biomarker generation, evidence mapping, assay and data quality review, validation planning, reproducibility assessment, and human scientific review.

This system supports research discovery only. It does not validate biomarkers for clinical use or replace qualified scientific, regulatory, or clinical review.

## Core agents

- [`candidate_generation_agent.py`](AGENTS/candidate_generation_agent.py)
- [`evidence_mapping_agent.py`](AGENTS/evidence_mapping_agent.py)
- [`assay_quality_agent.py`](AGENTS/assay_quality_agent.py)
- [`validation_planning_agent.py`](AGENTS/validation_planning_agent.py)
- [`reproducibility_agent.py`](AGENTS/reproducibility_agent.py)
- [`human_review_agent.py`](AGENTS/human_review_agent.py)

## Architecture

[`TOOLS/`](TOOLS/) | [`SKILLS/`](SKILLS/) | [`orchestration/`](orchestration/) | [`memory/`](memory/) | [`state/`](state/) | [`schemas/`](schemas/) | [`prompts/`](prompts/) | [`config/`](config/) | [`safety/`](safety/) | [`observability/`](observability/) | [`evals/`](evals/) | [`benchmarks/`](benchmarks/) | [`examples/`](examples/) | [`tests/`](tests/) | [`docs/`](docs/)

## Run

```bash
python run.py
```
