# GENESIS repository hygiene / GitHub compliance audit — NEW
Date: 2026-12-23
Target: genesis-engine-project/genesis
Scope: read-only review of main tree, root, README, SECURITY, LICENSE, both CODEOWNERS files, .gitignore, Dependabot, Constitution, AGENTS, TODO, KNOWN_ISSUES and all 15 workflow YAML files.
No target files, settings, branches, PRs or workflows were changed.

## Executive summary
The repository already has substantial engineering and governance material. It has README, MIT LICENSE, SECURITY.md, CITATION.cff, CHANGELOG, TODO, KNOWN_ISSUES, Constitution, two CODEOWNERS files, Dependabot, 15 Actions workflows, tests and extensive architecture/migration/security documentation.

It is nevertheless not yet organized as a conventional contributor-ready GitHub software project. The strongest cleanup priorities are:
1. Rewrite the inherited/stale README identity and manually maintained repository passport.
2. Review and split the two privileged workflow write-back paths.
3. Keep exactly one effective CODEOWNERS file and introduce meaningful subsystem ownership.
4. Add contributor/community health files and issue/PR templates.
5. Reduce root-directory sprawl and clarify the lifecycle of the 860 KB REPO.txt.
6. Establish generated-vs-source policy, expand .gitignore and choose a policy for large binary media.
7. Add one stable aggregate PR CI gate and test path-filter coverage.
8. Decide and document whether the Python code is an installable package or a collection of scripts/prototypes.

## Measured structure
- Recursive Git tree: 1191 files, 83 directories, 1274 total entries.
- Root directory: 129 entries.
- Python files: 283.
- Root-level Python test files matching test_*.py: 48; recursive repository-wide count: 141 (93 nested test files were omitted from the original shorthand count).
- GitHub Actions workflows: 15.
- Markdown files: 487.
- JSON files: 240.
- YAML files: 16.
- REPO.txt at root: 860,816 bytes.
- Large media is committed directly: EP002 animatic MP4 39,554,604 bytes; EP002 master 38,673,813 bytes; EP002 shorts 28,107,807 bytes; multiple WAV files about 12.48 MB each.
These are counts from the main tree at review time, not counts of logical modules or product requirements.

## Positive findings — already in place
1. README exists and includes run instructions, feature descriptions, explicit limitations, and links to architecture/migration documentation.
2. MIT LICENSE exists.
3. SECURITY.md exists.
4. CITATION.cff exists.
5. CHANGELOG.md, TODO.md, KNOWN_ISSUES.md and GENESIS_CONSTITUTION.md exist.
6. Dependabot is configured for GitHub Actions weekly updates.
7. All 15 inspected workflow files specify permissions explicitly. Most use contents:read; source-account-audit and pentad are exceptions with write authority for documented write-back tasks.
8. All uses: references observed in the 15 workflow files are pinned to full commit SHAs.
9. Most workflows have narrow paths triggers and concurrency controls.
10. Root and .github CODEOWNERS files exist (but see ambiguity below).
11. Extensive docs subdirectories exist for architecture, assurance, decisions, engineering, governance, migration, principles, provenance and security.

## Findings and recommended changes

### GH-01 — HIGH: README is inherited/inconsistent with target identity
Evidence:
- README title is “GENESIS v0.5 — Operator Genesis + неподвижная точка”.
- It describes inherited genesis-v05 lineage and external image assets served from rtynbirf/genesis-v05@main.
- Its visible repository passport says 343 files, 29 folders, 188 commits, updated 2026-12-16, while the current target tree contains 1191 tracked blobs and 83 directories (root has 129 entries). The passport is stale/inconsistent.
- README mixes old v0.5 framing with newer GENESIS Core v0.9 and migration governance material.
Recommendation:
- Rewrite the top of README as the canonical target landing page: “GENESIS Engine”, mission in one paragraph, current status (experimental / production HOLD as appropriate), supported Python version, quickstart, test command, architecture map, contribution/security links, license and release policy.
- Remove or relocate the inherited repository passport stats. If useful, generate them automatically in CI; do not manually maintain volatile file/commit counts.
- Replace cross-repository jsDelivr images with assets stored in this repository or stable versioned release assets.
- Move long feature history and production narrative into docs/architecture and CHANGELOG. README should be a map, not a second changelog.
- Separate “implemented”, “tested”, “independently accepted” and “blocked”. Never describe synthetic media as production release.

### GH-02 — HIGH: privileged write-back workflows need tighter separation
Evidence:
- .github/workflows/pentad.yml declares contents:write, checks out using default checkout credential behavior, writes dm/, commits and pushes to the triggering branch. It runs only when github.ref is refs/heads/main, but is scheduled/dispatchable and has direct push logic.
- .github/workflows/source-account-audit.yml declares contents:write alongside read scopes, despite its name “read-only source-account audit”. Analysis is read-only, but a later step writes a snapshot under docs/migration, commits and pushes it. That step is continue-on-error: true, so the overall workflow may succeed even if snapshot persistence fails.
Recommendation:
- Rename source workflow to make split intent explicit (e.g. source-account-audit-and-snapshot) or split into separate audit and publication jobs.
- Audit job: permissions only contents:read, actions:read, issues:read, pull-requests:read, security-events:read as required; no write token.
- Snapshot job: only contents:write, needs audit, only on trusted main/approved manual dispatch, explicit branch guard, protected environment if appropriate, and no execution of untrusted PR code.
- Prefer a narrowly scoped GitHub App installation token or other short-lived least-privilege credential for write-back. Do not make write permission available to analysis steps.
- Remove continue-on-error if snapshot persistence is an acceptance requirement. Otherwise publish a distinct “audit passed, persistence failed” state and do not label it fully successful.
- In pentad, isolate the write job, add concurrency that prevents competing journal writers, make retries bounded and fail loudly if all pushes fail, and document why automated main writes are required. Consider PR instead of direct push if the journal does not strictly require append-on-main.
- Explicitly set persist-credentials:false on checkout in read-only jobs. For the write job, use a dedicated credential only for the push step.
- Confirm branch protection/rulesets and bypass actors before relying on automation. The integration could not read current protection/ruleset settings, so their state is UNKNOWN.

### GH-03 — MEDIUM: two CODEOWNERS files create precedence ambiguity
Evidence:
- Root CODEOWNERS contains * @rtynbirf.
- .github/CODEOWNERS separately contains * @rtynbirf and /.github/ @rtynbirf.
- GitHub recognizes CODEOWNERS in supported locations with precedence; a root file takes precedence over .github/CODEOWNERS. Keeping both suggests the .github-specific rules are active when the root file wins.
Recommendation:
- Keep exactly one canonical file. Prefer .github/CODEOWNERS or root, but do not keep both.
- Add meaningful ownership by subsystem (e.g. /runtime/, /security/, /.github/workflows/, /GENESIS/production/) with actual responsible maintainers/teams.
- Keep security-critical paths requiring the appropriate independent reviewer. A single catch-all owner is not a substitute for two-person review or CODEOWNERS approval policy.
- Test ownership with a sample PR and require code-owner review in branch rules.

