# GENESIS — repository hygiene, identity, CI policy and current-state audit
Date: 2026-12-23 12:33 UTC
Repository: genesis-engine-project/genesis
Inspected main SHA: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b

## Executive summary
This pass adds a fresh read-only audit of repository metadata, root inventory, README, CODEOWNERS, citation metadata, security policy, Dependabot, required workflows and the open PR census. No files in the target repository were changed.

The repository is actively developed and has meaningful controls: MIT license, SECURITY.md, Dependabot for GitHub Actions, 15 workflows, pinned action SHAs, a main ruleset and successful latest main checks. The main new weaknesses are repository identity/documentation drift, duplicate ownership files, missing contribution standards, absent Python project/tooling metadata, and required-check policy gaps.

## 1. Verified current snapshot
- Public, non-archived repository; default branch main; MIT license.
- Main SHA: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b.
- Complete recursive tree: 1,274 entries; 1,191 blobs; 83 tree entries/directories; 283 Python files; 141 filenames matching test_*.py.
- 15 GitHub Actions workflow files.
- 21 open PRs at the time of inspection.
- 12 check runs for inspected main SHA; all completed successfully.
- Latest push runs at 2026-12-23 05:30 UTC for GENESIS integrity contracts, pentad and genesis-v05-watch succeeded.
- Active ruleset main-stream0-gate targets main and requires contexts agent-pr-gate, selftest and integrity-contracts; strict checks; blocks deletion and non-fast-forward; no bypass actors.
- Ruleset does not require PR review count, code-owner approval, conversation resolution, signed commits, linear history, merge queue or deployment success.
- Direct branch-protection API read returned 403 Resource not accessible by integration. Therefore any additional classic branch-protection settings are UNKNOWN, not absent.

## 2. New DOC-01 — README is stale and identifies the wrong project state (HIGH)
The current main README:
- H1 describes “GENESIS v0.5 — Operator Genesis + неподвижная точка”.
- README's generated passport reports 343 files, 29 folders, 188 commits, updated 2026-12-16, 1 release.
- Current repository snapshot contains 1,191 tracked blobs and 83 tree entries/directories; README counters are stale and materially inconsistent.
- README is still framed as genesis-v05 and documents v0.5-v0.9 status, while current main contains later modules and the broader genesis-engine-project/genesis identity.
- It contains older project/repository references and does not provide a current concise architecture/status overview.

Fix:
1. Replace or clearly demote historical v0.5 intro to an archived/historical section.
2. Write top-level README around current project purpose, supported workflows, architecture diagram, quickstart, tested Python version, supported platforms, security boundaries, limitations and contribution path.
3. Generate counts from Git tree in CI or remove mutable counters entirely. Never manually maintain counts in README.
4. Distinguish “implemented”, “tested in CI”, “tested with real external provider”, and “production deployed”.
5. Add last verified commit SHA/date to generated status only if reproducible from CI.

## 3. New DOC-02 — CITATION.cff points to the wrong repository (HIGH)
Current CITATION.cff states:
- title: genesis-v05
- repository-code: https://github.com/rtynbirf/genesis-v05
- version: 0.5.0
- date-released: 2026-11-28
- abstract describes the older v0.5 snapshot.

Current repository is genesis-engine-project/genesis. This is citation/provenance identity drift.
Fix title, repository-code, version/release date and abstract to match the actual current project/release. If no stable release exists in this repository yet, omit or accurately represent release version/date rather than carrying metadata from the predecessor repository.

## 4. New GOV-01 — duplicate CODEOWNERS files create ambiguity (MEDIUM)
Two files exist:
- /CODEOWNERS: * @rtynbirf
- /.github/CODEOWNERS: global owner plus /.github/ owner.

GitHub searches .github/CODEOWNERS before root CODEOWNERS, so the .github file wins; the root copy is ignored for ownership evaluation. Keeping two copies is misleading and invites drift.
Fix:
1. Keep one canonical /.github/CODEOWNERS.
2. Assign owners by critical subsystem where distinct maintainers exist; retain a global fallback.
3. Add explicit ownership of /.github/CODEOWNERS itself.
4. Enable required code-owner approval in main ruleset if review process and staffing support it.
5. Validate every pattern with GitHub's CODEOWNERS checks and ensure named owners have write access.

