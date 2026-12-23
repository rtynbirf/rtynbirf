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