### GH-04 — MEDIUM: missing contributor/community health files and templates
Recursive tree does not contain CONTRIBUTING.md, CODE_OF_CONDUCT.md, .github/ISSUE_TEMPLATE/, .github/PULL_REQUEST_TEMPLATE.md or a SECURITY advisory template.
Existing SECURITY.md is positive, but the project should make disclosure and response process discoverable and precise.
Recommendation:
- Add CONTRIBUTING.md: supported Python version, environment setup, install/test/lint/type-check/format commands, branch/commit conventions, PR acceptance checklist, evidence expectations, generated-file policy, how to update docs and migrations.
- Add CODE_OF_CONDUCT.md using Contributor Covenant or a deliberately chosen equivalent, plus a contact/enforcement route.
- Add .github/ISSUE_TEMPLATE/bug_report.yml, feature_request.yml, security instructions pointing to private reporting (never solicit exploit details publicly), and config.yml if desired.
- Add .github/PULL_REQUEST_TEMPLATE.md requiring linked issue/decision, scope, design, tests (including negative/failure tests), security impact, migration/rollback, evidence links, docs updates and checklist.
- Keep SECURITY.md focused on supported versions, private reporting channel, response SLA maintainers can meet, coordinated disclosure and incident handling. Remove legal/compliance assertions unless verified by legal owner.

### GH-05 — MEDIUM: root directory is crowded; module boundaries need expression in layout
Evidence:
- 129 root entries; production files, core modules, tests, reports, media, scripts, registries and historical artifacts are at root.
- 283 Python files and 48 test_*.py files are tracked overall.
- Constitution says target is a modular monorepository with explicit boundaries; root layout does not consistently express those boundaries.
Recommendation — staged, compatibility-preserving:
1. Do not bulk-move everything. First create an inventory with owner, purpose, lifecycle (active/legacy/generated/fixture), importers, tests and consumers.
2. Establish stable top-level packages, for example src/genesis/ for installable production library modules (or deliberate top-level genesis/ if src-layout migration is not yet safe); tests/ mirroring package boundaries; tools/ for developer/admin scripts; examples/ for runnable demos; fixtures/ for test-only fixtures; docs/ for normative docs, ADRs, runbooks, migration and evidence.
3. GENESIS/production may remain a separately governed production domain until its own migration gate closes.
4. Move one bounded subsystem at a time; update imports, workflow paths, README commands, CODEOWNERS, manifests and links in the same PR.
5. Add import-compatibility tests and old-path deprecation shims only where external consumers exist.
6. Archive obsolete material under archive/ with owner, reason and retention policy; do not delete source lineage or flatten historical evidence.
7. Keep generated outputs out of source directories and distinguish committed fixtures from generated run artifacts.

### GH-06 — MEDIUM: REPO.txt is a large opaque root artifact
Evidence: REPO.txt is 860,816 bytes and lives at repository root.
Recommendation:
- Determine whether it is source input, migration evidence, exported archive or canonical specification.
- If canonical, split into smaller versioned documents under docs/ with a manifest and links.
- If generated snapshot, store under docs/migration/snapshots/ or release artifacts, with generator, source revision, timestamp and checksum.
- If archival input, move to archive/source-material/ with provenance and retention; do not maintain a second editable source of truth.
- Add a CI check preventing accidental duplicate/stale copies and record SHA-256 in a manifest.

### GH-07 — MEDIUM: large binary media should be evaluated for Git LFS or artifact storage
Evidence: committed MP4s approx 13–40 MB and multiple WAVs approx 12.48 MB. These are below GitHub's 100 MB hard per-file push limit but increase clone/history costs.
Recommendation:
- Decide which media is source-of-truth, release deliverable or disposable intermediate.
- Use Git LFS for versioned large media that must live alongside source; use object storage or GitHub Releases/Actions artifacts for generated intermediates and CI outputs.
- Keep lightweight manifests in Git: path/URI, SHA-256, byte size, codec/profile, provenance, license/rights, retention and approval state.
- Do not migrate existing media blindly: LFS migration rewrites history if applied retroactively. First inventory clone impact, collaborators, forks, tags and rollback plan; use a separate approved migration PR/plan.
- Extend .gitignore for temporary render/cache outputs, but do not ignore approved release masters or source assets without explicit policy.

### GH-08 — MEDIUM: .gitignore is too small for a Python/media/build repository
Evidence: .gitignore currently only contains __pycache__/ and *_run.txt.
Recommendation:
- Add patterns appropriate to actual tools and paths: *.py[cod], .venv/, venv/, .pytest_cache/, .mypy_cache/, .ruff_cache/, .coverage, htmlcov/, build/, dist/, *.egg-info/, .DS_Store, editor temp files, generated render/cache dirs and local secrets/config.
- Use narrow, explicit ignores for generated media and runtime outputs. Do not blanket-ignore JSON, WAV, MP4, manifests or test fixtures.
- Add a CI cleanliness check and documented generated-vs-committed policy.

### GH-09 — MEDIUM: Python packaging and quality-tool configuration is not discoverable at root
Evidence: root tree has no pyproject.toml, setup.cfg, setup.py, tox.ini, Makefile or root requirements*.txt. README invokes many Python scripts/tests directly.
Recommendation:
- Decide if GENESIS is a distributable/installable Python package or a repository of executable prototypes. State this clearly.
- If package: add pyproject.toml with build backend, supported Python versions, runtime/dev optional dependencies, pytest config, Ruff lint/format, mypy/pyright if used, coverage, package discovery and entry points.
- Add reproducible dependency lock (uv.lock or equivalent) if dependencies are required; do not add dependencies that are not needed.
- Add task targets: test, lint, format-check, typecheck, security, docs-check, all.
- If stdlib-only by design, encode that in CI (dependency allowlist/absence check) and document per subsystem; do not imply installable package support until established.

### GH-10 — MEDIUM: 15 workflows need a central CI contract and path-filter coverage
Positive: all 15 inspected workflow files pin uses: to full commit SHAs and declare explicit permissions; most are contents:read.
Risks:
- Many workflows use narrow paths filters. A new source file, shared helper, test helper, contract, config or documentation file may not trigger the relevant gate if omitted from filters.
- Required status check names must be stable and unique; GitHub warns duplicate names can create ambiguous required checks.
- No single aggregate required check was confirmed from this inspection.
Recommendation:
- Add one always-triggered lightweight ci-gate.yml on every pull_request (without path filters) that reports a stable required status and delegates/validates relevant jobs.
- Keep expensive domain workflows path-filtered, but use changed-file mapping with tests to verify path coverage.
- Define CODEOWNERS/required checks and security jobs in a versioned CI policy document.
- Add workflow linting (actionlint) and YAML schema validation.
- Keep third-party Actions pinned to full SHA; add scheduled automation to propose pin updates with review.
- Use minimal permissions at workflow and job level; use job-level overrides rather than broad workflow-wide write.
- Add timeout-minutes to every job; cancel stale PR runs where safe; preserve exact-SHA audit jobs where required.
- Pin Python version and dependencies consistently; upload test reports with limited retention and no secrets.
- Check artifact retention and ensure no sensitive data enters artifacts.

