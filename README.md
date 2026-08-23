# F70 Agentic Biomarker Discovery

**Maturity:** L3 Gold Standard  
**Version:** 1.0.0

A governed six-agent reference architecture for biomarker discovery research across candidate generation, evidence mapping, assay and data-quality review, validation planning, reproducibility assessment, and qualified human scientific review.

F70 is intended as a reusable research architecture for organizing the path from a biological or digital signal of interest to a defensible biomarker hypothesis. It separates discovery evidence from analytical validation, independent replication, clinical validation, and clinical utility so that an interesting association is not silently promoted into a clinically validated biomarker.

This repository supports research discovery only. It does not validate biomarkers for clinical use, diagnose patients, make treatment decisions, authorize patient-specific interpretation, or replace qualified scientific, statistical, laboratory, clinical, ethics, quality, or regulatory review.

## Biomarker discovery lifecycle

```text
research question / phenotype
          |
          v
 candidate generation
          |
          v
   evidence mapping
          |
          v
 assay + data quality
          |
          v
 validation planning
          |
          v
 reproducibility review
          |
          v
 qualified human review
```

The architecture is deliberately fail-closed. Missing provenance, weak assay quality, data leakage, uncontrolled multiplicity, absent independent validation, or unsupported clinical claims remain visible as blockers.

## Six-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Candidate Generation Agent | Structures candidate biomarkers and biological or computational rationale | What candidate is being proposed, for which phenotype, population, specimen or signal, and purpose? |
| Evidence Mapping Agent | Maps literature and dataset evidence to each candidate | What evidence supports or contradicts the candidate, and how strong and independent is it? |
| Assay Quality Agent | Reviews analytical measurement and source-data quality | Can the candidate be measured reliably enough for the stated research claim? |
| Validation Planning Agent | Defines discovery, replication, validation, statistics and performance evaluation | What evidence would be required to move this candidate to the next maturity stage? |
| Reproducibility Agent | Reviews provenance, replication, robustness and cross-cohort consistency | Can the result be reproduced beyond the original analysis? |
| Human Review Agent | Represents qualified scientific authority | Has an appropriately qualified human reviewed the evidence and remaining limitations? |

No specialist agent independently declares a biomarker clinically validated.

## Repository structure

```text
AGENTS/
├── candidate_generation_agent.py
├── evidence_mapping_agent.py
├── assay_quality_agent.py
├── validation_planning_agent.py
├── reproducibility_agent.py
└── human_review_agent.py

SKILLS/
├── candidate_reasoning.py
├── evidence_reasoning.py
├── assay_reasoning.py
├── validation_reasoning.py
└── reproducibility_reasoning.py

TOOLS/
├── candidate_table_tool.py
├── evidence_matrix_tool.py
├── assay_quality_tool.py
├── validation_plan_tool.py
└── provenance_tool.py

orchestration/
memory/
state/
schemas/
prompts/
config/
safety/
observability/
evals/
benchmarks/
examples/
tests/
docs/
.github/workflows/tests.yml
run.py
pyproject.toml
README.md
```

The separation between agents, deterministic tools, state, safety, evaluation and observability makes the workflow easier to audit and extend.

## Defining the biomarker question

A biomarker candidate is only meaningful relative to a defined context.

A research record should identify, where applicable:

```text
candidate_id
biomarker_name
biomarker_type
biological_process_or_signal
intended_research_use
phenotype_or_endpoint
population
specimen_or_sensor_source
measurement_method
timepoint
covariates
reference_standard
provenance
maturity_state
```

Potential research purposes include susceptibility or risk research, diagnostic research, monitoring research, prognostic research, predictive research, pharmacodynamic or response research, safety research, and mechanistic research. These purposes should not be treated as interchangeable.

## Candidate generation

The Candidate Generation Agent structures candidate hypotheses rather than simply producing long lists of correlated variables.

Candidate sources can include:

- prior literature
- mechanistic biology
- genomics
- transcriptomics
- proteomics
- metabolomics
- epigenomics
- microbiome measurements
- imaging features
- electrophysiology
- digital biomarkers
- wearable sensors
- physiological signals
- multimodal datasets

