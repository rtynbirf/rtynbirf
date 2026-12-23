# GENESIS — repository-wide structure, governance and CI audit (pass 3)
Date: 2026-12-23
Repository: https://github.com/genesis-engine-project/genesis
Inspected main commit: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b
Default branch: main
Scope: read-only metadata, full recursive tree, ruleset, branch inventory, workflow sources, key documentation and recent main CI runs. No target-repository writes.

## Executive summary
The repository is substantially larger and more active than the README identity suggests. The recursive tree for this main commit contains 1,274 tree entries: 1,191 files and 83 directories. File types include 283 Python files, 487 Markdown files, 240 JSON files, 15 workflow YAML files, 88 WAV files and 10 MP4 files. A heuristic filename count found 141 test-like files; this is not a test execution count.

Tracked media and image binaries total 135 files and 311,700,784 bytes (~297.2 MiB). Several MP4 masters/animatics are 10–40 MB and many WAV mixes/stems are ~12.48 MB. No GitHub Releases were returned by the releases API (zero published releases at inspection).

Latest main commit is 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b (2026-12-23T05:30:41Z). Three workflows ran on that exact SHA and all completed successfully:
- GENESIS integrity contracts — success (run 51256859424)
- pentad — success (run 51256859413)
- genesis-v05-watch — success (run 51256859411)
This is positive evidence for those three workflows on this SHA, not proof that every module, integration, or production workload is covered.

## 1. GOV-01 — main ruleset does not require pull requests or review
Active ruleset main-stream0-gate (ID 30273547) targets only refs/heads/main. Its configured rules are:
- block non-fast-forward updates;
- block branch deletion;
- require status checks agent-pr-gate, selftest, integrity-contracts;
- require strict/up-to-date checks.

The ruleset does NOT include a rule requiring pull requests, any approving review, code-owner approval, conversation resolution, signed commits, linear history, merge queue, or deployment success. It also has no bypass actors and the current integration reports current_user_can_bypass: never.

Consequence: automated status gates exist, but this active ruleset does not enforce review. CODEOWNERS ownership alone does not force approval. Confirm whether another branch-protection rule exists: GET /branches/main/protection returned 403 Resource not accessible by integration, so legacy branch-protection settings are UNKNOWN, not absent.

Recommendation:
1. Add Require a pull request before merging to main.
2. Require at least one approval from someone other than the latest pusher; dismiss stale approvals after new commits.
3. Enable Require review from Code Owners for sensitive paths and protect .github/CODEOWNERS.
4. Require conversation resolution.
5. Consider signed commits and linear history; choose squash/rebase policy deliberately.
6. Keep required checks strict and bind each check to its expected GitHub App where supported.
7. Do not claim review enforcement until effective settings are read back and tested.

## 2. GOV-02 — 50 of 51 listed branches are not marked protected
The branches API returned 51 branches: main is the only one with protected=true; 50 others are unprotected. Most are agent work branches, plus dependabot, audit and governance branches.

This is not automatically a vulnerability: short-lived feature branches are often intentionally unprotected. It is a branch lifecycle/governance issue because the inventory contains many similarly named and versioned branches, including duplicate/fix-tip variants and old session/audit work.

Recommendation:
- classify branches as active PR head, stacked dependency, bot, release, audit snapshot, stale/unreferenced;
- retain active PR heads and parent branches;
- delete only branches proven merged/closed and no longer needed, after checking references;
- use branch naming conventions and automatic deletion of head branches after merge;
- protect release/stabilization branches if introduced.
Do not bulk-delete branches based on age or name alone.

## 3. DOC-01 — README is materially stale and misidentifies the repository
Current README still brands the project as GENESIS v0.5 and embeds assets from rtynbirf/genesis-v05. Its repository passport claims:
- 343 files;
- 29 folders;
- 188 commits;
- updated 2026-12-16;
- 1 release.

The inspected main tree contains 1,191 files and 83 directories. The Releases API returned an empty list. The README summary is materially stale for the current repository. It also leads with inherited v0.5 framing even though GENESIS_ENGINE_ARCHITECTURE_TARGET_v1.md defines the intended Universal Result-Generation Engine and says the “А ПОЧЕМУ?” series is a proving workload, not the definition or limit of the engine.

Recommendation:
- replace inherited v0.5 hero/title and external image links with canonical assets hosted in this repository;
- introduce current repository identity and clear project status;
- explain engine vs proving workload vs inherited/legacy subsystems;
- generate counts from the exact default-branch tree in CI, never hand-maintain them;
- show commit SHA and generated timestamp for metrics;
- distinguish implemented, tested, independently verified, production-enabled, paused and target-only capabilities.

## 4. ID-01 — CITATION.cff points to the legacy project
CITATION.cff currently says title genesis-v05, abstract GENESIS v0.5, version 0.5.0, and repository-code https://github.com/rtynbirf/genesis-v05, with release date 2026-11-28.

This is inconsistent with the actual repository genesis-engine-project/genesis and its current architecture baseline. Update citation metadata to the canonical project identity and actual version/release state. Do not invent a release version/date if there is no formal release.

## 5. SEC-01 — SECURITY.md contains inherited and possibly obsolete policy statements
SECURITY.md names genesis-v05, a single owner, a private vulnerability reporting channel and an incident acknowledgement target of 24 hours, then asserts specific properties of witness_v05.py, the legacy ledger and CI artifacts. This does not read as a general security policy for the whole current repository.