### GH-11 — MEDIUM: automated main-branch write path needs an auditable contract
Evidence: pentad intentionally commits journal changes directly to main; source audit pushes snapshot to the branch that triggered it.
Recommendation:
- Document allowed bot identities, exact writable paths, schedule/manual triggers, protected environment, branch restrictions, token type, audit trail and rollback.
- Prefer append-only data via dedicated GitHub App with path-limited behavior where possible; otherwise use PR + review.
- Do not let general test/analysis jobs inherit a write token.
- Ensure ruleset bypass is not granted to automation unless absolutely required and narrowly scoped.
- Test race behavior and make failed push attempts visible as failed status.

### GH-12 — LOW/MEDIUM: project governance has duplicate status surfaces
Evidence: README, CHANGELOG, TODO, KNOWN_ISSUES, WORK_REPORT, REPORT, GENESIS_3_1_EVALUATION, Constitution and many docs/migration files all carry status information.
Recommendation:
- Establish one machine-readable docs/status/PROJECT_STATUS.yml with release/version, current phase, per-subsystem status, evidence links, blockers, owner, last verified SHA/date.
- Generate status summary in README and reports from this source.
- Define precedence: Constitution (normative principles) > ADR/decision (specific decisions) > contracts (acceptance) > code/tests (implementation evidence) > status register (summary) > README (navigation). README must never overrule evidence.
- Add stale-link and required-reference checks.

## Proposed clean GitHub repository structure (target state)
This is a target proposal, not a mandate to move everything at once:

.github/
  CODEOWNERS
  ISSUE_TEMPLATE/
    bug_report.yml
    feature_request.yml
    config.yml
  PULL_REQUEST_TEMPLATE.md
  dependabot.yml
  workflows/
    ci-gate.yml
    tests.yml
    security.yml
    docs.yml
CONTRIBUTING.md
CODE_OF_CONDUCT.md
LICENSE
README.md
SECURITY.md
CITATION.cff
CHANGELOG.md
pyproject.toml              # only if package/tooling decision confirms
src/genesis/                # after import-safe staged migration
tests/
tools/
examples/
fixtures/
docs/
  architecture/
  decisions/
  engineering/
  governance/
  migration/
  provenance/
  runbooks/
  security/
  status/
GENESIS/production/         # domain governed separately during migration

## GitHub setup checklist — owner/admin actions
Current branch-protection/ruleset state is UNKNOWN because the GitHub App connection returned 403 for branch-protection read. Do not say protections are absent.
Recommended main ruleset:
- Require pull request before merging.
- Require at least one approving review; require CODEOWNERS review for owned paths.
- Dismiss stale approvals when new commits are pushed; require approval of most recent push where appropriate.
- Require all conversations resolved.
- Require a stable aggregate CI check plus relevant security checks.
- Require branches up to date or use merge queue if throughput justifies it.
- Block force pushes and deletion.
- Restrict bypass; document any emergency bypass and log it.
- Signed commits are recommended where operationally supportable.
- Prefer one documented merge strategy (e.g. squash for feature work) rather than enabling multiple methods without reason.
Security settings:
- Enable Dependabot alerts and security updates.
- Enable secret scanning and push protection where available for this public repository.
- Enable CodeQL/code scanning for Python and dependency review on PRs.
- Enable private vulnerability reporting.
- Review Actions allowed actions, default workflow token permissions (read-only), fork PR approval policy, artifact retention and environment protection.
- Use GitHub App or fine-grained tokens, not long-lived broad PATs.
Community health:
- README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, CITATION, issue templates, PR template, CODEOWNERS.
These are recommended practices, not all hard platform requirements.

## Priority remediation plan
P0 (before more feature development or production enablement)
1. Owner/admin verify current organization and repository Actions settings; make default token read-only and restrict allowed actions.
2. Review pentad/source-account-audit write paths; split read-only audit from write-back and fix swallowed persistence failure.
3. Confirm main ruleset/protection and required checks; record settings as code/documented policy.
4. Rewrite README identity/status and fix stale passport.
5. Establish one effective CODEOWNERS file and required code-owner reviews.

P1 (repository hygiene / contribution quality)
6. Add CONTRIBUTING, CODE_OF_CONDUCT, issue forms and PR template.
7. Expand .gitignore and document generated-vs-source assets.
8. Add central CI gate, workflow linting, path-filter coverage tests.
9. Establish pyproject/tooling policy or explicitly document scripts-only/stdlib-only approach.
10. Inventory large media and choose LFS/object-store policy; do not rewrite history without migration approval.

P2 (structural cleanup)
11. Inventory 129 root entries and move subsystems incrementally with compatibility tests.
12. Move or split REPO.txt with provenance.
13. Add canonical machine-readable project status and generated README status.
14. Archive obsolete reports/demos with explicit lifecycle/retention, never silently delete evidence.

## Defect classification
Confirmed repository hygiene findings:
- Stale/inherited README identity and manually maintained repository passport values conflict with current tree counts.
- Two CODEOWNERS files exist; root takes precedence, making .github copy ambiguous.
- Missing CONTRIBUTING.md, CODE_OF_CONDUCT.md, issue/PR templates.
- .gitignore covers only two patterns despite Python/media/build workflows.
- Main root has 129 entries; 860 KB REPO.txt and production binaries are tracked at current paths.
- Source-account workflow is named read-only while it also has a write-back phase; persistence failure is suppressed by continue-on-error.
- Two workflows have contents:write; both need explicit security review (pentad has an intended direct-write use).
Not confirmed:
- Current branch protection/rulesets, org Actions policy and security feature enablement are UNKNOWN.
- No exploitable vulnerability is asserted from this repository-layout review.
- Binary assets are not necessarily wrong to store in Git; LFS/object storage is a cost/maintainability recommendation, not a correctness bug.
- Missing CONTRIBUTING/CODE_OF_CONDUCT/templates are not GitHub protocol violations; they are contributor-readiness gaps.

## Percentages — honest measurement
- Tree inventory: 1191/1191 blobs enumerated = 100% of returned main tree.
- Workflow file inventory: 15/15 workflow YAMLs inspected at high level = 100%.
- Full settings/content/behavior certification: not complete.
- Product completion: NOT SCORABLE without an agreed acceptance-requirements denominator.
- Remediation completion: 0% (recommendations documented only; target repo unchanged).

## Official GitHub references
- Repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- PR standardization, templates, CODEOWNERS, protections and rulesets: https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests
- Protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- Contributor guidelines: https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors
- Organization repository roles: https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization

## Scope and next work
This is a high-level repository structure/configuration audit, not a full source-code security review. Next inspect every workflow step and changed source module, test exact path filters against the 283 Python files and 48 test files, validate CODEOWNERS behavior, and obtain owner/admin confirmation of organization settings and branch rules. Then propose small PRs in priority order; do not perform bulk moves or weaken protections.

## Revalidation addendum — 2026-12-23 (direct target-repository inspection)

### Exact target and revision
- Target repository: `genesis-engine-project/genesis` (confirmed installed repository; administrative access reported by GitHub connection).
- Target branch inspected: `main`.
- Inspected main commit: `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`.
- Target repository metadata: public, Python, MIT, 21 open items (the returned open-items page consists of 21 PRs), 15 workflow files.
- This addendum is stored in the separate audit workspace branch of `rtynbirf/rtynbirf`. No files or settings in `genesis-engine-project/genesis` were changed by this audit.

