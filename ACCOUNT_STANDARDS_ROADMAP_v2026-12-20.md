# Account Standards Roadmap · rtynbirf
**Version:** 2026-12-20  
**Status:** Canonical execution plan for multi-agent remediation  
**Owner:** human maintainer  
**Goal:** Bring the entire GitHub account to world-class engineering portfolio standards (clarity, trustworthiness, maintainability, security, evidence-based status).

---

## 1. Mission

Transform the account from a high-volume experimental fleet into a **reviewable, trustworthy, showcase-ready** engineering organism:

- Every active repository has an accurate description, maturity label, working README, LICENSE, SECURITY.md, and basic governance.
- Open PRs and issues are classified, owned, and have a next action.
- CI is reproducible and meaningful (exact HEAD checks).
- No generated state, secrets, or unexplained artifacts leak into source.
- Critical workflows use least privilege + pinned actions.
- Progress is measured by evidence, not activity.

This is **not** a bulk-close exercise. Quality and traceability first.

---

## 2. Non-negotiable Rules (apply to every agent)

1. Never merge, close, delete, force-push, or rewrite history without explicit human approval.
2. Never claim CI passed unless checks ran against the exact PR HEAD SHA. Record SHA + run URLs.
3. One agent = one workstream = one branch/PR. No concurrent edits to the same files.
4. Start from current default branch. Declare dependencies explicitly.
5. Do not commit generated state, caches, local DBs, secrets, credentials, personal data, build outputs, or temporary sidecars unless the repo explicitly versions them.
6. Never invent approvals, safety sign-offs, test results, measured values, or production readiness.
7. Preserve unique useful work when superseding. Close only after human approval and full behavior transfer.
8. Keep changes minimal, tested, reversible, and documented.
9. Stop and report if permissions, secrets, production data, or safety-critical decisions are required.
10. Human is the final merge authority.

---

## 3. Current Account Snapshot (2026-12-20)

- Public repositories: ~91
- Flagship / high-activity: `genesis-v05` (120+ open issues), `rtynbirf` (profile + remediation), `singulyar`, `.github`, `index`, `khozyain`, doctrine/book repos, swarm cells.
- Existing assets:
  - `GITHUB_ACCOUNT_REMEDIATION_ROADMAP.md` (previous plan)
  - `KNOWN_ISSUES.md`, `TODO.md`, `AGENTS.md`, `INITIATIVES.md`
  - Issue #26 — coordination for remediation
- Known residual classes of issues (from prior waves + current observation):
  - Large number of open issues in genesis-v05 (full-cycle work in progress)
  - Platform-side cron unreliability (compensated by workflow_run + manual keys)
  - Historical secret rotation needs (human action)
  - Incomplete uniformity of LICENSE / SECURITY / CODEOWNERS / Dependabot / tag rulesets on older bodies
  - Documentation maturity and README consistency vary
  - Some archived or museum bodies still need clear status labels

---

## 4. Work Packages for Agents

### AGENT 0 — Coordinator / Auditor (read-only preferred)
**Scope:** entire accessible account  
**Deliverable:** dated inventory report + classification of every open PR/issue  
**Actions:**
- Enumerate all non-archived repos, default branches, open PRs/issues, workflows, branch protection/rulesets, stale branches, latest activity.
- Classify each open PR: READY_FOR_REVIEW | NEEDS_REBASE | BLOCKED_CI | DEPENDENCY_STACK | POSSIBLE_DUPLICATE | SUPERSEDED_CANDIDATE | NEEDS_HUMAN_DECISION.
- Publish inventory as Markdown artifact and update tracking issue #26.
- Do **not** close or edit anything.

**Acceptance:** inventory covers every accessible non-archived repo; every open PR has classification + next action; no unverified counts.

### AGENT 1 — Profile & Governance Baseline
**Scope:** `rtynbirf/rtynbirf`, `.github`, `index`, `khozyain`  
**Focus:** make the account “face” and control plane clean.
- Ensure README, LICENSE, SECURITY.md, CODEOWNERS, CITATION.cff are accurate and current.
- Align AGENTS.md / INITIATIVES.md / TODO.md with this roadmap.
- Verify/repair key workflows (least privilege, pinned actions, concurrency groups).
- Update living snapshot tables.