Recommendation:
- publish supported-version and vulnerability-reporting instructions with an actually monitored contact/channel;
- define acknowledgement, triage, remediation and disclosure targets as commitments maintainers can meet;
- describe scope across engine, adapters, media pipeline, workflows and data/artifacts;
- document supported versions and security update policy;
- move implementation-specific security assertions into component assurance documents and test them;
- avoid claiming no secrets in logs/artifacts by construction without automated secret scanning and artifact inspection.

## 6. CI-01 — path-filtered workflows leave parts of the codebase without an evident PR test gate
15 workflow files are present. Thirteen use path filters; two do not. integrity-contracts.yml is path-filtered and is itself a required check in the main ruleset. genesis-v05-watch.yml also has a limited pull_request path list. Several domain workflows are scoped to AAPS or particular production subtrees.

The always-triggered apo-chemu-agent-pr-gate.yml has a selftest job that tests the PR-gate/documentation validators. Its agent-pr-gate job runs only for PRs whose head branch starts with agent/ or review/. It is a contribution-policy gate, not a universal test suite for all changed Python modules.

Consequences:
- a PR changing an unrelated module may not run that module's tests;
- a path-filtered required check can be skipped when its paths do not match; GitHub treats skipped required checks as successful for merge purposes, so it must not be interpreted as a full test pass;
- genesis-v05-watch is not a full-repository test matrix despite its broad name.

Recommendation:
1. Add an always-triggered pr-validation workflow that computes changed components and runs relevant test suites, or a full baseline suite until reliable impact analysis exists.
2. Have it always emit one stable required check, even when it determines no component-specific tests are applicable.
3. Keep path-filtered specialist workflows as additional evidence, not the sole required test gate.
4. Add coverage mapping from source modules to tests and workflow jobs.
5. Add a periodic full-suite run independent of path filters.
6. Include workflow YAML and reusable action changes in relevant security and syntax checks.

## 7. SUPPLY-01 — significant binary assets are stored directly in Git history
The current tree contains 135 media/image binaries totaling 311,700,784 bytes (~297.2 MiB), including 10 MP4 files and 88 WAV files. Several assets are between 10 and 40 MB. The current .gitignore only contains __pycache__/ and *_run.txt, so it does not define common local build/cache/secret exclusions.

This does not prove a Git performance incident, but it increases clone/fetch cost and makes historical changes to large media expensive. It also mixes engine source history with production media payloads.

Recommendation:
- classify assets as source, editable project, intermediate, preview, accepted master, and release deliverable;
- retain small reproducibility fixtures in Git;
- evaluate Git LFS for versioned large binaries or external immutable object storage/release assets for large deliverables;
- store a manifest with content SHA-256, size, format, provenance, rights/license, producer, acceptance status and object URI;
- add CI verification that every referenced artifact exists and its digest matches;
- before migration, measure Git history size and clone cost, preserve provenance and validate every pointer;
- expand .gitignore for virtualenvs, caches, coverage, build outputs, local env files and temporary media, without ignoring intended production assets.

## 8. Positive findings and existing strengths
- Repository is public, not archived, and the connected GitHub integration reports admin/maintain/push permissions.
- An active ruleset exists for main; strict required status checks are enabled.
- All 15 workflow files inspected use explicit permissions blocks.
- Third-party Actions observed in workflows are pinned to full commit SHAs.
- .github/dependabot.yml enables weekly GitHub Actions updates, with explicit major-version holds for selected actions.
- The target architecture document is unusually clear about system boundaries, evidence requirements, non-goals and a staged implementation sequence.
- Latest main SHA has three successful workflow runs (integrity contracts, pentad, genesis-v05-watch).
- The repository contains substantial migration and architecture records, capability registries, threat model, dependency graph and provenance documentation; reconcile these with actual implementation rather than duplicating them.

## 9. GitHub organization plan — prioritized
P0:
1. Verify effective main protections (legacy branch-protection read unavailable to this integration); add PR + approval + code-owner + conversation rules if absent.
2. Add always-running PR validation with stable required check and component-aware test selection.
3. Replace README repository identity/counts and fix CITATION.cff.
4. Rewrite SECURITY.md for current scope and actual reporting process.
P1:
5. Classify 50 unprotected branches and remove only verified obsolete branches.
6. Establish binary asset policy and artifact manifest; measure history before LFS/object-storage migration.
7. Add CONTRIBUTING.md, CODE_OF_CONDUCT.md, issue forms, PR template, support policy and maintainer responsibilities.
8. Add CodeQL/code scanning, dependency review, secret scanning and push protection where available; verify alert coverage and permissions.
9. Add supported Python/platform matrix, canonical developer tooling config (pyproject.toml or equivalent), formatter, linter, type checks and reproducible test command.
P2:
10. Establish release tags, release notes, signed/provenance-attested artifacts, SBOM, checksums and retention policy.
11. Generate a capability-to-test-to-CI-to-evidence traceability report.
12. Migrate directory structure only after dependency and artifact provenance maps are complete.

## 10. Updated measured coverage
- Recursive main tree inspected: 1,274 entries, complete (truncated=false).
- File inventory: 1,191/1,191 = 100% for inspected main SHA.
- Workflow inventory: 15/15 = 100% of workflow YAML files.
- Workflow source review: 15/15 = 100% at structural level; not an exhaustive semantic audit of every command/action.
- Branch inventory: 51/51 = 100% of branches returned in API request.
- Active ruleset: 1/1 returned ruleset inspected.
- Latest main CI runs: 3/3 workflows associated with exact current main SHA inspected; all success.
- Full application execution/test suite: NOT RUN by this audit.
- Security scan, SAST, dependency vulnerability scan: NOT RUN by this audit.
- Legacy branch protection endpoint: UNKNOWN (403).
- Release API: 0 releases returned.
- Target repository modifications: 0.