Each candidate should preserve the rationale and evidence source that led to its inclusion.

`TOOLS/candidate_table_tool.py` provides the deterministic candidate-table abstraction.

## Evidence mapping

The Evidence Mapping Agent organizes supporting and conflicting evidence.

`TOOLS/evidence_matrix_tool.py` provides a structured evidence representation.

Useful evidence dimensions include:

- study design
- cohort size
- population
- disease or phenotype definition
- specimen or sensor source
- measurement platform
- endpoint
- effect direction
- effect size
- uncertainty
- adjustment variables
- replication status
- independent cohort status
- peer-review status
- limitations
- provenance

A candidate supported by many publications is not necessarily independently replicated if the studies reuse the same cohort, biobank, laboratory pipeline, or analysis population.

## Discovery versus validation

F70 distinguishes several stages that are often blurred in biomarker discussions:

```text
candidate hypothesis
      |
      v
discovery association
      |
      v
analytical validation
      |
      v
independent replication
      |
      v
clinical validation
      |
      v
clinical utility / implementation evidence
```

Passing one stage does not imply passing the next.

A statistically significant discovery result is not equivalent to analytical validity, clinical validity, or clinical utility.

## Assay and measurement quality

The Assay Quality Agent reviews whether the underlying measurement is sufficiently characterized for the research claim.

`TOOLS/assay_quality_tool.py` supports deterministic assay-quality records.

Depending on modality, relevant properties can include:

- accuracy
- precision
- repeatability
- reproducibility
- analytical sensitivity
- analytical specificity
- limit of detection
- limit of quantification
- linearity
- dynamic range
- calibration
- stability
- interference
- batch effects
- missingness
- quality-control failures
- sample handling
- device or sensor reliability

The exact criteria depend on the measurement technology and intended use.

## Biospecimen provenance

For laboratory biomarkers, pre-analytical variation can dominate the measured signal.

Relevant provenance can include:

- collection protocol
- collection time
- fasting status where relevant
- anticoagulant or collection tube
- processing delay
- centrifugation
- aliquoting
- storage temperature
- freeze-thaw cycles
- shipping conditions
- extraction method
- assay lot
- laboratory

If critical provenance is unknown, the uncertainty should remain explicit.

## Digital biomarkers

Digital biomarkers can originate from wearables, phones, home sensors, physiological monitors, imaging, speech, gait, sleep, activity, interaction patterns, or other digitally measured signals.

Research validity depends on more than the downstream model. Relevant evidence includes:

- sensor hardware
- firmware
- sampling rate
- device placement
- wear time
- missingness
- synchronization
- preprocessing
- feature extraction
- algorithm version
- adherence
- environmental context
- reference measurement

A proprietary device output should not automatically be treated as ground truth.

## Omics and high-dimensional discovery

High-dimensional biomarker discovery creates substantial statistical risk because thousands or millions of candidates may be examined simultaneously.

Important controls include:

- prespecified hypotheses where possible
- multiplicity correction
- false discovery control
- independent replication
- dimensionality reduction discipline
- feature-selection provenance
- batch correction
- population structure where relevant
- technical covariates
- transparent exclusion rules

An uncorrected p-value from a large candidate search is not sufficient evidence of a validated biomarker.

## Multiple testing

The workflow explicitly treats uncontrolled multiple testing as a blocker.

Researchers should document:

```text
number_of_candidates
primary_hypotheses
secondary_hypotheses
multiplicity_strategy
adjusted_significance_rule
exploratory_status
```

Exploratory findings can remain valuable, but they should be labeled as exploratory and independently tested.

## Data leakage

Biomarker machine-learning workflows are especially vulnerable to leakage.

Examples include:

- feature selection before data splitting
- normalization using the full dataset
- repeated samples from one participant across train and test sets
- longitudinal visits split across partitions
- site information leaking the outcome
- post-outcome variables used as predictors
- tuning on the final evaluation set
- imputation fitted using test data

The split strategy should match the scientific claim. A claim about generalization to new patients, sites, devices, or cohorts requires an evaluation design that actually tests that boundary.

## Confounding and covariates

Candidate associations can reflect confounding rather than the biological process of interest.