### AGENT 2 — Uniform Repository Hygiene (batch mode)
**Scope:** all active non-archived repos, in batches of ≤ 5–8 repos per PR  
**Checklist per repo:**
- [ ] Accurate description + topics
- [ ] LICENSE present and correct
- [ ] SECURITY.md present
- [ ] CODEOWNERS (or explicit decision why not)
- [ ] Dependabot or Renovate configured where appropriate
- [ ] Basic README structure: purpose, status/maturity, how to run/test, license
- [ ] No obvious generated state in default branch
- [ ] Tag ruleset or branch protection for critical repos

Prefer small, focused PRs. Document any exception.

### AGENT 3 — CI / Supply-chain Hardening
**Scope:** workflows across active repos  
- Pin third-party actions to immutable SHAs.
- Apply least-privilege `permissions:`.
- Add concurrency groups to prevent overlapping runs.
- Ensure required checks are meaningful and run on exact HEAD.
- Remove or quarantine broken/zombie workflows.
- Never rotate or print secrets.

### AGENT 4 — Genesis & High-Value Projects Stabilization
**Scope:** `genesis-v05` + related production repos  
- Align with the Full Cycle 1585 Operating Board already established.
- Help reduce noise in open issues by classification and clear next actions (do not mass-close).
- Ensure production-contract, validator, and witness integrity.
- Support INT/WP01 stabilization first.

### AGENT 5 — Documentation & Maturity Labels
**Scope:** READMEs, topics, project maturity  
- Introduce consistent maturity labels: `experimental` | `beta` | `stable` | `archived/museum` backed by evidence.
- Standardize README skeleton where missing.
- Fix broken links and empty vanity badges.
- Make flagship projects clearly distinguishable.

### AGENT 6 — Secrets & Human-Only Actions Tracker
**Scope:** documentation only  
- Maintain a clear list of actions that require the human (PAT rotation, Enable Actions on forks, ruleset creation where API insufficient, etc.).
- Never attempt to perform them.

---

## 5. Delivery Order (recommended)

1. AGENT 0 → full inventory + classification (foundation)
2. AGENT 1 → profile & control plane clean
3. AGENT 3 → critical CI hardening (security first)
4. AGENT 2 → hygiene batches (start with most visible / most starred / most open-issue repos)
5. AGENT 4 → genesis stabilization (coordinate with existing Full Cycle board)
6. AGENT 5 → documentation polish
7. Final scorecard by coordinator + human sign-off

---

## 6. Definition of Done for the Account

The account is “world-class ready” when:

- Every active repo is inventoried and has accurate description + maturity status.
- Every open PR is classified, has current base, owner, reason to stay open, and next action.
- No PR is merged solely to reduce counts.
- Required checks pass on exact HEAD for PRs declared ready.
- No generated state or secrets in source diffs.
- Critical workflows use least privilege + pinned actions.
- Issues have owners/next actions or are closed with evidence.
- A human maintainer signs off the final scorecard.

---

## 7. Reporting Cadence

Each agent posts short updates in issue #26 (and relevant repo issues):

**Done** — what + evidence (SHA / PR / run)  
**Evidence** — tests, CI links, inventory excerpts  
**Blockers** — with reproduction  
**Next** — concrete next slice

Coordinator keeps a living table of packages: Completed / Active / Blocked / Awaiting Human.

---

## 8. Relationship to Existing Documents

- This roadmap **supersedes** older scattered TODOs for account-level remediation.
- It coexists with and references:
  - `GITHUB_ACCOUNT_REMEDIATION_ROADMAP.md` (previous detailed agent roles)
  - `KNOWN_ISSUES.md` / `TODO.md` (historical scars)
  - Full Cycle Operating Board in `genesis-v05` #178
- When in conflict, prefer the stricter safety and evidence rules of this document.

---

**End of Account Standards Roadmap v2026-12-20**

Agents: claim your package in issue #26 using the CLAIM format, work in small batches, report evidence, stop at human boundaries.