Percentages above are audit coverage for explicitly enumerated objects, not GENESIS product completion.

## 11. Revised next work sequence
1. Establish canonical architecture inventory and capability register against the actual tree.
2. Map all 283 Python files to tests, workflow jobs, entrypoints, imports and runtime boundaries.
3. Map all 240 JSON files to schemas/validators/owners and identify generated vs canonical records.
4. Map all 487 Markdown files to authoritative, historical, duplicated, stale and generated documentation.
5. Trace production artifacts and binary assets to manifest, provenance, rights and acceptance.
6. Analyze all open PR diffs and branch ancestry, then prepare a safe stacked merge plan.
7. Build the capability acceptance matrix and only then calculate weighted product completion.
8. Prepare repository cleanup as small PRs, never mass-delete or relocate before dependency evidence.

## Source evidence
- Main tree: https://api.github.com/repos/genesis-engine-project/genesis/git/trees/6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b?recursive=1
- Ruleset: https://github.com/genesis-engine-project/genesis/rules/30273547
- README: https://github.com/genesis-engine-project/genesis/blob/main/README.md
- CITATION: https://github.com/genesis-engine-project/genesis/blob/main/CITATION.cff
- SECURITY: https://github.com/genesis-engine-project/genesis/blob/main/SECURITY.md
- Workflows: https://github.com/genesis-engine-project/genesis/tree/main/.github/workflows
- Latest main CI: https://github.com/genesis-engine-project/genesis/actions
- GitHub protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- GitHub rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- GitHub CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- GitHub standardizing PRs: https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests


---

# Addendum — pass 4: open engineering work, code-level review and evidence status
Inspection date: 2026-12-23. This addendum is additive; it does not overwrite the previous findings.

## A. Open PR inventory — 21 open pull requests
A fresh GitHub search returned 21 open PRs in genesis-engine-project/genesis. Eight are Draft; thirteen are not Draft. None of these 21 is merged at the time of this snapshot. “Not Draft” is not equivalent to approved, green, or merge-ready.

Current PR workstreams:
- Retry and side-effect safety: #40, #42, #35, #38, #50, #52, #51, #46.
- Process lifecycle and crash recovery: #43, #44, #45, #28.
- Migration evidence and source inventory: #48, #39, #41, #30.
- Contract and temporal integrity: #47, #36.
- Production preflight and episode registry: #49, #37.
- Worker source binding: #32.

Selected links:
- https://github.com/genesis-engine-project/genesis/pull/40
- https://github.com/genesis-engine-project/genesis/pull/47
- https://github.com/genesis-engine-project/genesis/pull/48
- https://github.com/genesis-engine-project/genesis/pull/41
- https://github.com/genesis-engine-project/genesis/pull/51
- https://github.com/genesis-engine-project/genesis/pull/46
- https://github.com/genesis-engine-project/genesis/pull/49

## B. Code-level findings from sampled diffs

### RETRY-01 — retry policy needs independent idempotency evidence
PR #40 changes Runtime v0.6 default max_retries from 1 to 0 and requires explicit worker retry_safe=True before any retry. It adds a regression test showing a generic worker that may have an ambiguous external effect is invoked once even when max_retries=3 is supplied.

Positive: default-deny is safer and the regression test targets the right failure mode.
Remaining risk: a boolean worker attribute is a declaration, not independent proof of provider idempotency. The PR description correctly acknowledges this. Keep side-effecting workers behind downstream idempotency keys, durable effect intent, reconciliation and independent read-back. Do not advertise exactly-once semantics.

### CONTRACT-01 — duplicate process IDs could overwrite catalog entries
PR #47 adds contract validation before execution and explicitly rejects duplicate process IDs, duplicate required outputs, malformed input/output lists, unknown dependencies, self-dependencies and missing output checks. A regression test proves the supplied contract is rejected before the LLM callback runs.

This is a concrete correctness defect, not merely a style concern. Keep this validator at the trust boundary and add property-based/fuzz tests for malformed nested contracts and dependency cycles.

### MIGRATION-01 — capability passport separates completeness from admission
PR #48 adds a fail-closed completeness gate. A complete passport can reach READY_FOR_INDEPENDENT_ACCEPTANCE, but the code deliberately does not grant admission. It includes source identity, Git object IDs, SHA-256, license evidence, contract compatibility, independent verifier, threat model and rollback evidence.

Positive: it avoids conflating a complete evidence packet with proof of correctness or authorization.
Remaining risk: evidence references and statuses are still supplied data. Every referenced item must be independently resolved and verified; the passport validator itself cannot establish truth.

### INVENTORY-01 — source dependency graph is a static approximation
PR #41 introduces a read-only scanner for 92 public repositories, pins each repository to an exact default-branch SHA, downloads exact commit archives, and parses tracked Python files. The module docstring explicitly excludes reflection, dynamic imports, dependency injection, generated code and cross-language calls from its completeness claim.

Positive: immutable source pinning, archive size limits and a clear statement of analytical limits.
Remaining review tasks: inspect archive member path validation and symlink handling before accepting untrusted archive inputs; verify timeout, retry/rate-limit behavior, HTTP redirect policy, cancellation and reproducibility; distinguish unresolved imports from external packages and syntax errors; never call the output a complete runtime dependency graph.

The new workflow has narrow path filters for its own scanner/manifest and runs the expensive cross-repository discovery only outside pull_request events (manual/scheduled/branch push). Its PR run therefore tests the analyzer but does not refresh the whole 92-repository graph. This is a reasonable cost/safety split if documented as such.