## 5. New GOV-02 — missing contributor and collaboration standards (MEDIUM)
Confirmed absent from root and .github:
- CONTRIBUTING.md
- CODE_OF_CONDUCT.md
- .github/ISSUE_TEMPLATE/
- .github/PULL_REQUEST_TEMPLATE.md

SECURITY.md and LICENSE do exist. README, SECURITY and LICENSE are not enough for a maintainable open-source contribution process.
Fix:
- CONTRIBUTING.md: environment setup, supported Python, tests, lint/type checks, formatting, branch/commit conventions, PR scope, evidence requirements, release process.
- CODE_OF_CONDUCT.md: adopt Contributor Covenant or another explicit policy, plus reporting channel.
- Issue forms: bug report, security-sensitive issue guidance, feature request, documentation defect.
- PR template: problem, change, risk, tests, migration, security, evidence, rollback, checklist.
- Link all four from README.

## 6. New PY-01 — no canonical Python project/tooling manifest (MEDIUM)
The main tree has no pyproject.toml, requirements.txt, setup.cfg or pytest.ini.
The project currently relies on direct Python invocation and unittest commands in README/workflows. That is viable for stdlib-only portions but leaves no single machine-readable definition for:
- supported Python versions;
- package/module layout;
- lint/format/type-check configuration;
- optional extras for media/production adapters;
- build/package metadata;
- developer tool versions.

Fix:
1. Add pyproject.toml using PEP 621 metadata and a build backend only if packaging is intended.
2. Define supported Python version(s) and optional dependency groups; do not make external media tools mandatory for core unit tests.
3. Standardize Ruff (lint/format) and optionally mypy/pyright after baseline.
4. Add pytest only if the project wants it; unittest can remain, but make one documented canonical command.
5. Add a CI matrix for supported Python versions/platforms.
6. Generate lockfiles only for actual application/development dependency groups; avoid unnecessary runtime deps.

## 7. CI policy and security observations
### CI-01 — integrity-contracts path filter with required context (HIGH; previously identified)
Ruleset requires integrity-contracts; workflow only starts for a selected set of paths on push and pull_request. A README-only or unrelated change can skip workflow and leave a required context pending. GitHub documents this failure mode.
Fix: always trigger a lightweight required aggregator for every PR; conditionally run expensive integrity tests inside it while returning an explicit successful “not applicable” result when safe. Alternatively use a distinct always-on required context and remove the path-filtered context from ruleset. Validate with README-only PR and integrity-source PR.

### CI-02 — agent-pr-gate is intentionally scoped to agent/review branch names (MEDIUM)
The workflow always runs selftest, while the required agent-pr-gate job has an if requiring head branch prefix agent/ or review/. For other branches the job is skipped; GitHub treats skipped jobs as successful for required checks. This may be intentional policy, but the context name and ruleset make it look universal.
Fix: rename/split into an always-on generic PR policy check plus agent-specific check, or explicitly document and test the not-applicable behavior.

### CI-03 — pentad has contents:write (REVIEW)
pentad.yml uses contents:write and commits generated dm/ journal/state back to main. It is an intentional write workflow, not automatically a vulnerability. Keep it narrowly scoped:
- pin every action to verified full SHA (already done for checkout);
- restrict write token to the one job that commits;
- protect against untrusted PR execution (workflow currently push/schedule/dispatch on main, not pull_request);
- use explicit branch and path checks;
- ensure the commit cannot rewrite protected source files;
- retain audit trail and concurrency protection.
Consider moving the journal writer to a separate workflow with the minimum permissions.

### CI-04 — actions are pinned to full commit SHAs in inspected workflows (GOOD)
Keep this practice. Add Dependabot review and a documented controlled update process rather than switching to floating tags.

## 8. Security settings visibility
SECURITY.md exists and describes private vulnerability reporting. Dependabot config exists for GitHub Actions.
Repository security/analysis settings (dependency graph, Dependabot alerts, secret scanning, push protection, code scanning) were not readable from the available integration context in this pass. Mark their enabled state UNKNOWN; verify manually in Settings -> Security & analysis or with an admin-authorized connection.
GitHub recommends enabling dependency graph, Dependabot alerts, secret scanning, push protection and code scanning for public repositories where available.