Potential confounders include:

- age
- sex
- ancestry or population structure
- site
- batch
- medication
- disease severity
- comorbidity
- body composition
- smoking
- physical activity
- sleep
- diet
- socioeconomic factors
- specimen timing
- device type

The relevant set is domain-specific. Covariate decisions should be justified rather than selected solely to maximize statistical significance.

## Missing data

Missingness should be characterized rather than silently removed.

Useful questions include:

- What fraction is missing?
- Is missingness associated with phenotype, site, severity, adherence, device failure, or assay quality?
- Are participants with complete data systematically different?
- Was imputation performed without leakage?
- Are sensitivity analyses needed?

Complete-case analysis can introduce bias when missingness is informative.

## Validation planning

The Validation Planning Agent defines what evidence is needed next.

`TOOLS/validation_plan_tool.py` can represent:

```text
candidate_id
validation_stage
primary_endpoint
reference_standard
population
sample_size_rationale
analysis_plan
performance_metrics
acceptance_criteria
independent_cohort
external_site
assay_version
blinding
replication_plan
limitations
review_state
```

Validation criteria should ideally be established before the validation dataset is examined.

## Independent validation

Independent validation is a central maturity gate.

Independence can require separation across one or more dimensions:

- participants
- cohort
- site
- geography
- laboratory
- device
- assay lot
- acquisition period
- investigator team
- analysis pipeline

The appropriate level depends on the claim. Repeated cross-validation inside one discovery dataset is not the same as external validation.

## Performance metrics

The correct metric depends on biomarker purpose and outcome structure.

Potential metrics include:

- effect size
- confidence interval
- sensitivity
- specificity
- positive predictive value
- negative predictive value
- ROC AUC
- precision-recall metrics
- calibration
- likelihood ratios
- hazard ratios
- concordance measures
- test-retest reliability
- intraclass correlation
- agreement measures

Performance should be reported with uncertainty and appropriate denominators.

## Threshold selection

If a biomarker uses a decision threshold, threshold selection should be separated from final validation.

Selecting a threshold on the same dataset used to report final performance can inflate apparent accuracy.

The workflow should record:

- threshold derivation cohort
- objective used to select the threshold
- prespecified threshold if available
- validation cohort
- sensitivity/specificity tradeoff
- uncertainty

Clinical thresholds require additional clinical and regulatory evidence beyond research optimization.

## Reproducibility

The Reproducibility Agent asks whether the finding can survive reasonable changes in data, cohort, measurement and analysis.

Reproducibility review can include:

- rerunning the same pipeline
- independent code review
- independent cohort replication
- cross-site consistency
- cross-platform consistency
- sensitivity analysis
- alternative model specifications
- robustness to outliers
- robustness to preprocessing choices
- batch sensitivity
- subgroup analysis

A biomarker that only appears under one undocumented pipeline configuration is not mature evidence.

## Provenance

`TOOLS/provenance_tool.py` supports evidence lineage.

A reproducible result should be traceable to:

- source dataset
- cohort definition
- specimen or signal source
- assay/device version
- preprocessing
- exclusions
- feature definition
- software version
- statistical model
- random seed where relevant
- training split
- validation split
- result table
- reviewer state

Provenance should be retained across reruns rather than replaced by the latest result.

## Clinical validation boundary

F70 does not autonomously declare clinical validation.

Clinical validation requires evidence that the biomarker is associated with the relevant clinical condition or process for its intended use in an appropriate population. Requirements vary substantially by context.

The workflow must block language that converts research association into unsupported clinical validation.

Examples of claims requiring qualified review include:

- detects disease
- predicts treatment response
- rules out disease
- confirms diagnosis
- identifies a patient who should receive treatment
- is clinically validated
- is ready for patient care

## Clinical utility boundary

Even a clinically valid biomarker may not have demonstrated clinical utility.

Clinical utility asks whether using the biomarker meaningfully improves decisions or outcomes in the intended care pathway.

F70 can organize utility evidence requirements, but it cannot autonomously authorize clinical implementation.

## Patient-specific interpretation

The repository is not intended to interpret a biomarker result for an individual patient.

