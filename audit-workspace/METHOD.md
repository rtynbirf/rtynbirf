# Audit method

## Evidence labels

- **OBSERVED** — directly read from a live API response, file, workflow run, test, or reproducible execution. Include URL/ref, SHA, and timestamp.
- **INFERRED** — reasoned conclusion from observed evidence; state assumptions and confidence.
- **PROPOSED** — recommended change, not yet implemented.
- **UNKNOWN** — not inspected, unavailable, ambiguous, or not reproducible.

## Per-repository checklist

For each repository, record:

| Dimension | Minimum evidence |
|---|---|
| Identity | full name, owner/organization, visibility, fork/archive, default branch |
| Activity | latest push, latest commit, release/tag activity |
| Purpose | description, README, product boundary, maturity evidence |
| Governance | LICENSE, SECURITY, CODE_OF_CONDUCT, CONTRIBUTING, CODEOWNERS, templates |
| Build | language/runtime, dependency manifests, documented install/build/test |
| Tests | test inventory, executed commands, result, commit SHA |
| CI/CD | workflows, permissions, pinned actions, concurrency, exact-head status |
| Security | secret scanning status, dependency alerts, permissions, untrusted input handling |
| Releases | tags, changelog, artifact provenance, rollback path |
| Work queue | every open issue/PR with state, age, owner, dependencies, checks, next action |
| Runtime | deployment target, health checks, SLO/SLI, logs/metrics/traces, backup/recovery |
| Product | user-visible capabilities demonstrated end-to-end |
| Integration | upstream/downstream links, contracts, schema compatibility |
| Findings | reproducible bugs, severity, impact, evidence, remediation |
| Features | user need, expected outcome, cost/risk, acceptance criteria |

## Scoring

Do not assign subjective “quality percentages”. For each applicable control use:
- PASS — evidence meets the stated acceptance criterion.
- PARTIAL — implemented but incomplete or weakly evidenced.
- FAIL — verified defect or missing mandatory control.
- N/A — demonstrably not applicable, with reason.
- UNKNOWN — not checked or insufficient evidence.

Report coverage separately:
- Inspection coverage = inspected repositories / in-scope repositories.
- Control coverage = controls with a result / applicable controls.
- Pass rate = PASS / controls with a conclusive result (show PARTIAL/FAIL separately).
- Product completion is assessed against the project's own acceptance criteria, not repository hygiene.

## Prioritization

Use impact × likelihood × exposure, then account for exploitability, blast radius, reversibility, and remediation cost. Critical/security incidents outrank cosmetic consistency. Avoid arbitrary numeric risk scores without calibrated scales.

## World-practice reference baseline

Use current primary sources and established practice, not slogans:
- NIST SSDF (SP 800-218): secure development practices integrated into the SDLC.
- SLSA: build provenance and supply-chain integrity levels.
- OpenSSF Scorecard: automated checks for repository security posture.
- Google SRE Workbook: SLI/SLO, error budgets, incident response, toil reduction.
- DORA: delivery throughput and instability measured together.
- OWASP ASVS / SAMM: application security verification and maturity.
- ISO/IEC 25010: product quality model; select relevant characteristics per product.
- W3C / IETF / Unicode Consortium / domain standards as applicable to each project.

These are reference frameworks, not automatic compliance badges. Map controls to actual product risk and repository context.

## Change protocol

1. Read project-specific instructions before inspecting or editing.
2. Start read-only; record exact branch and commit SHA.
3. Reproduce findings before proposing fixes.
4. Prefer isolated branches and small diffs.
5. Run relevant tests; read changed files back; compare diff.
6. Record exact workflow run and SHA. Pending/cancelled is not passing.
7. Do not merge or alter production state without explicit approval.