## 9. Architecture and product completeness evidence from repository docs
README and TODO explicitly acknowledge important boundaries:
- runtime local persistence is not the same as multi-host distributed queue/leases;
- global planner optimality is not claimed;
- ffprobe structural QA is not aesthetic/editorial acceptance;
- real production credentials/provider availability are not implied by fixture tests;
- independent witness semantic implementation is still TODO;
- distributed execution follow-up is still TODO;
- VBench integration is still TODO;
- story phase generation GEN-PROD-071 is still TODO;
- OAIS/PREMIS/BagIt artifact passport remains TODO.
These should be represented as explicit acceptance criteria and release blockers where relevant, not hidden under broad “implemented” labels.

## 10. Repository organization recommendation — do not mass-move files blindly
The root currently mixes numerous Python modules, tests, architecture docs, ledgers, generated reports and production code. Moving files in one sweep risks breaking imports, workflows, artifact manifests and hash-bound provenance.
Recommended staged target:
- src/genesis/ — reusable importable library modules, grouped by domain (contracts, runtime, planner, workers, artifacts, media, provenance, security).
- tests/unit/, tests/integration/, tests/acceptance/ — test suites by execution scope.
- docs/architecture/, docs/adr/, docs/operations/, docs/security/, docs/research/.
- examples/ or demos/ — runnable demos and fixtures.
- scripts/ — maintenance and audit tools.
- data/fixtures/ — checked-in non-sensitive fixtures.
- .github/workflows/ and .github/ templates, CODEOWNERS.
- reports/ or artifacts/ only for intentionally versioned evidence, with generated/ephemeral artifacts excluded.
Migration method:
1. Create import/package map and dependency graph first (PR #41 is candidate).
2. Add package namespace and compatibility shims where required.
3. Move one domain per PR.
4. Update tests, workflows, review manifests, digest manifests, docs and import references in the same PR.
5. Require full regression + exact-head CI before next move.
6. Keep each PR reversible and small; no bulk rename mixed with feature work.

## 11. Updated progress measurement
- Main tree inventory: complete for inspected SHA.
- Open PR inventory: 21/21 on current API page.
- Root/repository metadata review: completed for README, both CODEOWNERS, SECURITY, CITATION, Dependabot and selected workflows.
- Workflow inventory: 15/15 paths enumerated; selected workflow source inspected.
- Full content review of all 15 workflows: incomplete.
- Full diff review of all 21 open PRs: incomplete.
- Runtime test execution from this audit: not performed.
- Admin-only security settings and branch-protection settings: unknown due to permission limits.
- Target repository changes: 0.

Do not publish an overall product-completion percentage from these audit coverage numbers. Establish a requirements catalogue first, then calculate weighted completion from acceptance evidence.

## 12. Prioritized actions
P0:
1. Fix required integrity-contracts context/path-filter design.
2. Correct README project identity and stale generated counts.
3. Correct CITATION.cff repository identity.
4. Review #51 divergence and #46 storage assumptions before merging those stacks.
5. Verify security settings and branch protection with admin-level access.

P1:
6. Consolidate CODEOWNERS and enable code-owner review if feasible.
7. Add CONTRIBUTING, CODE_OF_CONDUCT, issue forms and PR template.
8. Add pyproject.toml and canonical developer tooling.
9. Add always-on required aggregate check; distinguish agent-only policy gate.
10. Add dependency review, CodeQL/code scanning, secret scanning/push protection as plan/features permit.

P2:
11. Stage Python source/test/docs layout migration based on dependency graph.
12. Introduce ADRs and module ownership map.
13. Publish machine-readable capability-to-evidence matrix.
14. Add release checklist, SBOM/provenance and artifact retention policy.

## Official GitHub guidance
- Repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- CODEOWNERS behavior and location: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- Protected branches and review requirements: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository
- Secure use of GitHub Actions: https://docs.github.com/en/actions/reference/security/secure-use
- Dependency review: https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review
- Security and analysis settings: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