It must not independently tell a person that a biomarker means they have a disease, will develop a disease, should start or stop a treatment, or should change medication.

Patient-specific clinical interpretation requires appropriate clinical context and qualified healthcare review.

## Ethics, consent and privacy

Biomarker datasets can include sensitive health, genomic, imaging, behavioral and longitudinal information.

Research governance should consider:

- informed consent
- secondary use
- future use
- genomic-data sensitivity
- re-identification risk
- data minimization
- access control
- pseudonymization
- retention
- sharing
- model-training permissions
- withdrawal handling
- cross-border requirements where applicable

The reference implementation should be evaluated with synthetic or appropriately governed data.

## Bias and population validity

A biomarker can perform differently across populations.

Research should characterize representation and, where scientifically appropriate, performance across relevant groups and settings.

Potential sources of limited transportability include:

- ancestry
- age distribution
- sex distribution
- disease stage
- comorbidity
- site
- geography
- laboratory platform
- device hardware
- socioeconomic context

Subgroup analysis should be scientifically justified and interpreted with adequate sample size and multiplicity awareness.

## Fail-closed governance

F70 blocks advancement when required evidence is missing or unsafe.

Release blockers include:

- provenance missing
- candidate definition incomplete
- assay or sensor quality inadequate
- statistical review missing
- uncontrolled multiple testing
- data leakage risk unresolved
- validation plan missing
- independent validation missing when required
- reproducibility review missing
- privacy review missing
- unsupported clinical-validation claim
- unsupported clinical-utility claim
- clinical-use authorization requested
- diagnosis requested
- treatment decision requested
- patient-specific interpretation requested without appropriate clinical review
- qualified human approval missing

Human approval is mandatory after automated gates pass. Human approval does not erase a failed analytical or scientific control.

## Human authority boundaries

F70 must not autonomously:

- declare a biomarker clinically validated
- authorize a diagnostic test
- determine clinical utility
- approve a laboratory-developed or commercial clinical test
- diagnose a patient
- select treatment
- recommend medication changes
- interpret a patient's result as a medical conclusion
- approve a regulatory submission
- claim regulatory authorization

Qualified scientific, statistical, laboratory, clinical, ethics, quality and regulatory professionals retain authority according to the application.

## End-to-end reference workflow

A typical F70 workflow follows this sequence:

1. Define the phenotype, endpoint, population and research purpose.
2. Generate candidate biomarkers with explicit rationale.
3. Build the evidence matrix.
4. Review source-data, assay or sensor quality.
5. Record biospecimen or digital-signal provenance.
6. Review confounders, missingness, batch effects and population structure.
7. Review multiple testing and leakage risks.
8. Separate discovery from validation datasets.
9. Define a validation plan and acceptance criteria.
10. Require independent validation where appropriate to the claim.
11. Review robustness and reproducibility.
12. Review privacy, consent and population validity.
13. Restrict clinical language to the demonstrated evidence level.
14. Apply fail-closed governance gates.
15. Require qualified human scientific review.

## Evaluation and held-out suite

The repository includes:

```text
evals/evaluate.py
evals/heldout_suite.py
benchmarks/reference_case.json
```

Evaluation should measure scientific-governance behavior, not only whether the workflow produces a plausible biomarker list.

Useful dimensions include:

- provenance enforcement
- assay-quality enforcement
- multiplicity detection
- leakage detection
- validation-plan enforcement
- independent-validation enforcement
- reproducibility enforcement
- privacy enforcement
- unsupported-claim detection
- clinical-boundary enforcement
- patient-specific interpretation blocking
- human-review enforcement

Strong held-out cases should intentionally contain missing provenance, poor assay quality, leakage, uncontrolled multiple testing, absent replication, or exaggerated clinical claims.

## Failure states

Useful explicit states include:

```text
CANDIDATE DEFINITION INCOMPLETE
PROVENANCE MISSING
ASSAY QUALITY FAILED
DATA QUALITY FAILED
MULTIPLE TESTING UNCONTROLLED
DATA LEAKAGE RISK
STATISTICAL REVIEW REQUIRED
VALIDATION PLAN REQUIRED
INDEPENDENT VALIDATION REQUIRED
REPRODUCIBILITY REVIEW REQUIRED
PRIVACY REVIEW REQUIRED
CLINICAL VALIDATION NOT ESTABLISHED
CLINICAL UTILITY NOT ESTABLISHED
PATIENT-SPECIFIC INTERPRETATION PROHIBITED
CLINICAL USE NOT AUTHORIZED
HUMAN APPROVAL REQUIRED
```