### RECOVERY-01 — crash restore and multi-host proof are still in flight
PR #51 (Draft) adds real child-process termination drills for retry/effect continuation. PR #46 (Draft) proposes durable multi-host fencing with fail-closed epochs. PR #50/#52 connect supervised continuation to DAG artifact publication and DAG resumption.

These are not interchangeable guarantees:
- process-kill tests prove a bounded local recovery property;
- shared SQLite/WAL or shared-filesystem tests do not establish distributed consensus;
- multi-host fencing must be tested with split-brain, stale owner wake-up, lease expiry, clock skew, partition, delayed writes and provider-side fencing semantics;
- UNKNOWN side-effect outcomes must remain blocked until independently reconciled.

### PRODUCTION-01 — production preflight is not production authorization
PR #49 (Draft) adds --check-inputs preflight for the existing episode engine. This is useful because it can validate referenced audio/assets before mutation. It must remain distinct from production authorization and the human sign-offs required by the production gate. A successful preflight is not approval to render or publish.

## C. Important correction to product status
The current main-branch docs/migration/KNOWN_LIMITATIONS.md still states L-27 as Runtime automatic retries disabled, with only non-executing retry authorization after independently verified NOT_EXECUTED evidence. It also retains L-30 as NOT_RUN for controlled process-kill/restore/duplicate-delivery and post-recovery verification.

The retry, effect-ledger, process-kill and DAG continuation PRs are open and some are Draft. Therefore these capabilities must be reported as IN DEVELOPMENT / NOT YET ACCEPTED on main, not as completed product features. PR branch code and PR descriptions are not main-branch implementation evidence.

The same current-main limitations file also explicitly records important open constraints:
- L-04: authority approval strings are not cryptographically authenticated decisions;
- L-05: shared-filesystem/multi-process execution is not proven multi-host;
- L-07: Witness shares imported primitives with producer-side code;
- L-08: pixel-statistical QA is not aesthetic/editorial/semantic QA;
- L-10: no accepted end-to-end restore/rollback drill;
- L-12: independence from all source-account resources is UNKNOWN;
- L-15: Git LFS object and branch/ruleset inventory across all 92 repositories not run;
- L-16: only six source capability families have code-level evidence passports;
- L-24: provider processes lack OS-level isolation/network/credential/resource isolation;
- L-34: untrusted production execution is BLOCKED pending a real fail-closed sandbox;
- L-35: generic media QA is not complete episode acceptance;
- L-36: adapter to canonical apo-chemu real_video_engine.py contract remains partial;
- L-38: Docker sandbox has no accepted real-daemon escape/isolation test;
- L-43: artifact retention, GC and replication policies are not enforced.

These are product acceptance blockers or explicit partials, not necessarily software defects in the currently supported scope.

## D. Updated risk and priority queue
P0 — prevent false acceptance:
1. Keep PR/review gate gap on main visible until effective settings are read back; legacy protection endpoint remained inaccessible (403).
2. Keep path-filtered specialist workflows supplemental; implement a stable always-running PR validation check that covers all changed Python/config/docs/security surfaces.
3. Require a reviewed retry/idempotency contract for side-effecting workers, not only retry_safe=True.
4. Keep UNKNOWN provider outcomes and unverified evidence fail-closed.
5. Keep all draft recovery/multi-host/production PR work out of done metrics.

P1 — correctness and security:
6. Fuzz/process-contract validators, JSON schema boundaries, artifact descriptors and recovery ledgers.
7. Review source archive scanner against malicious tar paths, symlinks, oversized members, decompression bombs, redirects, rate limits and timeouts.
8. Test real process-kill, fsync/atomic rename, SQLite WAL reopen, duplicate delivery, disk-full and crash-between-write boundaries.
9. Define separate trust domains for producer, witness, key custody, checkpoints and evidence storage.
10. Add a real OS sandbox acceptance test before untrusted worker execution.

P2 — engineering maturity:
11. Build a full import/call/dependency graph with explicit unresolved edges and confidence labels.
12. Add a module-to-test-to-workflow coverage matrix and a scheduled full-repository test.
13. Add release manifests, SBOM, checksums, signed provenance and artifact retention/GC.
14. Separate core engine, adapters, production workload, generated reports and media deliverables in the documentation and asset policy.

## E. Revised completion accounting
- Open PR inventory: 21/21 returned by search (100% inventory coverage of returned open PR results).
- Draft state: 8/21.
- Non-Draft state: 13/21; approval and CI acceptance not implied.
- Sampled code diffs reviewed: #40, #47, #48, #41, #51 (5/5 sampled).
- Full diff review of all 21 open PRs: NOT DONE.
- Current-main Known Limitations cross-check: completed for the fetched file.
- Full application test suite: NOT RUN by this audit.
- Security/SAST/dependency scan: NOT RUN by this audit.
- Main-branch changes from this audit: 0.
- Existing audit workspace report updated by this addendum only.

Do not calculate a product completion percentage from file counts, PR counts or the number of passing workflows. Product completion requires a capability denominator, acceptance criteria, test evidence, runtime evidence, independent witness evidence and operational status.

## F. Source evidence
- Open PR search: https://github.com/genesis-engine-project/genesis/pulls
- Main limitations: https://github.com/genesis-engine-project/genesis/blob/main/docs/migration/KNOWN_LIMITATIONS.md
- Retry safety: https://github.com/genesis-engine-project/genesis/pull/40
- Process contract validation: https://github.com/genesis-engine-project/genesis/pull/47
- Capability passport: https://github.com/genesis-engine-project/genesis/pull/48
- Source dependency graph: https://github.com/genesis-engine-project/genesis/pull/41
- Process kill/restore: https://github.com/genesis-engine-project/genesis/pull/51
- Multi-host fencing: https://github.com/genesis-engine-project/genesis/pull/46
- Production preflight: https://github.com/genesis-engine-project/genesis/pull/49
- GitHub repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- GitHub protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- GitHub CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners

---

# Addendum — pass 5: fresh main-branch documentation and repository-governance audit
Inspection timestamp: 2026-12-23 13:18 Europe/Berlin. Scope: current default-branch README, SECURITY.md, CITATION.cff, .github/CODEOWNERS, .github/dependabot.yml, docs/migration/KNOWN_LIMITATIONS.md, and fresh open-PR search. This is a new pass, not a claim that the entire repository has been exhaustively read.

## 1. Fresh repository evidence
Successfully fetched six selected files:
- README.md — 17,800 characters.
- SECURITY.md — 990 characters.
- CITATION.cff — 681 characters.
- .github/CODEOWNERS — 145 characters.
- .github/dependabot.yml — 879 characters.
- docs/migration/KNOWN_LIMITATIONS.md — 11,007 characters.

Exact-path checks returned GitHub API 404 for pyproject.toml, CONTRIBUTING.md and CODE_OF_CONDUCT.md. This proves absence only at those exact paths, not absence of equivalent guidance elsewhere.

## 2. New repository-organization findings

### DOC-01 — README contains mixed identity and stale inventory metadata
The README is detailed and documents architecture, test commands, limitations and migration governance. Its opening passport says 343 files, 29 folders, 188 commits, updated 2026-12-16, one release. This is a dated snapshot, not a live inventory. It brands the repository as GENESIS v0.5 and uses image assets from rtynbirf/genesis-v05.

Recommendation:
- Separate stable project identity from dated audit snapshots.
- Move volatile file/folder/commit counts into a generated inventory artifact with captured_at, exact commit SHA, tool version and reproducible command.
- State canonical repository name, owner, default branch, support status and current release independently of decorative artwork.
- Avoid relying on remote images from a predecessor repository as the only source of project identity; preserve accessible alt text and a local fallback.

### DOC-02 — citation metadata points to a different repository identity
CITATION.cff has title genesis-v05, repository-code https://github.com/rtynbirf/genesis-v05, version 0.5.0, date-released 2026-11-28. The inspected target is genesis-engine-project/genesis, whose README documents a broader v0.6-v0.10 line and GENESIS CORE v0.9.

Recommendation:
- Confirm authoritative citation identity, release version, authorship and license with the project owner.
- Update CFF only after confirmation; do not silently substitute a URL or infer a release version.
- Add CI metadata validation and a test that repository-code resolves to the canonical project.

### DOC-03 — security policy contains unverifiable absolute assertions
SECURITY.md directs reports through private vulnerability reporting or the owner, promises acknowledgment within 24 hours, and says an append-only GENESIS ledger means “the ledger does not lie.” It also says CI artifacts contain only JSON and therefore contain no secrets by construction.

Concerns:
- An append-only application log is not automatically tamper-proof, independently witnessed, or immune to deletion/rewrite.
- JSON artifacts can contain secrets, personal data, tokens, paths or sensitive payloads; serialization format does not guarantee safe content.
- A response-time promise must be operationally staffed and scoped to supported versions/severity.
- Security reporting must work even if the primary owner or repository workflow is compromised.

Recommendation:
- Replace absolute trust claims with verifiable controls and explicit limitations.
- State supported versions, private reporting route, triage process, response targets, disclosure coordination and emergency fallback.
- Add artifact allowlists/redaction and secret scanning before upload; test logs, exception traces, manifests and CI artifacts with seeded canary secrets.
- Keep a separate threat model and incident-response runbook.

### DOC-04 — contributor and community guidance absent at conventional root paths
CONTRIBUTING.md and CODE_OF_CONDUCT.md returned 404. This is a collaboration and discoverability gap for an actively evolving repository with 21 open PRs.

Recommendation:
- Add CONTRIBUTING.md describing environment setup, deterministic tests, lint/type/security checks, branch naming, commit/PR format, evidence expectations, generated-file policy, licensing/provenance and review process.
- Add CODE_OF_CONDUCT.md with a reporting route and enforcement process.
- Add issue templates for bug, feature proposal and documentation correction; add PR template with risk, test evidence, rollback and compatibility sections.
- Do not require contributors to disclose vulnerabilities in public issue templates.

### DOC-05 — CODEOWNERS exists, but its enforcement is unproven
.github/CODEOWNERS assigns * and /.github/ to @rtynbirf. This is a positive baseline and includes ownership of the governance directory itself. File presence does not enforce approval.

Recommendation:
- Read back effective branch ruleset/protection for the default branch.
- Require PR review and Code Owner approval for protected paths, dismiss stale approvals after new commits, require conversation resolution and status checks, and restrict bypass.
- Protect security-sensitive workflows, migration evidence, release manifests and ownership files with specific owners if the project later has multiple maintainers.
- Do not claim rules are active until the effective ruleset is retrieved and verified.

### DOC-06 — Dependabot configuration only covers GitHub Actions
.dependabot.yml contains package-ecosystem github-actions, root directory and weekly schedule. It explicitly ignores major updates for checkout, upload-artifact and setup-python.

This is defensible only if it reflects the complete dependency inventory. The checked root paths did not contain pyproject.toml, requirements.txt, requirements-dev.txt or setup.py. This was not a full tree listing; therefore do not conclude that no Python dependencies exist.

