# Audit scorecard and evidence rules

## Do not collapse the whole into one guessed percentage

For each repository and for the Semantic Core vertical slice, record:

| Dimension | Numerator | Denominator | Status |
|---|---|---|---|
| Requirements implemented | Verified implemented requirements | Identified applicable requirements | UNKNOWN until denominator established |
| Requirements tested | Requirements with passing relevant tests | Applicable requirements requiring tests | UNKNOWN |
| Contracts integrated | Contracts verified across producer/consumer | Required contracts identified | UNKNOWN |
| Runtime acceptance | Scenarios observed in real runtime | Required runtime scenarios | UNKNOWN |
| Security controls | Controls evidenced as effective | Applicable controls identified | UNKNOWN |
| Operations/recovery | Recovery/observability controls tested | Applicable controls identified | UNKNOWN |

Formula only after denominators exist: `100 × numerator / denominator`. Report failures, unknowns, exclusions, evidence age, and sample size beside every percentage.

## Mandatory state vocabulary

`OBSERVED`, `INFERRED`, `PROPOSED`, `UNKNOWN`, `NOT_APPLICABLE`, `BLOCKED`, `FAIL`, `PASS`.

- Missing evidence is UNKNOWN, not FAIL and not PASS.
- A failing check is FAIL even if other checks are green.
- A disabled workflow is not a passing workflow.
- A docs-only deliverable is not an implemented product feature.
- A passing unit test proves only its tested scope.
- A score from an LLM or automatic metric is a signal, not semantic truth.
- Do not extrapolate a sampled result to all repositories.

## Candidate global practice families to assess against evidence

- Secure development lifecycle and software supply-chain provenance (NIST SSDF, SLSA/SBOM/signing where relevant).
- Reliability engineering (service indicators/objectives, error budgets, incident learning, recovery tests).
- Delivery performance and continuous improvement (DORA metrics; avoid optimizing vanity activity counts).
- Reproducible builds, test pyramids, contract/integration tests, and independent acceptance.
- Accessibility, privacy/data minimization, and threat modelling for user-facing or data-processing components.
- Semantic evaluation: provenance-preserving transformations, adversarial/contrastive test sets, human adjudication, uncertainty/alternatives, and explicit distinction between metric scores and correctness.

These are assessment lenses, not automatic mandates. Applicability must be demonstrated per repository and product.