### Reconfirmed structure
- Recursive Git tree: 1,274 entries = 1,191 files + 83 directories.
- Root: 129 entries = 116 files + 13 directories.
- Python files: 283; root-level and nested tests matching the existing test naming pattern: 48; workflows: 15.
- `REPO.txt`: 860,816 bytes.
- The previous inventory counts are therefore reproduced on the inspected target revision.

### New / refined findings

#### GH-13 — HIGH: README still presents inherited v0.5 identity and stale repository passport
Directly re-read `README.md` on `main`. It still opens with “GENESIS v0.5 — Operator Genesis + неподвижная точка”, describes the inherited genesis-v05 lineage, and displays a passport of 343 files / 29 folders / 188 commits / 2026-12-16. The inspected tree has 1,191 files and 83 directories. It also loads visual assets from the old `rtynbirf/genesis-v05` repository via jsDelivr.
Disposition: confirmed defect in repository identity/status communication. Rewrite the landing page for the target GENESIS Engine; move historical v0.5 narrative into lineage/migration docs; replace manually maintained counts with generated data or remove them; bring assets into the target repository or use versioned release assets.

#### GH-14 — MEDIUM: root CODEOWNERS shadows the .github copy
Directly re-read both files:
- `/CODEOWNERS`: `* @rtynbirf`
- `/.github/CODEOWNERS`: catch-all plus `/.github/` ownership.
GitHub uses the root CODEOWNERS when multiple supported locations exist, so the .github copy is not an additive layer. Both are catch-all single-user rules and do not express subsystem accountability.
Disposition: retain one canonical file, preferably `.github/CODEOWNERS`; define path-specific ownership only where real maintainers with write access exist; add explicit self-ownership for the CODEOWNERS file; verify required code-owner review in repository rules.

#### GH-15 — HIGH: pentad can report success after failed persistence
Directly re-read `.github/workflows/pentad.yml`. It has workflow-level `contents: write`, default checkout credential persistence, an observation command ending in `|| echo`, and a push retry loop. The loop does not fail the job after all three pushes fail. Its `git pull --rebase ... || true` also suppresses rebase errors.
Disposition: make observation failure a structured state, not a swallowed success; fail non-zero when required journal persistence cannot be completed; bound and classify retries; use a dedicated write job/token; serialize journal writers; test the workflow against active branch rules. Do not grant bypass merely to make the workflow green.

#### GH-16 — HIGH: source-account audit's evidence publication is explicitly non-blocking
Directly re-read `.github/workflows/source-account-audit.yml`. The analysis steps use read APIs, but the workflow has workflow-level `contents: write` and a later step that commits/pushes a snapshot. That publication step has `continue-on-error: true`.
Disposition: split read-only audit from publication. Give the audit job read-only permissions. Give a dependent publication job only the minimum write permission, only on trusted refs/environments. If publication is part of acceptance, remove `continue-on-error`; otherwise expose a separate persistence verdict and never label the complete evidence chain as successful when persistence failed.

#### GH-17 — MEDIUM: workflow fleet has uneven guardrails
Static inventory of all 15 current workflow files:
- 13 use `contents: read`; 2 use `contents: write` (`pentad`, `source-account-audit`).
- 13 have path filters; 2 are unfiltered.
- Only 4 declare `timeout-minutes`.
- Only 1 explicitly sets `persist-credentials: false` on checkout.
- Only `source-account-audit` contains `continue-on-error: true`.
This is a metadata scan, not a complete semantic review of every workflow step.
Disposition: define a reusable workflow baseline: explicit minimal permissions at job level, checkout credential policy, timeout, concurrency policy, stable check names, bounded artifact retention, explicit failure semantics, and reviewed path-filter coverage. Keep at least one lightweight PR gate unfiltered so path-filter omissions cannot silently skip all required checks.

### GitHub governance: what is now confirmed and what remains UNKNOWN
- GitHub reports `main` as protected and lists required status contexts: `agent-pr-gate`, `selftest`, `integrity-contracts`.
- Active repository ruleset `main-stream0-gate` targets `refs/heads/main`. Its visible rules prohibit deletion and non-fast-forward updates and require those three status checks with strict up-to-date policy. It has no bypass actors; current user cannot bypass it.
- The ruleset payload itself does not include a pull-request requirement, approval count, CODEOWNERS-review requirement, or conversation-resolution rule.
- The branch-protection detail endpoint returned HTTP 403 to the connected integration. Therefore other classic branch-protection settings are UNKNOWN; do not infer they are absent.
- The exact combined effective policy must be checked by an organization/repository admin in GitHub UI or another authorized endpoint. Do not weaken existing protection to accommodate direct-push automation.

### Progress percentages — audit work only, not GENESIS product readiness
- Recursive tree and root-count inventory: 100% for the defined snapshot.
- Workflow inventory and permission/path-filter metadata scan: 100% (15/15 files).
- Deep step-level review of the two privileged write-back workflows: 100% (2/2).
- Deep step-level review of all other workflows: not complete (13/15 remain).
- Exact path-filter coverage against all source, shared helpers, tests and configuration: 0% completed as a systematic mapping.
- Disposition map for all 129 root entries: not yet completed.
- Full Python source/security review: not completed.
- Remediation in the target repository: 0% confirmed; this audit made no target-repository changes.
- GENESIS product/production readiness: NOT SCORABLE from repository counts or this hygiene audit. It requires a separate denominator of required capabilities and end-to-end accepted production outputs.

### Next audit sequence
1. Build the 129-entry root disposition map (retain / move / split / archive / generated / fixture / production artifact), with importers, workflow references, owners, provenance and migration risk.
2. Finish all 15 workflow reviews, including triggers, expressions, untrusted input handling, action pins, checkout credentials, path filters, artifact retention, and actual failure semantics.
3. Validate path-filter coverage against the complete tracked dependency graph and all test/config/shared paths.
4. Inspect the 21 open PRs for dependency chains, conflicting branches, stale bases, duplicate implementation and merge order; do not merge automatically.
5. Produce bounded remediation PRs: README and CODEOWNERS first; workflow write-path separation next; then contributor health, CI contract, packaging decision and staged layout migration.
6. Re-run checks on each PR and attach evidence. No bulk moves, history rewrite, force-push, or branch-protection weakening.

### Reference updates
- SLSA v1.2 Build requirements: https://slsa.dev/spec/v1.2/build-requirements
- NIST SP 800-204D: https://csrc.nist.gov/pubs/sp/800/204/d/final
- GitHub CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- GitHub ruleset rules: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- GitHub Actions secure use: https://docs.github.com/en/actions/reference/security/secure-use

### Measurement correction — recursive test inventory
A second exact recursive-tree count shows **141** Python files matching `test_*.py` across the whole repository: **48 at the root and 93 nested**. The earlier figure of 48 was the root-level count, not the repository-wide total. Treat 141 as the correct recursive test-file count. This correction is important for the forthcoming path-filter coverage and test ownership map.


---

## 2026-12-23 follow-up: verified root disposition map and corrections