Recommendation:
- Inventory every runtime/dev/test dependency source, including nested manifests, lockfiles, container files and vendored tools.
- Add Dependabot entries for actual ecosystems and directories only where manifests exist.
- Document and periodically review ignored major updates; pin actions to immutable full commit SHAs and automate SHA update review.
- Add dependency review/SBOM generation and scheduled vulnerability scanning.
- Keep exclusions narrow, with an owner and review date.

### DOC-07 — KNOWN_LIMITATIONS contains duplicate identifiers
The fetched current-main docs/migration/KNOWN_LIMITATIONS.md repeats L-29 and L-30 in separate sections with different meanings:
- L-29 first denotes production run paused/blocked, later denotes Docker sandbox opt-in/fallback.
- L-30 first denotes unaccepted recovery drill, later denotes Polymath strict-evidence gate defaults off.

This makes citations, closure tracking and audit trails ambiguous.

Recommendation:
- Assign globally unique stable IDs without reusing an existing identifier.
- Add domain, owner, created_at, last_verified_at, evidence_refs, acceptance_criteria, status, risk and supersedes.
- Add a validator that rejects duplicate IDs, unknown statuses, missing closure evidence and invalid evidence references.
- Never close an item by editing its status alone; require an append-only closure record linked to immutable evidence.

### DOC-08 — README overstates or ambiguously phrases distributed guarantees
The README describes DistributedStore as a durable SQLite/WAL queue on shared storage and uses the phrase “Exactly-once completion”, while also stating coordination is through one shared filesystem and network multi-host storage is a separate task. Current KNOWN_LIMITATIONS says shared-filesystem/multi-process execution is not proven multi-host and interrupted media run resume with exactly-once/idempotent side effects is not yet demonstrated.

Recommendation:
- Replace “Exactly-once completion” with a narrowly defined property such as “single accepted completion per valid lease owner under tested local/shared-store assumptions.”
- Explicitly distinguish at-least-once delivery, deduplicated acceptance, idempotent side effects and end-to-end exactly-once effects.
- Add crash-point tests around lease claim, external side effect, journal commit, artifact publication and acknowledgement.
- State storage consistency assumptions (local filesystem vs NFS/SMB/object store), SQLite locking/WAL constraints, clock assumptions and supported topology.
- Add a real multi-host test only when intended shared storage and failure model are specified.

### DOC-09 — README mixes engine, media adapter and production workload
The README covers core engine, media workers, visual QA, creative discovery and the “А ПОЧЕМУ?” production workload. It also says the production project remains paused/HOLD. The breadth is useful, but a reader can confuse a synthetic fixture passing in CI with production authorization or a finished production deliverable.

Recommendation:
- Restructure README into product overview, architecture, quickstart, support matrix, security model, testing, release process, migration evidence and production workload status.
- Keep production workload status in its own document and show explicit HOLD text near production instructions.
- Separate “tested synthetic path”, “supported operational capability”, “independently accepted capability” and “production-authorized capability”.
- Add a generated feature matrix with links to exact tests and evidence.