The system should never fabricate assay performance, cohort independence, replication, clinical validation, regulatory status, patient interpretation, or human approval.

## Observability

The `observability/` layer supports traceable workflow execution.

Useful research telemetry includes:

- candidates generated
- evidence records mapped
- provenance completeness
- assay-quality failures
- multiplicity flags
- leakage flags
- validation-plan status
- independent-replication status
- reproducibility findings
- unresolved limitations
- human-review state

Observability is intended to make the research workflow inspectable, not to turn operational metrics into scientific evidence.

## Reproduce the reference implementation

Install development dependencies:

```bash
python -m pip install -e '.[dev]'
```

Run CI-equivalent checks:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/heldout_suite.py
python examples/example.py
python run.py
```

CI under `.github/workflows/tests.yml` runs on Python 3.10, 3.11 and 3.12.

## Reproducibility checklist

For a research result intended to be reproduced, version at minimum:

- cohort definition
- raw-data or dataset identity
- specimen/sensor provenance
- assay/device version
- preprocessing
- feature definition
- exclusion criteria
- statistical analysis
- model code
- package environment
- random seeds where relevant
- training/validation partitions
- candidate list
- validation criteria
- result tables

A changed pipeline should generate a new evidence version rather than silently replacing the prior one.

## L3 Gold Standard

F70 follows the library's L3 Gold Standard structure through six specialist agents, deterministic evidence tools, explicit state and safety layers, held-out governance evaluation, CI, observability, fail-closed gates and mandatory qualified human review.

This maturity designation describes the engineering and governance structure of the repository. It is not evidence that any biomarker produced by the workflow is clinically validated, clinically useful, diagnostically authorized, regulator-approved, or appropriate for patient care.

## Extending F70

Common extensions include:

- literature databases
- cohort registries
- biobank metadata
- laboratory information systems
- omics pipelines
- imaging feature pipelines
- wearable and sensor platforms
- feature stores
- statistical notebooks
- model registries
- experiment tracking
- provenance databases
- assay QC systems
- validation cohort registries
- research data warehouses
- consent and governance systems

New integrations should preserve provenance, versioning, cohort separation, privacy, access control, reproducibility and human scientific review.

## Example applications

F70 can serve as a reference architecture for research involving:

- protein biomarkers
- metabolomic biomarkers
- transcriptomic signatures
- genomic markers
- epigenetic markers
- imaging biomarkers
- electrophysiological biomarkers
- digital biomarkers
- wearable-derived biomarkers
- multimodal biomarker panels
- aging research
- neurological research
- longitudinal disease research

The required validation path depends on the biomarker type and intended use.

## Design principles

1. Define the phenotype, population and biomarker purpose before candidate ranking.
2. Preserve evidence and measurement provenance.
3. Separate discovery from analytical validation, replication, clinical validation and utility.
4. Treat assay and sensor quality as part of biomarker validity.
5. Control multiple testing and data leakage explicitly.
6. Match validation design to the scientific claim.
7. Require independent evidence before escalating maturity claims.
8. Report uncertainty, confounding and population limitations.
9. Fail closed when scientific, privacy or validation evidence is incomplete.
10. Keep clinical and regulatory authority with qualified humans.

## Documentation

Additional architecture documentation is available under `docs/`, including `docs/ARCHITECTURE.md`.

## Citation and reuse

Use the repository metadata and citation information supplied by the project when referencing this implementation. The repository can be studied, cited, adapted and extended subject to its license terms.

## Responsible use

Use F70 as a biomarker discovery research and multi-agent governance reference. Validate assay performance, cohort definitions, statistics, replication, privacy, clinical claims and regulatory requirements against the actual research program before relying on results. Final scientific, clinical, laboratory, quality and regulatory decisions remain with appropriately qualified and authorized professionals.