Snapshot: target repository `genesis-engine-project/genesis`, branch `main`, recursive Git tree SHA `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`. The snapshot contains **1,191 blobs, 83 tree entries/directories, and 129 direct root entries**. These counts are snapshot-specific and must be refreshed before a migration PR.

### Root disposition map — all 129 entries

This is a **proposed disposition map, not an instruction to move files immediately**. "Candidate" means dependency/reference analysis and a migration PR are required first. Existing domain directories are retained; their contents require separate inventory.

| Root entry | Kind | Proposed disposition / guard |
|---|---|---|
| `.dom` | directory | retain: domain metadata; inspect ownership |
| `.github` | directory | retain in place pending subtree inventory |
| `.gitignore` | file | keep at root; expand safely after tracked-artifact census |
| `AAPS` | directory | retain: AAPS domain |
| `AGENTS.md` | file | keep at root (agent/repository instructions) |
| `CHANGELOG.md` | file | keep at root (repository-standard metadata) |
| `CITATION.cff` | file | keep at root (repository-standard metadata) |
| `CODEOWNERS` | file | remove only after confirming .github/CODEOWNERS canonical; current root copy is shadowed |
| `GENESIS` | directory | retain: production domain |
| `GENESIS_3_1_EVALUATION_2026-12-21.md` | file | manual semantic classification required; retain until evidence |
| `GENESIS_CONSTITUTION.md` | file | candidate: docs/governance/; preserve root link |
| `GENESIS_ENGINE_ARCHITECTURE_TARGET_v1.md` | file | candidate: docs/architecture/; preserve links |
| `INV_LEDGER.jsonl` | file | classify as config, run manifest, ledger or evidence; do not move until consumers found |
| `KNOWN_ISSUES.md` | file | candidate: docs/status/ or keep root-linked |
| `LICENSE` | file | keep at root (repository-standard metadata) |
| `README.md` | file | rewrite at root as current GENESIS Engine landing page |
| `REPO.txt` | file | preserve; classify as legacy migration source; split/archive only with provenance |
| `REPORT.md` | file | candidate: docs/status/ or docs/roadmap/; merge only after semantic comparison |
| `SECURITY.md` | file | keep at root (repository-standard metadata) |
| `SHA256SUMS.txt` | file | candidate: docs/provenance/; verify exact manifest scope and regeneration procedure |
| `TODO.md` | file | candidate: docs/status/ or docs/roadmap/; merge only after semantic comparison |
| `WORK_REPORT.md` | file | candidate: docs/status/ or docs/roadmap/; merge only after semantic comparison |
| `admitted_worker_registry_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `banner.png` | file | candidate: assets/ or docs/media/; check README/site references |
| `capability_gap_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `creative_discovery_v10.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `data` | directory | retain: data domain; classify datasets |
| `decree_verification_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `demo` | directory | retain: examples/demo domain |
| `distributed_fixtures_v09.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `distributed_v09.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `dm` | directory | retain: append-only journal domain |
| `docs` | directory | retain: documentation domain |
| `engine_v0_2.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `event_witness_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `execution_claim_ledger_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `execution_supervisor_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `fixed_point_run.json` | file | classify as config, run manifest, ledger or evidence; do not move until consumers found |
| `forge-divider.svg` | file | candidate: assets/ or docs/media/; check README/site references |
| `genesis_contracts_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `genesis_core_v09.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `genesis_loop_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `genesis_pipeline_v07.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `genesis_recovery_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `hologram.json` | file | classify as config, run manifest, ledger or evidence; do not move until consumers found |
| `independent_witness_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `integrity_criteria_registry_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `integrity_model_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `intent_runtime_v08.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `lattice.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `llm_anthropic_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `llms.txt` | file | keep at root if intentionally published; validate generated/current content |
| `media_adapters_v07.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `meta_operator.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `noo` | directory | retain: NOO domain |
| `operator_genesis_run.json` | file | classify as config, run manifest, ledger or evidence; do not move until consumers found |
| `operator_space_v06.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `pentad` | directory | retain: automation domain |
| `planner_v06.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `production` | directory | retain: production domain |
| `real_video_runtime_v08.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `reconcile.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `repo-muse.svg` | file | candidate: assets/ or docs/media/; check README/site references |
| `revo-page.svg` | file | candidate: assets/ or docs/media/; check README/site references |
| `run_operator_genesis.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `runtime_v06.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `sandbox_execution_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `sandbox_worker_adapter_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `scripts` | directory | retain: scripts; inventory entrypoints |
| `semantic_core_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `source_event_import_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `state_reconstruction_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `test_admitted_worker_registry_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_capability_gap_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_capability_registry.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_constitutional_review_register.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_creative_discovery_v10.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_decree_verification_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_distributed_v09.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_event_witness_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_execution_claim_ledger_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_execution_supervisor_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_final_artifact_gate_v07.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_genesis_contracts_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_genesis_core_media_v09.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_genesis_core_v09.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_genesis_loop_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_genesis_pipeline_v07.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_genesis_recovery_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_identifier_ledger.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_independent_witness_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_integrity_criteria_registry_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_integrity_law_document.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_integrity_model_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_intent_runtime_v08.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_mcr_counterexample_register.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_mcr_v030.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_media_adapters_v07.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_media_runtime_bridge_v07.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_one_run_real_media_v07.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_planner_v06.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_real_video_runtime_v08.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_refresh_review_package_digests.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_review_package_manifest.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_runtime_v06.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_sandbox_execution_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_sandbox_worker_adapter_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_semantic_core_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_source_account_audit.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_source_baseline_validator.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_source_capability_discovery.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_source_capability_evidence.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_source_overlap_audit.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_state_reconstruction_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_stream0_closeout_status.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_v05.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_v06.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_visual_qa_v09.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_worker_admission_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `test_worker_evolution_v01.py` | file | candidate: tests/; first preserve discovery and workflow references |
| `tools` | directory | retain: engineering tools |
| `validate_capability_registry.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `validate_source_baseline.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `validate_source_capability_evidence.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `visual_qa_v09.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `witness_v05.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `worker_admission_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `worker_evolution_v01.py` | file | candidate: src/genesis/ or tools/ by responsibility; build import graph before move |
| `ДОРОЖНАЯ-КАРТА.md` | file | candidate: docs/status/ or docs/roadmap/; merge only after semantic comparison |

### GH-18 — HIGH: README is materially stale
Directly re-read the first 100 lines of root `README.md`. It presents "GENESIS v0.5", uses image assets from `rtynbirf/genesis-v05`, and reports a 343-file / 29-folder passport dated 2026-12-16. The current target main tree is 1,191 files / 83 directories. Its feature descriptions also describe some v0.6–v0.9 capabilities as implemented while the same README explicitly notes limitations later in the document.
Disposition: replace the landing page with a current GENESIS Engine description, verified architecture map, reproducible setup/test commands, capability maturity labels (implemented/tested/experimental/planned), known limitations, production proof links and governance links. Retain historical v0.5 material as a clearly labelled history section or archived document; do not silently erase lineage.

### GH-19 — HIGH: CODEOWNERS precedence was previously stated incorrectly
GitHub's documented search order is `.github/CODEOWNERS`, then root `CODEOWNERS`, then `docs/CODEOWNERS`. Therefore the current effective file is `.github/CODEOWNERS`; the root `CODEOWNERS` is shadowed, not preferred. Both files currently assign `@rtynbirf`, while the effective file includes `/.github/ @rtynbirf`. The previous report wording that the root file takes precedence is corrected here.
Disposition: keep one canonical `.github/CODEOWNERS`; add meaningful path ownership only for actual write-authorized maintainers; explicitly own the CODEOWNERS file; verify required code-owner approval separately in the ruleset/branch-protection configuration. Remove the shadowed root copy only in a dedicated PR after checking links and branch-specific expectations.

### GH-20 — HIGH: source-account audit is not read-only end-to-end
The workflow name and first three audit steps suggest read-only collection, but the same job has `contents: write`, creates a dated snapshot, commits, rebases and pushes. The publication step has `continue-on-error: true`. This is a confirmed mismatch between the workflow's stated purpose and actual behavior.
Disposition: separate a read-only audit job from a dependent publication job. Make publication success/failure a distinct required evidence field. If publication is mandatory for the audit to be accepted, publication failure must fail the acceptance gate. Never mark the audit fully successful when its evidence snapshot was not preserved.

### GH-21 — HIGH: pentad can suppress recovery and persistence failures
The current workflow uses `git pull --rebase ... || true`; after three failed pushes the loop can finish without a final non-zero failure. The observation command also converts errors to a successful shell continuation using `|| echo`.
Disposition: classify observation failure explicitly; propagate rebase/push exhaustion as failure when durable journal persistence is required; make retries bounded and idempotent; serialize writers; verify branch rules without bypass. Keep transient observation failure separate from persistence failure in the run verdict.

### GH-22 — MEDIUM: repository metadata is inconsistent with current inventory
Root `.gitignore` contains only `__pycache__/` and `*_run.txt`. It does not yet document a complete safe policy for Python environments, build outputs, caches, IDE files, local secrets and generated media. However, a broad ignore template would risk hiding real production artifacts.
Disposition: first classify tracked/generated/temporary/secret-bearing paths; then add narrow patterns with explicit allowlists for fixtures and production evidence. Add a CI check that rejects accidentally tracked secrets and unexpected generated files.

### Root inventory migration rules
- No bulk relocation until a tracked-file reference/import/workflow/documentation graph exists.
- Root Python modules are candidates for `src/genesis/` or `tools/`; root `test_*.py` are candidates for `tests/`. These are not safe moves until import semantics, unittest/pytest discovery, workflow paths and external scripts are tested.
- Preserve repository-standard metadata at root: README, LICENSE, SECURITY.md, CITATION.cff, CHANGELOG, CONTRIBUTING and CODE_OF_CONDUCT when added.
- Preserve `REPO.txt` as source evidence until its history, purpose and consumers are established. Its content begins with an older migration-plan narrative and contains subjective "keep/transform/kill" advice; that text is not an authoritative deletion policy.
- Keep production manifests, run records, ledgers and evidence distinguishable from examples and test fixtures. Never mix generated evidence into source-code packages merely to achieve a tidy tree.

### Revised progress — audit work only
- Root tree census: 129/129 entries identified (100% inventory); semantic/dependency validation for each proposed move remains incomplete.
- README mismatch: confirmed; remediation not yet applied.
- CODEOWNERS precedence: verified and prior wording corrected.
- Privileged workflow logic: source-account-audit and pentad step-level findings confirmed.
- Other workflow semantic review: incomplete; metadata scan does not equal full audit.
- Target-repository remediation: 0% confirmed. This report-only update does not modify target `main`.

---

## 2026-12-23 follow-up 2 — full workflow census and live PR topology

### Evidence snapshot
Target: genesis-engine-project/genesis, default branch main. GitHub API read at 2026-12-23 22:54 +03.
- 15/15 workflow files present in .github/workflows; all 15 definitions were fetched and statically reviewed in this pass.
- 21 open pull requests; current list includes PRs #28–#52 (with gaps in numbering). This supersedes older session counts such as 19.
- The previous root census (1,191 blobs / 83 directories / 129 root entries) remains a dated snapshot and must not be presented as a live invariant.

### Workflow findings — confirmed from current main

**WF-01 — HIGH: source-account audit still mixes read-only collection with write authority.**
source-account-audit.yml declares contents: write for the whole job, then combines source reads, snapshot construction and a commit/rebase/push in one job. The snapshot preservation step still has continue-on-error: true. It is not end-to-end read-only and can succeed despite failure to persist the evidence snapshot.
Recommended design: read-only audit job with contents: read; upload immutable artifact with if-no-files-found: error; separate publication job with narrowly scoped contents: write, dependent on successful audit, and explicit publication result required for final evidence acceptance.

**WF-02 — HIGH: pentad suppresses persistence/recovery failures.**
pentad.yml still has git pull --rebase ... || true; the push retry loop has no final explicit failure after exhausting attempts; observation errors are converted to a successful shell continuation using || echo.
Recommended design: distinguish observation-unavailable from journal-persistence-failed; use bounded retries with explicit final non-zero exit; serialize writers; verify resulting commit and journal state after push.

**WF-03 — MEDIUM: asymmetric path filters in AAPS GENESIS integration.**
aaps-genesis-integration.yml includes AAPS/integrations/commons-requirements.txt in push.paths but omits it from pull_request.paths. A PR changing only this dependency file can skip the corresponding PR validation.
Recommended fix: make push and pull_request path sets intentionally identical, or document and test a deliberate difference. Add a path-filter coverage test.

**WF-04 — MEDIUM: broad push trigger but narrow PR trigger in legacy watch workflow.**
genesis-v05-watch.yml runs on every push (empty push filter) while its pull_request trigger watches a hand-maintained subset of files. This is inconsistent and can leave PRs untested for files that trigger the workflow after merge. The workflow name preserves a v0.5 label despite containing v0.9/v0.10 tests and media runtime checks.
Recommended fix: define one canonical changed-path set or use an always-on lightweight PR gate plus explicit domain gates; rename only after checking required status-check names and branch protection.

**WF-05 — MEDIUM: release readiness and CI integrity are conflated in production validation.**
apo-chemu-production-validation.yml deliberately treats validator exit status 1 as expected work-in-progress when it finds no configuration violations, while status 2 is fatal. This may be a valid development policy, but a green workflow must not be misread as production acceptance.
Recommended fix: publish two explicit outputs: validation_integrity=PASS|FAIL and production_readiness=PASS|HOLD|BLOCKED; require release authorization to depend on the latter, not just job success.

**WF-06 — POSITIVE CONTROL: most inspected workflows use read-only contents: read and full-length SHA pins.**
The current 15-workflow set contains many read-only domain validators and uses 40-character action commit references in the inspected definitions. Preserve this pattern. Remaining checks: validate every SHA belongs to the intended upstream action repository, audit all uses including reusable workflows, and assess lockfile adoption/policy compatibility.

**WF-07 — MEDIUM: path filters are numerous and hand-maintained.**
Multiple specialized workflows maintain independent path lists. This creates drift risk: a changed shared module may not trigger every dependent contract.
Recommended feature: machine-readable workflow-to-source/test ownership manifest plus a test that verifies intended workflows are selected for each declared dependency path. Keep a small always-on PR gate that cannot be skipped by path filters.

### PR topology — live observation
There are 21 open PRs, not 19. Their base branches show that the set is not a flat queue: examples include #40 based on agent/retry-effect-reconciliation-v01, #42 based on agent/retry-safety-default-deny-v01, #50 based on agent/retry-continuation-v01, #51 based on agent/dag-retry-runtime-v01, and #52 based on agent/process-kill-restore-drill-v01. This is a dependency chain and must be integrated topologically, not by PR number or creation time.

Six PRs were inspected at diff level in this pass:
- #41 full tracked-Python dependency graph: its workflow diff shows GITHUB_TOKEN: \${{ github.token }} (a backslash before the expression opener). This risks passing a literal string rather than expanding the Actions expression, causing authenticated API access to fail or silently degrade. Confirm against the exact committed workflow and run log before merge. Treat as a review blocker until resolved.
- #49 real episode-engine preflight: adds an input-check option and pinned media Python dependencies; this is not proof that a real production episode was rendered.
- #48 capability passport acceptance pre-gate: useful completeness control, but it explicitly does not prove supplied evidence is truthful or authorize execution.
- #50/#51/#52 form a continuation → DAG bridge → process-kill recovery → runtime resume chain. Test them as one integration sequence after base dependencies are available; do not merge child branches against stale base SHAs.
- The PR API reported the inspected PRs as mergeable at fetch time; mergeable does not mean approved, CI-passing, semantically correct or production-accepted.

A full semantic review of all 21 PR diffs, reviews, checks and cross-branch dependency graphs remains open. This pass is a focused sample, not a declaration that all PRs were approved.

### Revised audit progress — distinct denominators
| Audit dimension | Verified in this pass | Remaining |
|---|---:|---|
| Workflow file inventory | 15/15 (100%) | Refresh when tree changes |
| Static content review of workflow definitions | 15/15 (100%) | Runtime run-log and adversarial trigger tests |
| High-risk workflow deep review | 2/2 (100% of selected high-risk pair) | Verify fixes via PR and runs |
| Path-filter consistency | 1 confirmed omission + 1 asymmetry | Automated coverage across all workflows |
| Open PR inventory | 21/21 (100% listing) | Full diff/review/check analysis |
| PR diff deep review | 6/21 (28.6%) | 15 PRs remain |
| PR dependency topology | Selected chain relationships observed | Full graph and topological integration plan |
| Remediation in target main | 0% | All proposed fixes still require PRs |

These percentages describe audit coverage only. They are not a GENESIS product-completion score and must not be averaged into one headline percentage.

### New feature proposals
1. Workflow Contract Registry — machine-readable mapping of source paths → required checks → owning domain → expected evidence.
2. CI Truth Split — separate code-validation success, evidence-publication success, production readiness and release authorization.
3. PR Dependency Graph — explicit depends-on metadata and topological merge readiness; detect stale stacked bases automatically.
4. Action Supply-Chain Lock — use GitHub workflow dependency lockfiles where supported, otherwise full SHA pins plus repository-origin verification.
5. Trigger Mutation Tests — verify each important changed file selects the required workflow on both push and pull_request.
6. Evidence Retention Contract — every accepted audit states artifact URI, digest, retention, publication result and independent verification result.

### Reference orientation, not authority
These recommendations use GitHub's current repository, pull-request, workflow-syntax and secure-use documentation as an engineering baseline, not as an ideal or mandatory architecture. The project may choose another mechanism if it demonstrates equivalent or better outcomes:
- https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests
- https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- https://docs.github.com/en/actions/reference/security/secure-use

### Integrity statement
No target-repository workflow, source file, branch protection rule, PR or main branch was modified in this follow-up. Only this audit report branch is updated. Findings are observations from current fetched files and PR metadata; anything requiring a run log, organization setting, or live ruleset read remains UNKNOWN until directly inspected.

---

## 2026-12-23 follow-up II — complete workflow census, path-filter defects, PR topology

### Evidence snapshot
Target: `genesis-engine-project/genesis`, `main`, recursive tree SHA `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`.
All 15 workflow files under `.github/workflows/` were fetched and inspected. All 21 currently open PRs were enumerated from GitHub's open-PR endpoint. This is a source-level audit; no workflow run was launched and no runtime behavior is inferred beyond the source.

### GH-23 — HIGH: two PR path filters omit files covered by push filters
1. `aaps-genesis-integration.yml`: `push.paths` includes `AAPS/integrations/commons_taskgraph_adapter.py` and `AAPS/integrations/commons-requirements.txt`, but `pull_request.paths` omits both. A PR changing only either file can skip this integration contract.
2. `aaps-cycle-registry.yml`: `push.paths` includes `AAPS/architecture/cycle_artifact_coverage.v0.1.0.json`, but `pull_request.paths` omits it. A PR changing only the coverage specification can skip its validation.
Fix: define a single shared path list per workflow (or add an automated parity test) and require push/PR coverage sets to match unless an explicit documented reason says otherwise. Add a regression test that mutates each listed path independently and asserts the intended workflow is scheduled.

### GH-24 — MEDIUM: no explicit job timeout in 11 of 15 workflows
Explicit `timeout-minutes` exists only in `source-account-audit.yml`, `full-cycle-1585-validation.yml`, `genesis-v05-watch.yml`, and `source-account-audit.yml` (source audit has 30). The source census confirms the actual set with timeout is: `source-account-audit.yml`, `full-cycle-1585-validation.yml`, and `genesis-v05-watch.yml` — **3/15**, not 4/15. Eleven workflows have no explicit timeout. (The first sentence above is superseded by this corrected count.)
Fix: set explicit, evidence-based job timeouts for every workflow. Separate expected long media/production validations from quick contract jobs; avoid a single excessive timeout for all.

### GH-25 — MEDIUM: concurrency policy is inconsistent
Concurrency is explicitly configured in 6/15 workflows: `full-cycle-1585-validation.yml`, `genesis-v05-watch.yml`, `production-cycle-212.yml`, `source-account-audit.yml`, `stream0-closeout.yml`, plus one? Recount from fetched source: these are **5/15**. The other ten have no explicit concurrency group.
Fix: decide per workflow whether runs are independent, replaceable, or mutually exclusive. Use cancellation for obsolete read-only PR checks where safe; never cancel a writer or durable production operation midway without a recovery contract. Use resource-specific group keys, not a global lock.

### GH-26 — MEDIUM: v0.5-named workflow remains active in current CI
`genesis-v05-watch.yml` runs tests and checks against legacy v0.5-era root modules, with scheduled execution and broad path filters. It may be intentional compatibility surveillance, but its name and root-level file paths can mislead contributors about the supported current product.
Fix: classify it explicitly as legacy compatibility monitoring, document its owner and sunset/retention condition, or migrate its tests into a clearly named compatibility suite. Do not remove it until its unique coverage is mapped.

### GH-27 — MEDIUM: workflow portfolio lacks a uniform execution contract
The 15 workflows use a mixture of Python 3.11 and 3.12, some use explicit timeouts/concurrency and others do not, and domain path filters are maintained independently. Action references observed in the workflows are pinned to 40-character commit SHAs; this is a positive control, not a defect.
Fix: create a small shared policy/checker that validates: explicit minimal permissions, immutable action refs, explicit timeout, concurrency intent, trigger/path parity, and required status-check names. Keep domain test commands independent; do not force all subsystems into one monolithic workflow.

### 15-workflow census (source-level)
| Workflow | Token permissions | Path filter | Timeout | Concurrency | Review note |
|---|---|---:|---:|---:|---|
| aaps-commons-integration.yml | contents:read | yes | no | no | narrow contract; add timeout/concurrency policy |
| aaps-cycle-registry.yml | contents:read | yes | no | no | GH-23: coverage JSON absent from PR paths |
| aaps-genesis-integration.yml | contents:read | yes | no | no | GH-23: adapter and requirements absent from PR paths |
| aaps-singulyar-integration.yml | contents:read | yes | no | no | narrow contract; add timeout |
| aaps-source-drift.yml | contents:read | yes | no | no | drift contract; add timeout |
| apo-chemu-agent-pr-gate.yml | contents:read | no | no | no | all PRs trigger; base-branch checker design is useful; add timeout |
| apo-chemu-production-validation.yml | contents:read | yes | no | no | inspect shell verdict aggregation and test working directory in next pass |
| full-cycle-1585-validation.yml | contents:read | yes | yes | yes | bounded validation; explicit non-cancel policy |
| genesis-v05-watch.yml | contents:read | yes | yes | yes | legacy naming/coverage scope requires decision |
| integrity-contracts.yml | contents:read | yes | no | no | contract gate; add timeout |
| invariant-witness.yml | contents:read | no | no | no | manual witness artifact only; does not itself persist to repository |
| pentad.yml | contents:write | paths-ignore | no | no | GH-21; intentional writer needs serialization and explicit failure semantics |
| production-cycle-212.yml | contents:read | yes | no | yes | useful concurrency control; add timeout |
| source-account-audit.yml | contents:write + read scopes | yes | yes (30) | yes | GH-20; split read and publish jobs; continue-on-error hides evidence preservation failure |
| stream0-closeout.yml | contents:read | yes | no | yes | add timeout |

Note: 15/15 observed workflow action references use immutable 40-hex commit SHAs where `uses:` is present. This does not establish that the SHAs are approved, current, or safe; dependency update/review remains necessary. The census shows explicit `contents:write` in exactly two workflows: pentad and source-account-audit.

### GH-28 — HIGH: open PR stack is deep and mixes independent work with chained work
There are 21 open PRs. Several are intentionally stacked, not independently mergeable:
- #42 -> base branch from #40; #38 -> base branch from #35; #45 -> base branch from #43; #51 -> base branch from #50; #52 -> base branch from #51.
- Retry/recovery/fencing work is split across #35, #38, #40, #42, #43, #44, #45, #46, #50, #51, #52, and #28. The titles indicate overlapping runtime semantics and test claims. Treating them as 12 unrelated merge candidates risks duplicate contracts or inconsistent intermediate states.
- Other main-based work includes #39 source provenance, #41 Python dependency graph, #36 temporal integrity, #37 episode registry, #47 process identity guard, #48 capability passport gate, #49 production preflight, and #30 migration census evidence.
Disposition: maintain a PR dependency DAG with one canonical contract per capability. Review base/head ancestry, changed-file overlap, tests, and current-main compatibility before merge. Merge stack roots first; rebase dependent PRs only after parent integration. Do not merge a PR merely because its own branch CI is green if its base is an unmerged feature branch.

### PR inventory (all open at snapshot)
| PR | Topic | Base | Draft |
|---:|---|---|---:|
| #52 | Resume DAG Runtime after witnessed supervised continuation | agent/process-kill-restore-drill-v01 | yes |
| #51 | Prove retry continuation across real OS process termination | agent/dag-retry-runtime-v01 | yes |
| #50 | Bind supervised retry continuation to DAG execution and artifact publication | agent/retry-continuation-v01 | yes |
| #49 | Real episode-engine preflight before production mutations | main | yes |
| #48 | Fail-closed capability passport acceptance pre-gate | main | no |
| #47 | Reject ambiguous process identities in loop contracts | main | no |
| #46 | Durable multi-host fencing with fail-closed epochs | main | yes |
| #45 | Fence process journal creation against concurrent dispatch | agent/os-process-supervisor-v01 | yes |
| #44 | Prove fail-closed recovery after hard OS-process termination | main | no |
| #43 | Durable POSIX worker process supervision | main | yes |
| #42 | Supervised one-shot retry continuation | agent/retry-safety-default-deny-v01 | no |
| #41 | Full tracked-Python source dependency graph | main | no |
| #40 | Default-deny runtime retries without explicit worker safety | agent/retry-effect-reconciliation-v01 | no |
| #39 | Immutable source commit and capability blob provenance | main | no |
| #38 | Durable side-effect intent and reconciliation ledger | agent/retry-fencing-v01 | no |
| #37 | Dynamic episode registry validation on current main | main | no |
| #36 | Event-time temporal integrity and immutable review receipts | main | no |
| #35 | Durable single-use retry fencing | main | no |
| #32 | Bind evolved runtime workers to independently tested source bytes | main | no |
| #30 | G0 census evidence 92/92 + session green-light log | main | no |
| #28 | Durable OS-process supervision and crash-safe recovery classification | main | yes |

### Revised verified progress (audit work, not engine maturity)
- 15/15 workflow files fetched and source-level reviewed: **100% inventory/review pass**; runtime log verification and path-trigger experiments remain pending.
- 21/21 open PRs enumerated: **100% open-PR inventory**; full diff/test/check review remains pending.
- Two concrete path-filter omissions confirmed (GH-23).
- 2/15 workflows have contents:write; both need explicit writer threat model, least-privilege review and failure semantics.
- 3/15 workflows define explicit timeouts.
- 5/15 workflows define explicit concurrency groups.
- 2/15 workflows have identified source-level failure-suppression patterns (pentad and source-account-audit).
- Target `main` changes in this audit: **0**.

### Next tests required before claiming CI correctness
1. Run a synthetic PR changing only each of the three omitted path entries and verify the corresponding workflow is scheduled.
2. Validate every required status check against branch protection/rulesets; a skipped workflow must not leave a required check permanently pending or accidentally satisfy acceptance.
3. Exercise pentad network failure, rebase conflict, rejected push, and empty commit paths; assert exact non-zero/UNKNOWN semantics.
4. Force source snapshot publication failure and verify the audit verdict is not PASS when durable evidence is required.
5. Review #41 dependency graph coverage against all tracked Python files and imports; compare it to a fresh generated graph from main.
6. For the retry stack, test the full ancestry and merged-parent sequence on a disposable branch before any merge to main.

### Sources and practice orientation
- GitHub Actions secure use: https://docs.github.com/en/actions/reference/security/secure-use
- Workflow syntax and job-level permissions: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- Repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- PR templates, code owners, protected branches, rulesets: https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests

These references are a comparison baseline only. They are not a mandatory GENESIS architecture or a substitute for project-specific evidence.