## 3. Fresh PR inventory
Fresh GitHub open-PR search returned 21 open PRs:
- Draft: 8 (#50, #52, #51, #49, #46, #45, #43, #28).
- Non-Draft: 13.
- Open/non-Draft does not imply CI-green, approved or mergeable.

Fresh titles show work on retry safety (#40), durable side-effect ledger (#38), retry fencing (#35), one-shot continuation (#42), process termination/recovery (#44, #51), DAG resume (#50, #52), process supervision (#43, #28), multi-host fencing (#46), capability passport (#48), source graph (#41), immutable source provenance (#39), temporal integrity (#36), episode registry (#37), production preflight (#49), migration census (#30), worker binding (#32), and process identity validation (#47).

## 4. Updated evidence-based completion percentages
These percentages are coverage of this audit pass, not product completion:
- Fresh fetch of six selected governance/architecture files: 6/6 successful (100% for selected paths).
- Exact-path presence checks: 3/3 returned 404 (pyproject.toml, CONTRIBUTING.md, CODE_OF_CONDUCT.md); absence elsewhere not established.
- Fresh open PR search: 21 returned and classified by Draft state (100% of returned result set).
- Full repository tree walk: NOT DONE.
- All source modules read: NOT DONE.
- All 21 PR diffs reviewed: NOT DONE.
- Effective branch ruleset read-back: NOT DONE.
- Complete dependency manifest inventory: NOT DONE.
- Full test suite, SAST, secret scan, SBOM, runtime failure drills: NOT RUN in this pass.
- Main branch modifications: 0.
- Only this audit report branch was updated.

Do not turn these audit coverage numbers into a GENESIS product completion percentage. A product percentage requires a defined capability inventory and evidence-backed acceptance criteria.

## 5. Priority remediation backlog
P0 — prevent governance and status misrepresentation:
1. Fix duplicate limitation IDs and add automated uniqueness/closure validation.
2. Correct citation identity after owner confirmation.
3. Reword exactly-once and tamper-proof claims to match demonstrated guarantees.
4. Read back effective default-branch ruleset; require review, CODEOWNERS, unique stable required CI checks, conversation resolution and no routine bypass.
5. Ensure a broad always-running PR gate covers all changed paths; path-filtered specialist workflows remain supplemental.
6. Verify production HOLD cannot be bypassed by a README path, CLI flag or alternate entry point.

P1 — contributor and supply-chain quality:
7. Add CONTRIBUTING.md, CODE_OF_CONDUCT.md, issue forms and PR template.
8. Inventory all dependency manifests and broaden Dependabot only to ecosystems actually used.
9. Add SBOM, dependency review, CodeQL or equivalent SAST, secret scanning and artifact secret-canary tests.
10. Add test matrix and explicit support policy for Python versions, OS, SQLite/filesystem and ffmpeg/ffprobe.
11. Add license and provenance validation for imported code and generated assets.

P2 — maintainability and discoverability:
12. Generate current repository metrics from a pinned commit rather than hand-maintained README numbers.
13. Split core, adapters, research and production workload documentation.
14. Generate capability → module → contract → test → workflow → runtime evidence index.
15. Add architecture decision records (ADR), deprecation policy, changelog and reproducible release process.

## 6. Official GitHub references
- Repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- Protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- Ruleset status checks: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- Secure repository quickstart: https://docs.github.com/en/code-security/getting-started/quickstart-for-securing-your-repository
- Security settings: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
- Security features and SBOM: https://docs.github.com/en/code-security/getting-started/github-security-features


---

# Addendum — pass 6: complete recursive Git tree census, active ruleset and CI workflow review
Inspection timestamp: 2026-12-23 13:32 (UTC+03). Repository: https://github.com/genesis-engine-project/genesis. Default branch: main. Exact main tree SHA: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b. Recursive Git tree response reported truncated=false.

## 1. Complete repository tree census (not a sample)
GitHub recursive tree returned:
- 1,191 tracked files (blobs).
- 83 directories.
- 325,153,500 bytes total blob payload (about 310 MiB decimal/roughly 310 MB; byte total is authoritative).
- 283 Python files.
- 240 JSON files.
- 487 Markdown files.
- 16 YAML workflow/config files (workflow paths count: 16).
- 136 media/image files matching wav/mp4/png/jpg/svg.
- 88 WAV, 10 MP4, 29 PNG, 6 JPG, 3 SVG.
- 48 Python test files matching test_*.py.
- 870 tracked files under GENESIS/; 163 Python files under GENESIS/.
- 15 tracked blobs larger than 10 MB; 3 larger than 25 MB; none above 50 MB or 100 MB.

Top-level inventory includes .dom, .github, AAPS, GENESIS, demo, docs, pentad, production, scripts, tools, numerous root-level engine/runtime modules and tests, plus root governance and reports. The tree is complete at the Git object listing level; content-level reading of all 1,191 files is not complete.

### New structural findings
- .gitignore is only 23 bytes and contains __pycache__/ and *_run.txt. It does not currently express common Python/build/test/editor/cache/coverage/virtualenv exclusions. Some generated files may be intentionally tracked, so do not blanket-ignore before classifying current artifacts.
- No .gitattributes file appeared anywhere in the complete recursive tree. This matters because the repository stores substantial binary media (WAV/MP4/images). Decide whether large media belongs in Git, Git LFS, release assets or external content-addressed storage. If adopting LFS, define migration policy and test clone/fetch behavior; do not blindly migrate evidence-bearing media.
- Root CODEOWNERS contains * @rtynbirf; .github/CODEOWNERS contains a separate, more detailed file and is the higher-priority location GitHub checks first. The root file is effectively shadowed by .github/CODEOWNERS. Keep one canonical file to avoid divergent ownership maps.
- .github/CODEOWNERS comment says owners are mandatory for review, but the currently active ruleset does not require pull requests, approving reviews or CODEOWNER review. The comment describes intent, not enforced behavior.

## 2. Active main ruleset — material governance gap confirmed
GitHub returned one active ruleset:
- Name: main-stream0-gate
- Target: branch refs/heads/main
- Enforcement: active
- Bypass actors: empty
- Current user can bypass: never
- Rules: non-fast-forward prohibited; branch deletion prohibited; strict required status checks.
- Required contexts: agent-pr-gate, selftest, integrity-contracts.

The ruleset does NOT include a pull-request requirement, required approving reviews, CODEOWNER review, or conversation-resolution requirement. Thus the active rule currently protects against deletion/force-push and requires three checks, but it does not enforce the review workflow described by the CODEOWNERS comment.

The classic branch-protection read endpoint returned 403 Resource not accessible by integration. This is a permission limitation, not evidence that no classic rule exists. Ruleset GET was readable and is the basis for the confirmed finding above.

### P0 — RULES-01
Add to the active ruleset (after testing the required check names against actual PRs):
- Require pull request before merging.
- Require at least one approval from an eligible reviewer; require Code Owner approval for owned paths.
- Dismiss stale approvals on new commits; optionally require approval of the most recent reviewable push.
- Require conversation resolution.
- Keep strict up-to-date checks and no routine bypass.
- Add a merge queue only if concurrency/throughput justifies it.
- Re-read the effective ruleset after changes and run a test PR that proves every condition blocks merge when unsatisfied.

## 3. CI architecture — 16 workflows inspected
All 16 workflow files under .github/workflows/ were fetched and inspected for triggers, path filters, permissions, timeouts, action pins and job conditions.

Positive findings:
- Third-party actions observed in the inspected workflows are pinned to full commit SHAs, not mutable version tags.
- Many workflows explicitly use contents: read.
- The agent-pr-gate workflow has a self-test job and attempts to take the PR checker from the base branch, reducing the ability of a contributor to rewrite their own judge.
- The active ruleset uses strict required status checks.

New risks and improvements:

### CI-01 — required check can be skipped by job condition
.apo-chemu-agent-pr-gate.yml defines job agent-pr-gate only when the PR head branch starts with agent/ or review/. The ruleset requires the agent-pr-gate context for all main PRs. GitHub documents that required checks with a skipped or neutral conclusion can be considered successful. Therefore a PR from a differently named branch may skip this job while the required context is satisfied as skipped, depending on the emitted check context.

Action: replace conditional required job with an always-present required gate job. Inside it, branch-specific validation can be conditional, but the top-level required job must always execute and explicitly fail or pass according to a complete policy. Test branch names outside agent/* and review/*.

### CI-02 — specialized path filters are not a global PR gate
Most workflows are path-filtered. This is reasonable for specialist suites, but the required checks must include an always-running broad baseline that runs for every PR and validates changed-file classification, syntax/import safety, tests relevant to changed components, and security-sensitive configuration. A path-filtered check must not be the only validation for a changed path it does not watch.

Action: add a stable pr-required workflow with no path filter, minimal permissions, deterministic changed-file routing, unit/static checks, and explicit outputs. Keep specialized workflows supplemental.

### CI-03 — pentad workflow has write access and pushes to main
.pentad.yml declares permissions: contents: write, runs on main pushes (excluding dm/**), scheduled events and workflow_dispatch, and commits/pushes journal changes directly to the triggering branch. Its if: github.ref == refs/heads/main and git status --porcelain dm/ constrain the intended operation to the main ledger, which is positive. But a write-capable workflow is still a privileged automation identity; a compromised workflow/script or dependency can write repository contents.

Action:
- Separate read-only observation from ledger publication.
- Prefer writing to a bot branch and opening a PR with a minimal diff, or isolate publication in a tiny trusted workflow with only the required path/logic and human review.
- Keep third-party actions pinned; add explicit concurrency and timeout; validate the ledger schema and append-only transition before publication.
- Treat the current active ruleset as insufficient to require review because it does not require PRs.

### CI-04 — “read-only source audit” workflow declares contents: write
.source-account-audit.yml is named read-only and its source-capture steps use read-oriented API behavior, but the workflow declares contents: write because a later snapshot step commits audit outputs. workflow_dispatch can be manually invoked on a selected ref; the write permission is granted at workflow scope to every job in that workflow.

Action:
- Split capture/discovery/overlap into a contents: read workflow.
- Split snapshot promotion into a separate job/workflow with narrowly scoped write permission, trusted ref validation, reviewable output and no arbitrary branch code execution with write credentials.
- Consider upload-artifact as the default output and a human-reviewed PR for archival.
- Keep the 90-day artifact retention explicit and add privacy/secret checks before persistence.

### CI-05 — timeout policy is inconsistent
Only a subset of workflows set timeout-minutes. Add explicit bounded timeouts to every job, with longer values only for documented integration jobs. This prevents stuck workers and runaway spend.

### CI-06 — broad contents: write is not path-scoped
GitHub Actions token permissions are repository-level scopes, not path-scoped file permissions. Where a workflow only needs to append dm/ or archive audit evidence, isolate the write operation into a separate trusted job/workflow rather than assuming a git add dm/ command is a security boundary.

## 4. Current main CI evidence
GitHub Actions API reports 57 runs for main in the available result window. The latest three main-branch runs are all completed/successful on SHA 6357fead7f43...:
- GENESIS integrity contracts: success, https://github.com/genesis-engine-project/genesis/actions/runs/51256859424
- pentad: success, https://github.com/genesis-engine-project/genesis/actions/runs/51256859413
- genesis-v05-watch: success, https://github.com/genesis-engine-project/genesis/actions/runs/51256859411

These green runs prove those workflow executions passed on that exact SHA. They do not prove all 16 workflows ran, all 48 test files were executed, or production readiness.

## 5. Updated issue and backlog additions

P0:
1. Add pull-request and review enforcement to active main-stream0-gate.
2. Make agent-pr-gate required context unconditional for every PR; test non-agent branch case.
3. Add a global always-running PR baseline gate; path-specific workflows remain supplemental.
4. Split or isolate privileged write jobs in pentad and source audit workflows.
5. Correct CODEOWNERS comments and remove duplicate root CODEOWNERS to prevent false governance claims.

P1:
6. Decide Git vs LFS vs release/external CAS policy for the 136 media/image assets and 15 blobs >10 MB.
7. Add .gitattributes only after defining binary normalization/LFS rules and preserving evidence hashes.
8. Expand .gitignore after inventorying generated outputs, test caches, coverage, venvs, build artifacts and local state; avoid hiding evidence files.
9. Add timeout-minutes to all jobs.
10. Add tests that assert every workflow has minimal permissions, full-SHA action pins, timeout, safe triggers and a valid required-check contract.
11. Add artifact secret scanning and retention classification.

## 6. Revised audit coverage
- Recursive Git tree census: 1,191/1,191 tracked blobs enumerated; truncated=false.
- Python file count: 283 enumerated; content review remains partial.
- Test file count: 48 enumerated; tests not executed by this audit.
- Workflow files: 16/16 fetched and statically inspected.
- Rulesets: 1 active ruleset fetched and parsed.
- Main-branch recent CI: 3 latest runs on current main SHA checked; all green.
- Open PR inventory: 21 open PRs fetched.
- All source-code contents: NOT read end-to-end.
- Full test suite: NOT RUN.
- SAST/secret scan/SBOM: NOT RUN.
- Classic branch protection: read denied (403); do not infer its absence.
- Main repository modifications by this audit: 0.
- Audit report branch only: updated.

## 7. Standards references
- GitHub repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- Protected branches and skipped required checks: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- CODEOWNERS enforcement: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- Code scanning merge protection: https://docs.github.com/en/code-security/concepts/code-scanning/merge-protection
- Pull request standardization: https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests
