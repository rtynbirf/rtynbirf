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


---

# Addendum — pass 7: content-level architecture, product identity, traceability and documentation consistency
Inspection: 2026-12-23. Target: `genesis-engine-project/genesis`, main SHA `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`. This pass reads selected primary architecture, governance, limitation, runtime and test files. It is not a full review of all 1,191 blobs.

## 1. Scope/authority boundary discovered in the account SSOT
The target repository's local `AGENTS.md` declares its role as “Operator Genesis, lattice and fixed-point experiments”. The account-wide `INITIATIVES.md` declares the active GENESIS production initiative (INIT-GEN-001) with main orbit `rtynbirf/genesis-v05`, and the account role matrix lists `genesis-v05` as the research/runtime organ. It does not list `genesis-engine-project/genesis` as the initiative's primary orbit. INIT-GEN-001 explicitly says not to create a parallel engine, registry or production process and defines the canonical production pipeline under `genesis-v05`.

Interpretation: the user explicitly selected `genesis-engine-project/genesis` as the audit target, so read-only inspection is in scope. But no automatic inference is authorized that this target replaces the canonical production home or that its product pipeline may be changed. Keep this as an architecture/SSOT alignment decision for the owner. Do not copy production artifacts or merge the two repositories merely because their names and code overlap.

## 2. P0 — repository identity and documentation are copied/stale
The target's root README still presents itself as “GENESIS v0.5 — Operator Genesis + неподвижная точка”, and its generated passport claims 343 files, 29 folders, 188 commits, updated 2026-12-16, one release. The current target tree contains 1,191 files and 83 directories, so those inventory figures are stale for this repository. The README images and several links point to the separate `rtynbirf/genesis-v05` repository/CDN.

`CITATION.cff` is also still for `genesis-v05`, version 0.5.0, released 2026-11-28, with `repository-code: https://github.com/rtynbirf/genesis-v05`. This is a material citation/provenance mismatch for the target repository.

`SECURITY.md` title and body describe the genesis-v05 canon and refer to `witness_v05.py`, `genesis-v05-watch.yml`, old append-only journal assumptions and an old “stdlib-only, no network” statement for `engine_v0_2.py`. The current target has new core/runtime/distributed/media/security modules, so the document does not adequately describe the complete target attack surface or its actual reporting/response workflow.

`KNOWN_ISSUES.md`, `TODO.md` and `REPORT.md` are titled genesis-v05. The known-issues file still describes runtime v0.6 as in-memory-only with no durable queues, restart recovery or binary media store. The TODO file, however, marks durable local registry/resume, binary media storage, media adapters, v0.8 production video runtime and v0.9 distributed queues as completed. The two documents contradict each other. REPORT.md is dated 2026-11-28 and reports 31 tests and the old repository URL. This is not a minor cosmetic issue: it can cause operators and agents to make incorrect decisions about implemented capability and release readiness.

### Required remediation
1. Establish canonical repository identity/version and relationship to `rtynbirf/genesis-v05` (successor, mirror, migration target, experimental fork, or separate organ). Record a decision with exact source and target commit SHAs.
2. Rewrite root README for the actual target: mission, scope, current version, install/run, supported environments, actual tests, architecture links, limitations, security model, contribution process and release state. Generate inventory counts from the Git tree in CI rather than hand-maintaining them.
3. Correct `CITATION.cff` title, version, date, repository-code and abstract only after identity decision. Validate it in CI.
4. Rewrite SECURITY.md for this repository's actual threat model, supported versions, private disclosure path, response SLA, security contacts and safe handling. Remove stale genesis-v05-only references unless explicitly retained as lineage.
5. Reconcile KNOWN_ISSUES/TODO/REPORT against executable source and current evidence. Every item should have status, exact file/test/CI evidence, date and owner. Mark historical claims as historical.
6. Add CONTRIBUTING.md, Code of Conduct (if accepting community contributions), PR template and issue templates. These are currently absent from the root tree inventory.
7. Update changelog and release metadata so tags/releases correspond to this repository's own source history.

## 3. Positive architecture evidence (source-level, not production acceptance)
The target contains substantial engineering layers:
- `genesis_contracts_v01.py`: canonical schemas/statuses, canonical JSON/hash helpers, structural validators, fail-closed authorization boundary; it explicitly requires external authority policy and signature-verifier callbacks.
- `genesis_core_v09.py`: additive integration of Decree, contracts, planner/runtime, state reconstruction and witness; the code itself says external checkpoint adapter is required for release.
- `runtime_v06.py`: task execution, content-addressed JSON artifacts, persistence hooks, cache and recovery behavior.
- `distributed_v09.py`: SQLite WAL durable task queue, leases, fencing and shared-filesystem/multi-process coordination. Its own module doc correctly says this is not demonstrated multi-host operation.
- `media_adapters_v07.py`: content-addressed binary store, explicit command workers and structural ffprobe QA.
- `real_video_runtime_v08.py`: integration with existing production renderer and independent final-master checks.
- `independent_witness_v01.py`: recomputes serialized event/artifact claims rather than calling producer-side runtime and explicitly distinguishes absent external checkpoint.
- `sandbox_execution_v01.py`: fail-closed Docker boundary requiring digest-pinned images and explicit allow-list; a PASS only means command exit and cleanup, not semantic/artifact acceptance.

These are meaningful implementation artifacts. Their existence and unit tests do not establish deployment hardening, operational availability, real media provider credentials, external trust-anchor custody, or production acceptance.

## 4. Explicit, documented blockers (not defects to hide)
`docs/assurance/REQUIREMENT_TRACEABILITY.md` classifies most system-wide requirements as PARTIAL, NOT EXECUTED, NOT VERIFIED or BLOCKED. In particular:
- production key custody, expiry/revocation and signer independence remain open;
- full event-chain trust requires independently retained signed checkpoints;
- recovery requires real process kill/restart, side-effect reconciliation and rollback drills;
- worker isolation is policy-implemented but not admitted; Docker daemon, pinned approved image, escape/resource tests and cleanup proof remain open;
- witness and producer still have common-mode trust concerns;
- visual QA is pixel/statistical, not aesthetic/editorial/semantic acceptance;
- multi-host distributed operation is not proven;
- autonomous capability-gap-to-worker-admission cycle is not proven;
- production pipeline is paused and production release is blocked by active project freeze;
- independent source-account-free operation and final migration acceptance remain unknown/not run.

`docs/migration/KNOWN_LIMITATIONS.md` records L-01 through L-21 with statuses. These are useful controls and should remain visible. In particular, L-17 notes a candidate runtime may execute without DecreeLog; L-18 notes namespace setup may fall back to ordinary fork; L-19 notes a witness dossier's 48-bit links/fixed in-code anchor; L-20 distinguishes hypothesis journaling from actual OS/process sandboxing; L-21 notes a SQLite ledger class is not exercised by the inspected test suite. These are candidate source-account findings and must not be misrepresented as confirmed defects in the target until their precise target implementation/path is verified.

## 5. Contract design quality and unresolved engineering proof
Positive:
- Canonical status vocabulary preserves PASS/FAIL/UNKNOWN/ABSENT/UNAVAILABLE/NOT_RUN/INCONCLUSIVE/BLOCKED/PARTIAL rather than collapsing absence into false.
- The constitution says semantics is a research hypothesis, not self-certifying truth.
- Release policy defaults to DENY and separates merge/green CI from release authorization.
- Requirement traceability preserves explicit dispositions and does not claim global completion.
- The dependency graph documentation explicitly prohibits inferring runtime dependency from a module or graph edge alone.

Still needed:
- Property-based and mutation testing for canonical serialization, state transitions, event sequencing, idempotency, cache invalidation, recovery and release gates.
- Golden vectors shared across implementations/languages for hashes and contract serialization.
- Differential testing between legacy and canonical contract paths.
- Adversarial tests for path traversal, symlink races, TOCTOU, command environment injection, archive bombs, untrusted media metadata and resource exhaustion.
- Independent signer/key lifecycle integration and actual external checkpoint retention.
- Multi-process and crash-recovery tests that kill processes between every durable state transition, not just happy-path restarts.
- Multi-host deployment and network partition tests before claiming distributed production support.
- End-to-end real media provider and production rendering runs under the actual production freeze/authorization policy.
- Human semantic/editorial acceptance remains separate from structural media QA.

## 6. Test evidence caveat
The tree contains 48 files matching `test_*.py`; selected test files were read, but this audit did not execute them. The README contains manually listed commands for numerous suites, but command lists are not test results. Workflow runs must be inspected per exact SHA and job to establish which suites actually ran. Do not infer total test coverage from the number of test files.

## 7. Updated priorities
P0:
1. Resolve repository identity/relationship to canonical GENESIS initiative before any cross-repository migration or production changes.
2. Fix stale/cross-repository README, CFF and security identity.
3. Reconcile contradictory KNOWN_ISSUES vs TODO claims about runtime v0.6/v0.9 and release readiness.
4. Keep production release blocked until real artifact, independent evidence and human sign-offs satisfy release policy.

P1:
5. Add contributor/issue/PR governance documents and CI validation for them.
6. Convert traceability matrix into executable mapping from requirement → implementation → test → workflow → runtime evidence → release evidence.
7. Expand adversarial/property/mutation/differential and crash-recovery test suites.
8. Close external trust-anchor, signer lifecycle, sandbox admission and multi-host proof gaps.
9. Add automated README inventory/CFF validation and stale-document detection.
10. Audit all 870 GENESIS/ files in bounded domain batches, starting with the active production apo-chemu pipeline, then core/runtime, then research/archive material.

## 8. Coverage update
- Account-level INITIATIVES.md, role matrix and handoff read; target role/initiative boundary identified.
- Root identity/docs: README, CITATION.cff, SECURITY.md, KNOWN_ISSUES.md, TODO.md, REPORT.md, LICENSE, AGENTS.md read.
- Architecture/assurance: Constitution, target architecture, contracts, dependency graph, requirement traceability, release policy and known limitations sampled/read.
- Core/runtime: canonical contracts, core v0.9, runtime v0.6, distributed v0.9, media adapters v0.7, video runtime v0.8, independent witness, supervisor, sandbox source read.
- Tests: selected test files read; no tests executed.
- Full content review of all 1,191 blobs: NOT COMPLETE.
- Production output acceptance: NOT PERFORMED; release remains governed by DENY policy.
- Target repo source modifications: 0.
- Audit report branch updated only.


---

# Addendum — pass 7: corrected test inventory, documentation drift, open-PR integration review
Inspection: 2026-12-23 14:22 UTC+03. Target main SHA remains 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b (tree not advanced at recheck). No writes to target repository.

## 1. Correction to earlier test-file count
The previous pass counted only root-level test_*.py files and reported 48. That was incomplete.
A full recursive path match across the complete 1,191-blob tree finds:
- 283 Python files.
- 141 tracked Python test files matching test_*.py or *_test.py.
- 82 test files under GENESIS/.
- 11 under AAPS/.
- 48 at repository root.

Therefore 48 is the root-level count, not the repository-wide count. Correct the previous report wherever it says 48 total. No test suite was executed in this audit, so file counts do not imply passing tests or coverage.

## 2. Open PR inventory — integration surface
At recheck, 21 PRs are open against main. The active PR set is strongly concentrated on runtime resilience and supervision:
- #52 DAG runtime resume after supervised continuation (draft)
- #51 process-kill restore drill (draft)
- #50 DAG retry runtime binding (draft)
- #49 real-engine preflight before production mutations (draft)
- #48 capability passport fail-closed pre-gate
- #47 ambiguous process identity guard
- #46 durable multi-host fencing (draft)
- #45 process journal fencing (draft)
- #44 hard OS-process termination recovery drill
- #43 POSIX worker process supervision (draft)
- #42 one-shot retry continuation
- #41 full tracked-Python dependency graph
- #40 retry safety default-deny
- #39 source pin verifier
- #38 durable side-effect intent/reconciliation ledger
- #37 dynamic episode registry
- #36 temporal integrity assessment
- #35 single-use retry fencing
- #32 worker source binding
- #30 G0 census evidence

This is not 21 independent completed capabilities. Several PRs are adjacent layers of one process-supervision/retry/recovery chain. They need a dependency/overlap matrix and a single canonical contract before merging. Do not merge the whole stack solely because individual PRs have green checks.

### New review priority
1. Establish exact dependency order and overlapping files for #35/#38/#40/#42/#43/#44/#45/#46/#50/#51/#52.
2. Require one integrated acceptance scenario: worker executes side effect → process killed → durable journal recovered → stale worker fenced → side effect reconciled → continuation authorized only with exact NOT_EXECUTED evidence → DAG resumes → artifact independently verified.
3. Prove multi-host semantics separately from multi-process/shared-filesystem semantics.
4. Keep production mutation preflight (#49) and the project production pause independent from runtime retry readiness.

## 3. PR #41 — static dependency graph review (not merged)
PR #41 adds:
- source_dependency_graph_v01.py (413 lines),
- test_source_dependency_graph_v01.py (152 lines),
- a pinned 92-repository manifest,
- a read-only weekly/manual GitHub Actions workflow.

Positive design:
- pins each source repository's default-branch SHA before downloading its archive;
- does not modify source repositories;
- streams archive bytes to a temporary file with limits;
- bounds workers, archive size, per-repository Python bytes and per-file size;
- distinguishes PASS/PARTIAL/UNKNOWN;
- explicitly disclaims full runtime call-graph coverage and dynamic/cross-language resolution;
- uses full-SHA action pins, contents: read, a 45-minute timeout and artifact retention.

Important caveat / CI semantics:
- The PR workflow runs unit tests for pull requests but deliberately skips the 92-repository scan on PR events; the full scan runs on push to the feature branch, manual dispatch and weekly schedule. Therefore PR green would prove analyzer unit tests, not that the live 92-repository scan is complete.
- The PR's discovery process uses unauthenticated git ls-remote and codeload archives; the GITHUB_TOKEN environment variable is present in workflow configuration but the scanner's current run_discovery path passes None to _scan_repository. This is not a functional bug for public repositories, but the token is unused and should either be removed or wired deliberately with a documented need.
- main() exits 0 when at least one repository is PASS, even if aggregate status is PARTIAL and most repositories are UNKNOWN/PARTIAL. The JSON result preserves PARTIAL, but a green workflow process exit can be misread as successful completion by automation. Recommended: exit 0 only when aggregate status is PASS; use a documented nonzero code for PARTIAL/UNKNOWN, or make the workflow explicitly parse and gate the aggregate status.
- The manifest is a snapshot captured 2026-12-23, not a live repository inventory. The report must label freshness and require explicit recapture/review when the account inventory changes.
- The graph is Python-only and the same-file call edges are symbol-name matches, not resolved call targets. Keep the product name “static dependency signals” rather than “complete dependency graph”; its scope note correctly acknowledges this.
- _scan_repository caps Python bytes at 64 MiB/repository and a single file at 2 MiB. Such repositories become PARTIAL when truncated/oversized; preserve that state and do not silently count them as complete.
- No execution of PR #41 tests was performed by this audit. Source was read statically; claims about tests passing require exact PR-head CI evidence.

Recommendation: keep PR #41 as a discovery utility and evidence generator, not a merge gate for production readiness. Fix the aggregate exit-code semantics before accepting its output as a machine gate. Review its output schema and persist exact manifest SHA, each repository SHA, scanner SHA, run ID and artifact digest.

## 4. Documentation and repository organization findings
- Root README passport still reports 343 files, 29 folders, 188 commits and last update 2026-12-16. The live main tree now has 1,191 tracked files and 83 directories, with main pushed 2026-12-23. The README inventory badge/table is stale and should be generated from the current tree or clearly marked as a historical snapshot.
- README is still framed as “GENESIS v0.5” and lists early version-level commands; later v0.6–v0.10, Core v0.9 and recovery architecture are described in later sections, but the front page's top-level identity/status is not an accurate compact map of current system maturity. Create a generated project index with current modules, exact maturity, canonical run commands, supported Python/platform versions and known production freeze.
- pyproject.toml, setup.py, setup.cfg, tox.ini, pytest.ini, requirements.txt, and Makefile are absent from root. This may be intentional under the stdlib-only policy; however, no single machine-readable project/test/toolchain entry point was found. Add a minimal pyproject.toml for tool configuration and unittest discovery metadata only if compatible with the stdlib-only rule; do not introduce runtime dependencies just for packaging.
- SECURITY.md, LICENSE, CITATION.cff, README.md, and AGENTS.md exist.
- No root CONTRIBUTING.md or CODE_OF_CONDUCT.md appeared in the tree. Add them if external contributions are intended; if contribution is owner-only, document that scope instead of adding ceremonial boilerplate.
- AGENTS.md requires reading the account initiative registry before work and routing continuity evidence to the account handoff. This audit used the target repo and audit workspace only; it did not read/modify the account initiative registry or create a handoff. Mark cross-account task alignment as NOT CHECKED rather than claiming full compliance with AGENTS.md.
- The active repository's root CODEOWNERS and .github/CODEOWNERS both assign @rtynbirf, but .github/CODEOWNERS is the canonical file GitHub prefers. Remove or explain the shadow root duplicate; make ownership of /.github/CODEOWNERS explicit in the canonical file.
- docs/migration/KNOWN_LIMITATIONS.md contains repeated IDs (L-29 and L-30 appear in more than one section). This makes references ambiguous and weakens machine-readable traceability. Renumber once, add a unique-ID validator, and update all cross-references in one reviewed PR.
- docs/migration/KNOWN_LIMITATIONS.md also accumulates records as separate tables/sections, making lifecycle and supersession hard to follow. Convert to one canonical register (JSON/YAML/CSV or one Markdown table generated from structured source), with unique ID, status, owner, evidence SHA/run, opened/updated dates, closure criteria and supersedes/superseded_by.
- docs/migration/AGREEMENT_IMPLEMENTATION_MATRIX.md, MIGRATION_ACCEPTANCE.md, KNOWN_LIMITATIONS.md, README and root TODO describe related maturity with differing wording/timestamps. Establish one structured status source and generate summary views to avoid contradictory claims.

## 5. Updated quantitative inventory
- Main tree SHA unchanged; 1,191/1,191 blobs enumerated, truncated=false.
- Python: 283.
- Python test files recursively: 141 (corrected; 48 root-level only).
- JSON: 240.
- Markdown: 487.
- Workflow files: 16.
- Media/image files by previous census: 136.
- Open PRs: 21.
- Main repo writes by audit: 0.
- PR #41 source read statically; PR tests not run.
- Full 141-file test suite: NOT RUN.
- All Python source contents: NOT read end-to-end.
- Runtime/process-kill/multi-host/production tests: NOT run in this audit.

## 6. Updated priority backlog
P0:
1. Correct PR #41 aggregate exit status so PARTIAL cannot be mistaken for successful full scan.
2. Define integration/dependency order for the 21 open PRs; prioritize a single end-to-end process-kill/recovery/reconciliation acceptance scenario.
3. Enforce review requirements in main ruleset and verify effective behavior with a test PR (see pass 6).
4. Make a single canonical machine-readable limitation register with unique IDs; correct duplicate L-29/L-30.
5. Update README inventory and maturity summary from current tree and evidence, not static historic numbers.

P1:
6. Add a stable project/test/toolchain entry point while respecting stdlib-only policy.
7. Make source graph manifest freshness and exact scanner/manifest/source SHAs part of the output contract.
8. Add workflow tests for aggregate status, truncated scans, unavailable repositories, rate limits and malicious archive edge cases.
9. Add CONTRIBUTING.md/CODE_OF_CONDUCT.md or explicitly document owner-only contribution policy.
10. Remove duplicate root CODEOWNERS and explicitly protect .github/CODEOWNERS.
11. Generate docs summary from one status source; validate IDs, links and evidence references.
12. Continue code-level audit in bounded batches; never infer code quality from file inventory or green CI alone.

## 7. Standards references
- GitHub repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- GitHub skipped required check behavior: https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks
- GitHub CODEOWNERS enforcement: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- GitHub ruleset PR/review/status rules: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets


---

# Addendum — pass 8: open-PR file overlap and integration collision map
Inspection: 2026-12-23 14:25 UTC+03. Target main SHA unchanged. Read-only inspection of changed-file lists for all 21 open PRs; no target changes.

## 1. Confirmed file collisions
The PRs are not isolated changes. The following exact paths are modified by multiple concurrently open PRs:

| Shared path | PRs | Integration concern |
|---|---|---|
| .github/workflows/genesis-v05-watch.yml | #28, #35, #38, #40, #42, #43, #44, #49, #50, #51 | CI workflow edits can overwrite triggers/jobs or cause inconsistent suite membership |
| docs/assurance/REVIEW_PACKAGE.json | #28, #35, #38, #40, #42, #43, #44, #45, #48, #50, #52 | Concurrent evidence registry edits; stale content SHA and lost updates likely without sequential integration |
| docs/migration/KNOWN_LIMITATIONS.md | #28, #35, #38, #40, #42, #43, #44 | Duplicate IDs and concurrent append/renumber conflict |
| docs/migration/MIGRATION_LOG.md | #35, #38, #42, #43, #44, #45, #46, #49 | Append-only log updates need a single serialized integration sequence |
| docs/migration/AGREEMENT_IMPLEMENTATION_MATRIX.md | #36, #43, #44, #46, #48, #49 | Status claims can drift or overwrite each other |
| runtime_v06.py | #40, #50, #52 | Retry policy, DAG continuation and runtime behavior are changing in parallel |
| process_supervisor_v01.py | #28, #43, #45 | Competing/overlapping supervisor implementations and contract evolution |
| test_process_supervisor_v01.py | #28, #43, #45 | Same test surface; integration must reconcile test assumptions |
| retry_effect_ledger_v01.py | #38, #42 | Retry ledger and continuation layer need one canonical interface |
| docs/provenance/process_supervisor_v01.md | #43 only (new), adjacent provenance in #28/#45 | Ensure one source of truth after supervisor consolidation |

## 2. Concrete integration order recommendation
Do not merge these PRs in arbitrary chronological order. Suggested sequence after code review and exact-head CI:
1. #35 single-use retry fence and #40 default-deny retry policy — establish safe primitive and policy.
2. #38 durable side-effect intent/reconciliation ledger — define side-effect truth and ambiguity handling.
3. #42 one-shot retry continuation — consume fence + effect ledger under exact NOT_EXECUTED proof.
4. Choose one canonical process supervisor among #28/#43/#45; compare contracts and implementation before merging. Do not merge duplicate implementations as-is.
5. #44 process-kill recovery drill — prove the chosen supervisor/journal path under real OS termination.
6. #46 multi-host fencing — only after durable single-host/process fencing works; require real multi-host test evidence.
7. #50 DAG retry runtime bridge, then #52 DAG resume — integrate only after lower-level retry/supervisor contracts stabilize.
8. #51 second process-kill/restore scenario as independent regression coverage, if it adds a distinct fault mode.
9. #49 real-engine preflight remains separate from retry chain and must preserve the project-wide production freeze.
10. #41 source dependency discovery and #39 source pin verification can be reviewed/merged as independent read-only audit tooling, subject to their own acceptance.

This is a recommended dependency order based on changed files and PR titles, not a proof of semantic dependency. Before merging, inspect imports/contracts and run exact integrated CI. Any PR may have hidden dependencies not visible from its changed-file list.

## 3. Quantified collision
- 21 open PRs inspected.
- 21/21 changed-file lists retrieved.
- At least 10 shared paths appear across multiple PRs.
- REVIEW_PACKAGE.json is touched by 10 PRs.
- genesis-v05-watch.yml is touched by 10 PRs.
- Runtime, process-supervisor and retry-effect components have direct code/test overlap.
- This is a material merge-conflict and semantic-integration risk; individual green checks cannot replace combined-stack acceptance.

## 4. New backlog items
P0:
- Establish a serialized integration train for shared workflow/evidence/limitations/migration-log files.
- Select one process-supervisor implementation; document rejected alternatives and differential evidence.
- Define canonical interfaces for retry fence, side-effect ledger, continuation and DAG resume before merging their consumers.
- Require combined-stack tests on the merge candidate SHA, not only isolated PR-head tests.

P1:
- Add automated overlap detection for open PRs and report high-risk shared-file clusters.
- Store the PR dependency graph and merge order in the audit report or a generated integration plan.
- Add a check that rejects duplicate IDs in KNOWN_LIMITATIONS and validates append-only log order.


---

# Addendum — pass 9: exact ruleset read-back and limitation-register duplicate IDs
Inspection: 2026-12-23 14:27 UTC+03. Main SHA unchanged.

## 1. Exact active ruleset read-back
GET /repos/genesis-engine-project/genesis/rulesets/30273547 returned:
- active ruleset main-stream0-gate;
- target branch refs/heads/main;
- bypass_actors: [];
- rules: non_fast_forward, deletion, required_status_checks;
- required contexts: agent-pr-gate, selftest, integrity-contracts;
- strict_required_status_checks_policy: true.

No pull_request rule, required_approving_review_count, required_code_owner_review, or required_review_thread_resolution was present in the returned rules array. This confirms the ruleset-specific gap; classic branch protection remains unreadable to this integration (403), so do not claim that no other protection layer exists.

## 2. KNOWN_LIMITATIONS identifier validation
A fresh read and exact regex count found 46 limitation-ID rows and three duplicated IDs:
- L-29 appears twice.
- L-30 appears twice.
- L-31 appears twice.

This is a confirmed documentation/data-integrity defect, not merely a style concern. References to these IDs are ambiguous. Create one authoritative unique-ID register, renumber duplicates with a reviewed mapping, and add CI validation that rejects duplicates and dangling cross-references. Preserve the prior IDs in a migration map so historical citations remain resolvable.

## 3. README passport drift confirmed
The root README passport states 343 files / 29 folders / 188 commits / last update 2026-12-16 / 1 release. The current main tree has 1,191 files / 83 directories and was pushed 2026-12-23. The file/folder counts are stale by a large margin. Replace static inventory counts with a generated workflow or label them as a dated snapshot. Do not silently leave current readers with an incorrect repository census.

## 4. PR #41 exact current state
PR #41 remains open, not draft, mergeable=true, head SHA 8a41d508de5e2c1b108a047bf49891e2b5d00c47f1c0ce0b0299fad7ed230228. Mergeable metadata is not approval and does not mean accepted. The analyzer test suite and live 92-repository scan were not run by this audit.

## 5. Current main CI read-back
The latest three main workflow runs remain SUCCESS on exact SHA 6357fead7f43:
- integrity-contracts run 51256859424
- pentad run 51256859413
- genesis-v05-watch run 51256859411

These are the three most recent runs returned by Actions API, not the complete CI matrix.


---

# Addendum — pass 7: source/test inventory correction, target architecture and production acceptance state
Inspection date: 2026-12-23. Target: genesis-engine-project/genesis, main SHA 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b.

## 1. Correction to pass 6 test count
The previous pass reported 48 Python test files. That was a counting-scope error: the earlier expression only matched root-level test_*.py paths. A complete recursive filename match now finds 141 test files:
- 48 at repository root;
- 11 under AAPS/;
- 82 under GENESIS/production/.

This correction supersedes the earlier 48-total statement. The 141 files are enumerated, not executed. The recursive tree still contains 283 Python files total.

## 2. Build/dependency and contributor metadata
A recursive exact-path inventory found no standard Python packaging/test/dependency files among:
pyproject.toml, setup.py, setup.cfg, tox.ini, pytest.ini, requirements.txt, requirements-dev.txt, uv.lock, poetry.lock, Pipfile, Makefile, Dockerfile, compose.yaml.
No root CONTRIBUTING.md, CODE_OF_CONDUCT.md, or SUPPORT.md was found. The project uses many explicit stdlib unittest commands in README and CI, and some media/sandbox paths require external executables such as ffmpeg, ffprobe and Docker. Absence of a package manifest is not automatically a defect for a stdlib-first repository, but it leaves dependency/tool versions, supported Python versions, reproducible environment setup and a single canonical test command under-specified.

P1 recommendations:
- Add a minimal pyproject.toml for project metadata, supported Python versions, formatter/linter/type-check/test tool configuration and optional dependency groups; do not introduce runtime dependencies merely for convention.
- Add a machine-readable external-tool matrix for ffmpeg/ffprobe/Docker and pin or verify versions/digests in CI.
- Add CONTRIBUTING.md with bootstrap, exact test commands, test-selection rules, formatting, security reporting and PR evidence requirements.
- Add CODE_OF_CONDUCT.md and SUPPORT.md if the project is intended for external collaboration; use standard, maintained templates and make scope explicit.
- Provide one deterministic command (or CI matrix) that runs all relevant suites, and distinguish unit, integration, media, Docker and production-gated tests.

## 3. Newly confirmed documentation drift
- Root README still presents the project as GENESIS v0.5 — Operator Genesis + неподвижная точка, and its decorative repository passport claims 343 files, 29 folders, last updated 2026-12-16, one release. Current main tree is 1,191 files and 83 directories, and the repository now contains the target migration/architecture and GENESIS Core v0.9 material. The README has newer sections later in the file, but the opening identity/count table is stale and internally misleading.
- CITATION.cff still names the project genesis-v05, version 0.5.0, release date 2026-11-28, and repository-code: https://github.com/rtynbirf/genesis-v05. The current target is genesis-engine-project/genesis. Citation metadata should be reconciled with the actual maintained target, while preserving historical citation/version information in a changelog or release record rather than silently erasing provenance.
- SECURITY.md describes a private vulnerability reporting route, but this audit did not have permission/evidence to inspect whether the GitHub setting is enabled. Mark setting state UNKNOWN until confirmed in repository settings.
- Root CODEOWNERS and .github/CODEOWNERS remain duplicated; .github/CODEOWNERS is the canonical candidate location. Its comment says owners are mandatory for review, while the active ruleset does not require PR review or Code Owner approval.
- Root README links to the old genesis-v05 project identity in its opening presentation. Update badge/image URLs, repository identity, file/folder counters, version/release claims, and primary contribution/architecture links in one reviewed documentation pass.

P1: documentation drift is a concrete maintenance defect because users, citation tools and contributors are directed to a different repository/version than the maintained target.

## 4. Explicit implementation/production state from canonical project registers
The target's docs/migration/MIGRATION_ACCEPTANCE.md states acceptance is per capability, not per repository; copying a file or passing a unit test does not constitute migration acceptance. Current system gates:
- G0 source preservation: PARTIAL
- G1 discovery: PARTIAL
- G2 contracts: PARTIAL
- G3 foundation: PARTIAL
- G4 fault tolerance: PARTIAL
- G5 real production: BLOCKED by production pause
- G6 self-evolution/admission: ABSENT
- G7 parallel operation and independent rollback acceptance: NOT_RUN

The target's docs/migration/KNOWN_LIMITATIONS.md records 43 numbered limitation identifiers but contains duplicate identifiers L-29, L-30 and L-31 (each appears twice in distinct rows). This makes references ambiguous and can cause one limitation to overwrite or conceal another in downstream tooling. Do not silently renumber history: create a correction map (old ID + exact row fingerprint → canonical new ID), update cross-references, and add a CI uniqueness check for future IDs.

Selected material limitations already acknowledged by the repository:
- Authority approvals are not yet cryptographically authenticated; production key registry/rotation/revocation absent.
- Distributed runtime is shared-filesystem/multi-process; multi-host deployment not proven.
- No independent external signed checkpoint custody.
- Witness still shares some imported primitives with producer-side code.
- Pixel-statistical QA does not establish semantic, editorial, rights or aesthetic acceptance.
- No fully proven self-expanding worker admission cycle.
- End-to-end restore/rollback drill is NOT_RUN.
- Real EP003 production run is not authorized; current production pipeline is paused.
- Sandbox has fake-CLI tests but no real Docker daemon isolation/escape acceptance.
- Binary media store retention/GC and replication policy are not enforced.
These are not newly invented bugs; they are source-of-truth project limitations, restated here as current acceptance blockers.

## 5. Architecture review — alignment and remaining gap
Positive architectural alignment:
- GENESIS_ENGINE_ARCHITECTURE_TARGET_v1.md explicitly defines Intent → Specify → Decompose → Plan → Schedule → Execute → Verify → Accept, with replan/recovery and a prohibition on self-certifying output.
- GENESIS_CONSTITUTION.md separates intended meaning, interpreted meaning, world claims, evidence, uncertainty and disagreement; it rejects self-certification of semantic claims.
- docs/architecture/CONTRACTS.md defines distinct statuses (PASS, FAIL, UNKNOWN, ABSENT, UNAVAILABLE, NOT_RUN, INCONCLUSIVE, BLOCKED, PARTIAL) and a causal chain from Intent to Release.
- docs/architecture/DEPENDENCY_GRAPH.md labels its graph partial and records observed imports/runtime edges instead of claiming a complete executable schedule.
- Core v0.9 has tests for missing Decree, invalid authority signature, missing checkpoint, worker failure, exact artifact binding and retry authorization.

Remaining architecture gap:
The target architecture's M1–M8 milestones and definition-of-done include real requested output, interruption-safe resume, injected failure/replan, independently verified acceptance, process improvement and reproducibility. The current migration acceptance table remains PARTIAL/BLOCKED/ABSENT/NOT_RUN for the corresponding system gates. Thus the architecture is a useful target and several mechanisms are implemented, but universal autonomous production is not accepted.

## 6. Test design observations (static review only)
- test_distributed_v09.py covers contention, leases, stale claim fencing, failure blocking, exact QA-subject binding and an end-to-end distributed pipeline; three tests may skip when ffmpeg is unavailable. CI must report those skips distinctly from executed checks.
- test_genesis_core_v09.py covers mandatory Decree/Authority, missing checkpoint, exact final artifact binding and retry blocking.
- GENESIS/production/cycle-212/test_intent_to_film_e2e_v1.py explicitly labels its end-to-end path as synthetic media. It is not proof of a real production film.
- GENESIS/production/cycle-212/test_engine.py verifies 212-step source parsing, fail-closed missing/duplicate IDs, source-bound evidence, output hashes, path escape and human-attestation fields. The human attestation is an auditable declaration, not cryptographic identity proof (also stated in the package README).
- Test file count alone does not establish coverage. Coverage mapping, mutation testing, branch coverage, property-based tests and real failure/restore tests remain to be collected.

## 7. Priority backlog additions
P0:
1. Keep production pause and freeze intact; do not run or release a real production episode without the existing required owner approvals.
2. Correct the duplicate L-29/L-30/L-31 limitation identifiers with an explicit crosswalk and uniqueness validation.
3. Repair required CI check semantics and PR/review enforcement from pass 6; test skipped jobs and non-agent branch names.

P1:
4. Reconcile README and CITATION.cff with the maintained target repository/version and actual tree counters.
5. Add a minimal reproducible developer/test environment specification and canonical test runner; inventory external tools and pin/verify versions.
6. Add contribution/support/conduct documentation if external contribution is intended.
7. Make security-setting claims evidence-based; verify private vulnerability reporting, secret scanning, push protection, Dependabot and code scanning in GitHub settings.
8. Add a test-to-capability traceability report, distinguishing tests executed, skipped, failed, and not run.
9. Add real Docker daemon and process-kill/restart/restore acceptance on an isolated test host; no production side effects.
10. Define durable binary-store retention, garbage collection, backup and replication policy before admitting production workers.

## 8. Revised audit coverage and confidence
- Complete recursive tree listing: 1,191/1,191 blobs, truncated=false.
- Python files: 283 enumerated.
- Test files: 141 enumerated (48 root + 11 AAPS + 82 GENESIS/production); NOT EXECUTED in this audit.
- Standard package/dependency/test configuration inventory: exact filename scan completed; none of the listed standard files found.
- Key project governance/architecture/migration documents: read selectively, not every Markdown file.
- Core runtime modules: selected files read statically; not all 283 Python modules.
- Production acceptance: read canonical gate and limitation registers; G5 remains BLOCKED in source of truth.
- Dynamic tests, full coverage, SAST, secret scan, dependency/license/SBOM, real Docker and restore drills: NOT RUN.
- Target main modifications: 0.
- Audit report updated on the separate account audit branch only.

## 9. Official GitHub guidance consulted
- Repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- Rulesets creation and configuration: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository
- Available ruleset protections, including PR reviews, Code Owner reviews, conversation resolution and code scanning: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- Dependency review: https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review


---

# Addendum — pass 8: live GitHub governance and required-check compatibility
Inspection date: 2026-12-23. Target: genesis-engine-project/genesis. Main SHA: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b.

## 1. Live repository facts (GitHub API)
- Repository is public, MIT-licensed, default branch main, issues and pull requests enabled.
- Main is protected. Active repository ruleset main-stream0-gate (ID 30273547) targets refs/heads/main, enforcement active, no bypass actors, current_user_can_bypass=never.
- Ruleset enforces non_fast_forward, deletion restriction, and strict required status checks: agent-pr-gate, selftest, integrity-contracts.
- Branch protection endpoint independently reports the same three required contexts, with GitHub Actions app ID 15368 as expected source.
- Ruleset does NOT require a pull request, approving review, Code Owner approval, conversation resolution, signed commits, deployment success or linear history. Main is protected against force-push/deletion and has required-check enforcement, but it is not PR/review governed.
- Repository metadata allows merge commits, squash and rebase, auto-merge; delete_branch_on_merge=false.
- Latest main commit is signature-verified by GitHub.
- Actions API returned 57 total runs for main. Latest three workflows on inspected main SHA (integrity contracts, pentad, genesis-v05-watch) completed successfully. Point-in-time result only.
- Workflows directory contains 16 YAML workflow files.
- Root CODEOWNERS and .github/CODEOWNERS both exist and differ. Root is only '* @rtynbirf'; .github version adds a stale genesis-v05 comment and repeats ownership of /.github/. GitHub recognizes CODEOWNERS in .github, root or docs; two copies create maintenance ambiguity. Keep one canonical .github/CODEOWNERS and remove root duplicate after confirming no tooling consumes it.
- .github/dependabot.yml exists and enables weekly GitHub Actions updates, but excludes major updates for checkout, upload-artifact and setup-python. These exclusions need a documented exception/review policy.
- LICENSE and SECURITY.md exist. CONTRIBUTING.md, CODE_OF_CONDUCT.md and SUPPORT.md are absent on current main.

## 2. P0: required-check path-filter mismatch risk
The active ruleset requires context integrity-contracts. Workflow .github/workflows/integrity-contracts.yml creates that check only for pushes/pull requests touching a specific paths allowlist (or manual dispatch). On an ordinary PR changing unrelated files, GitHub Actions may skip the entire workflow; a required check that is not reported remains pending and blocks merging. The workflow has no always-reporting lightweight job.
Recommended fix:
- Separate the always-on required check from the path-limited expensive suite. Create a small always-triggered workflow on pull_request and push to main that always reports a stable job named integrity-contracts (or rename the ruleset context consistently).
- Run a cheap contract/manifest validation on every PR. Gate expensive tests by changed paths within a job step, not by filtering out the entire workflow.
- Ensure all three required contexts are emitted on every PR targeting main, including documentation-only changes, agent/*, review/*, ordinary feature branches and bot updates.
- Test changed-path categories before changing required context names. Do not remove the required check to work around missing contexts.

## 3. P0: conditional agent PR gate
.apo-chemu-agent-pr-gate.yml defines selftest for every pull_request and agent-pr-gate only when github.head_ref begins agent/ or review/. This is a deliberate policy distinction, not necessarily a bug: non-agent PRs receive selftest and agent-pr-gate is skipped. However, the ruleset requires agent-pr-gate globally. Confirm GitHub treats the skipped job as acceptable in this exact configuration and ensure the workflow starts for all PRs. Add PR fixtures for ordinary branch, agent/* and review/* to prove each required context is success or skipped, never absent/pending.
The workflow has a bootstrap fallback: if checker is absent from base, it copies the PR's checker. This weakens the “agent cannot rewrite its own judge” property during bootstrap. Remove bootstrap mode after checker is merged into main, or fail closed when base copy is absent.

## 4. P0: pentad writes directly to protected main
.pentad.yml has contents: write and on main push/schedule/manual dispatch. It runs selftest, ticks state, then commits and pushes dm/ directly to main. Active main ruleset has no bypass actors and requires three status checks. A direct bot push does not use a PR and will not have the required checks for the new commit before push. The current successful run only proves that this particular tick did not fail; it does not prove that the branch write path can always publish changed dm/ state under the active ruleset.
Recommended safe design:
- Prefer bot branch + pull request for journal updates, with the same required checks, provenance and explicit CODEOWNER policy.
- If direct push is a deliberate architecture requirement, define a narrowly scoped, auditable GitHub App bypass actor in the ruleset, restrict it to this automation identity, and document why the append-only journal bot may bypass. Do not grant broad admin bypass.
- Add an integration test that makes a harmless dm/ change in a disposable test branch and verifies publication. Never test by mutating production main.
- Avoid 'git pull --rebase ... || true' masking a failed rebase before push; handle rebase failure explicitly, abort and emit nonzero failure.

## 5. P1: CODEOWNERS policy is not enforced
The .github/CODEOWNERS comment says owners are mandatory for review, but active ruleset has no required PR reviews or Code Owner review. CODEOWNERS provides ownership metadata, not enforcement. Either enable PR requirement + approval + Code Owner review, or correct the comment to say it is advisory. For a solo-maintained repository, self-approval is not meaningful; use explicit independent review/automation policy and documented exceptions. Protect .github/CODEOWNERS itself and sensitive paths (workflows, release policy, sandbox, authority, witness, CI gate) with real owners; do not invent team names.

## 6. P1: workflow sprawl and policy clarity
There are 16 workflows, including old v0.5 naming, subsystem suites and periodic jobs. This is not automatically wrong, but add docs/ci/WORKFLOW_CATALOG.md with workflow path, trigger, jobs/check contexts, scope, runtime, side effects, secrets/permissions, required status and owner. Enforce unique stable job names and required-check contract tests. Keep production workflows manual/approval-gated.

## 7. P1: workflow hardening positives and remaining checks
Positive: checkout and setup-python actions are pinned to full commit SHAs in inspected workflows; permissions are explicitly restricted in most CI workflows (pentad is a deliberate write exception); Dependabot monitors GitHub Actions weekly.
Still to inspect across all 16 workflows: third-party action provenance, least privilege, fork PR behavior, pull_request_target usage, untrusted expression interpolation, artifact retention, cache poisoning, environment protection, secret exposure, concurrency cancellation and pin freshness. This pass did not complete exhaustive workflow security review.
The genesis-v05-watch workflow runs broad suites (including Core v0.9 and distributed v0.9), but a green workflow is not evidence that every one of 141 enumerated test files ran. Report exact test commands/count per workflow and preserve skipped/unavailable distinctions.

## 8. Documentation correction / confirmed drift
- README top section still shows 343 files / 29 folders, genesis-v05 asset URLs, and title GENESIS v0.5. Update identity and metrics; generate counters automatically or remove volatile decorative counts.
- CITATION.cff still identifies genesis-v05, v0.5.0 and old repository URL. Preserve historical attribution, but add current citation metadata/version only when corresponding release is actually tagged.
- SECURITY.md references private vulnerability reporting as active route. The repository setting itself was not confirmed. Status remains UNKNOWN; do not claim enabled until settings prove it.
- LICENSE is MIT and present.
- Dependabot is weekly for GitHub Actions, with major updates ignored for three core actions. Record reason and review date for each exception.

## 9. Priority order
P0: (1) prove/fix always-reported required check contexts, especially integrity-contracts under path filters; (2) prove skipped agent-pr-gate behavior for non-agent PRs and remove checker bootstrap fallback after base contains checker; (3) resolve pentad direct-main push vs no-bypass active ruleset using bot PR or narrowly scoped documented bypass; (4) do not weaken ruleset or remove required checks.
P1: (5) enable PR/review/Code Owner enforcement or correct CODEOWNERS comments and document solo-maintainer governance; (6) consolidate duplicate CODEOWNERS; (7) add workflow catalog and contract test; (8) update README/CITATION identity and generated metrics; (9) add contribution/conduct/support docs if external collaboration is intended; (10) verify private vulnerability reporting, secret scanning, push protection, dependency review, code scanning and environment protection; (11) reassess ignored Dependabot major updates and pin maintenance.

## 10. Scope and confidence
- Live repository metadata, active ruleset, main branch protection and latest 15 workflow runs inspected through GitHub API.
- Latest main SHA signature verified; latest three workflow runs for that SHA: success.
- 16 workflow files enumerated; selected 5 workflows read in full, not all 16.
- Required-check mismatch: statically established path-filter risk; not reproduced with a real PR.
- pentad direct-write conflict: statically established design risk; no production push attempted.
- Settings for private vulnerability reporting, secret scanning, push protection, Dependabot alerts, code scanning and environment protection: UNKNOWN/not inspected.
- No target main files changed. Audit changes remain isolated to account audit branch.


---

# Addendum — pass 8: current main, fail-closed loop, Actions and repository governance
Inspection time: 2026-12-23 14:46 Europe/Berlin (GitHub commit timestamps UTC). Target main HEAD: `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`.

## 1. Main advanced since earlier audit snapshots
Recent main commits show active hardening, not a static codebase:
- `2e0704d`: GENESIS loop v0.1 added; its original commit explicitly stated that generated code was not sandboxed and used a scripted LLM for tests.
- `6357fea`: programmatic `run_loop()` now fails closed by default, before calling the LLM or executing checks; local execution requires explicit `allow_local_exec=True`. A regression test proves default BLOCKED, no LLM call and no criteria file creation.
- The latest commit is GitHub-verified (`verification.verified=true`, reason `valid`).
- The latest commit's Actions sample shows three workflow runs completed successfully: GENESIS integrity contracts, pentad and genesis-v05-watch. The integrity-contracts job's steps all succeeded, including compile, executable integrity/registry tests, normative law/constitution tests, independent Witness regression tests and the GENESIS loop law check.
- This is a scoped green result for this SHA and these workflows, not a complete 141-file test run, full CI history, production acceptance or proof of model quality.

## 2. Important newly confirmed repository protections
The current `main` branch metadata reports `protected=true` and `protection.enabled=true`. Required status contexts are:
`agent-pr-gate`, `selftest`, `integrity-contracts`.

An active repository ruleset exists:
- ID: `30273547`
- Name: `main-stream0-gate`
- Scope: `refs/heads/main`
- Enforcement: `active`
- Required checks: the same three contexts above
- Strict status-check policy: enabled
- Force-push and branch deletion: blocked
- Bypass actors: none; current user bypass is `never`

Correction to pass 7: do not describe the main branch as having no protection. It is protected and has an active ruleset. The verified gap is narrower: the ruleset currently contains only non-fast-forward, deletion and required-status-check rules. It does NOT require PR reviews, Code Owner approval, conversation resolution, signed commits, linear history, merge queue or deployment/environment gates. The ruleset's exact JSON was inspected. The branch-protection endpoint itself returned 403 to this integration, so unexposed settings beyond the branch metadata are UNKNOWN, not absent.

A notable policy mismatch remains: root and .github CODEOWNERS are duplicated, and their "mandatory review" wording overstates what the active ruleset enforces. GitHub only treats CODEOWNERS as mandatory when an administrator enables required reviews and Code Owner approval; a CODEOWNERS file alone routes review requests, it does not enforce approval.

## 3. CI state and interpretation
For latest main SHA:
- Actions API returned 57 total workflow runs on main; the 10 most recent sampled runs were completed successfully.
- The latest commit has three workflows in the recent run sample, all SUCCESS.
- The integrity-contracts job had all 11 listed steps successful.
- Combined legacy commit statuses endpoint returned no status objects; check-runs endpoint returned 12 completed successful check runs (multiple runs named genesis plus pentad and integrity-contracts).
- Required status contexts exist in ruleset, but this inspection does not prove that every required context is emitted on every relevant PR event or that every PR path triggers the same gate. Add a PR event matrix test: same-repo branch, agent/* branch, external fork, docs-only, workflow-only, cancelled/skipped job, rerun and stale-head update. A required check that is skipped or has a different name can create either a false block or a missing protection gap.

## 4. Security boundary of the new GENESIS loop
Static inspection of `genesis_loop_v01.py` and `docs/GENESIS_LOOP.md` confirms:
- The child runner executes generated code using Python `exec` in a subprocess.
- `resource.setrlimit` limits CPU and address space where available, but this is not filesystem, network, credential or host isolation.
- The CLI requires `--allow-local-exec`; programmatic callers separately require `allow_local_exec=True`.
- Default API behavior returns BLOCKED before LLM invocation and before contract checks. The new regression test covers this.
- Documentation explicitly says this flag is NOT a sandbox and directs untrusted execution to the digest-pinned fail-closed sandbox adapter.
This is a good fail-closed improvement, but local opt-in must remain limited to trusted code. Do not call this generated-code execution sandboxed.

Static inspection of `sandbox_worker_adapter_v01.py` shows it requires an immutable image reference of the form `name@sha256:<64 hex>`, an explicit allowlist, and rejects image mismatch. It binds a content-hashed output manifest and supports optional artifact-store publishing. This is source-level evidence only; real Docker daemon isolation/escape acceptance remains open in L-38.

## 5. Migration acceptance document has internal contradictions
The current `docs/migration/MIGRATION_ACCEPTANCE.md` contains:
- Compact G0–G7 matrix: G0–G4 PARTIAL, G5 BLOCKED, G6 ABSENT, G7 NOT_RUN.
- Detailed A–J matrix: A–E and G PARTIAL, F BLOCKED, H NOT_RUN, I PARTIAL in one section.
- A later "Attached-plan A–J gate mapping" says A/B/C/D/E/G/H PARTIAL, F BLOCKED, I NOT STARTED, J NOT RUN.
- Another section describes organization/repository creation and an agent PR gate, while the later section calls I NOT STARTED as a new-account transfer.
This is not necessarily a runtime bug, but it is a governance/documentation defect: "I" conflates repository hardening and account transfer. Split Gate I into I-a target repository governance and I-b independent account/source isolation; define a single canonical status table and have all summaries derive from it. Also clarify whether G6 is ABSENT or PARTIAL (the detailed table says PARTIAL, compact table says ABSENT) by defining whether "admission contract exists" counts as partial implementation or not.

## 6. Limitation register ID duplicates reconfirmed
The live `KNOWN_LIMITATIONS.md` contains duplicate identifiers:
- L-29 occurs twice (production pause and Polymath Docker sandbox).
- L-30 occurs twice (Core interrupted media run and Polymath strict-evidence default).
- L-31 occurs twice (Lex-Domus event hash metadata and Recovery v0.1 process restart).
The register has rows through L-43 but 43 unique-looking labels are not 43 unique identifiers. Preserve provenance with an old-ID + row-fingerprint → new-ID crosswalk; do not silently rewrite references. Add a CI parser that fails on duplicate IDs and checks all in-repo references resolve.

## 7. Repository organization — GitHub-conformant target
Official GitHub guidance was checked on 2026-12-23:
- A README plus license, citation, contribution guidelines and code of conduct help communicate project expectations.
- GitHub recommends Dependabot alerts, secret scanning, push protection and code scanning for repository security (where supported by plan and configuration).
- CODEOWNERS must be under .github/, root or docs; if multiple exist, GitHub uses the first in precedence order: .github/CODEOWNERS, then root, then docs. Keep exactly one canonical file at .github/CODEOWNERS.
- CODEOWNERS owners need write permission. To make approvals mandatory, enable required PR reviews and "Require review from Code Owners" in branch protection/rulesets.
- PR templates, issue templates, protected branches and rulesets standardize changes and enforcement.
- Dependency review can detect newly introduced vulnerable packages and license/dependency changes in PRs; make it a required check where available.

Concrete remediation:
1. Keep one canonical `.github/CODEOWNERS`; delete the root duplicate only in a reviewed PR after confirming identical coverage. Ensure every owner/team has write access and protect `.github/CODEOWNERS` itself.
2. Extend `main-stream0-gate` with at least one approving review, Code Owner review for protected paths, conversation resolution, and explicit stale-approval dismissal; consider signed commits and linear history according to maintainer workflow. Keep no-bypass for production-sensitive paths.
3. Ensure required checks are stable, emitted for all PR sources, and never accidentally skipped. Document exact check names and use a small required PR gate that aggregates optional jobs correctly.
4. Add PR template with intent, risk, changed contracts, evidence, tests, rollback, migration/limitation impact and production-pause acknowledgement. Add issue templates for bug, security report and feature proposal; do not route sensitive vulnerability details into public issues.
5. Add `CONTRIBUTING.md` with environment setup, canonical test commands, architecture map, test tiers, coding style, evidence format and PR workflow. Add `SUPPORT.md` and `CODE_OF_CONDUCT.md` if external contributions/support are intended.
6. Reconcile README passport, current repository identity, old genesis-v05 image/badge URLs, file/folder counts, version and release claims. Reconcile CITATION.cff with the maintained repository/version while preserving historical citation.
7. Verify repository settings for Dependabot alerts, secret scanning, push protection, code scanning, private vulnerability reporting and dependency graph. This audit cannot assert settings not exposed by the API.
8. Add dependency review, CodeQL or another supported SAST, secret scanning, SBOM/license inventory and artifact provenance. Scope scanners to the actual dependency/runtime model; no dependency manifest does not mean there are no external tools.
9. Add a canonical `pyproject.toml` or minimal environment specification only after deciding the Python support matrix. Define external tool versions for ffmpeg, ffprobe and Docker; do not add arbitrary runtime packages.
10. Add reproducible CI test tiers: fast unit, contract/property, integration, media/Docker sandbox, fault/recovery and release acceptance. Publish passed/failed/skipped/not-run counts separately.

## 8. Revised current-state percentages (scope-specific, not "product completion")
- Repository tree enumeration: 100% of the tree captured in pass 6 (1,191 blobs; not re-enumerated in pass 8).
- Test-file inventory: 141 test files counted, NOT EXECUTED as a complete suite.
- Latest-main workflow sample: 3/3 latest workflow runs SUCCESS; latest integrity-contracts job steps: 11/11 SUCCESS.
- Main protection: enabled; active ruleset 1/1 confirmed; required contexts 3; review/Code Owner enforcement absent from the ruleset JSON.
- Migration acceptance: no global product-completion percentage is defensible. Capability-level compact gates are still PARTIAL/BLOCKED/ABSENT/NOT_RUN.
- Production acceptance: BLOCKED by explicit production pause.
- Target main modifications made by this audit: 0.

## 9. Priority additions
P0:
1. Keep production pause; no production run/release based on this audit.
2. Fix duplicate L-29/L-30/L-31 identifiers via traceable crosswalk and uniqueness CI.
3. Resolve G6 and Gate I status contradictions in one authoritative acceptance register.
4. Ensure required PR checks run reliably on every PR class; do not assume latest push-green proves PR protection.

P1:
5. Add required PR and Code Owner review enforcement to the active main ruleset.
6. Remove duplicate CODEOWNERS file after reviewed canonicalization; ensure owners have write permissions.
7. Add PR/issue templates, CONTRIBUTING, support/conduct docs as appropriate.
8. Repair README/CITATION identity drift and old asset URLs.
9. Verify security feature settings and add supported scanners/dependency review/SBOM.
10. Execute full test matrix, real Docker isolation, process-kill recovery and independent restore acceptance on isolated non-production infrastructure.

## 10. Scope and confidence
- Current repo metadata, latest main commit, commit verification, branches/main protection metadata, active ruleset JSON, recent Actions sample and selected source/docs were read.
- Static review only for loop and sandbox adapter; no code was executed in this audit.
- Branch protection detailed endpoint returned 403; settings not exposed there remain UNKNOWN.
- Full Actions history, all workflow definitions, all open branches/PRs, all source-account repositories and security settings were not exhaustively audited in this pass.
- Latest green checks are scoped to the current commit and sampled workflows, not the entire test inventory or real production acceptance.
- Target main was not modified.


---

# Addendum — pass 8: live GitHub governance, PR gates and branch topology
Inspection date: 2026-12-23. Target repository: `genesis-engine-project/genesis`. Main SHA observed: `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`.

## 1. Live repository state
- Repository is public, MIT, default branch `main`; last push observed 2026-12-23 11:52:44 UTC; 21 open PRs.
- Recursive tree at the observed main SHA: 1,191 blobs and 83 directories (1,274 tree entries; not truncated).
- 51 branches returned by the first 100-branch page: 1 main, 1 audit branch, 1 Dependabot branch, 3 governance branches, 45 agent branches (classification from returned names). All 51 API branch entries report `protected=false`; protection is provided by the repository ruleset for main, not by classic per-branch protection.
- 15 workflow files exist under `.github/workflows/`.
- One active repository ruleset, `main-stream0-gate`, targets only `refs/heads/main`, with enforcement active and no bypass actors.
- Recent main Actions sample: latest `GENESIS integrity contracts`, `pentad`, and `genesis-v05-watch` runs completed successfully at SHA prefix `6357fead`. This is a sampled CI result, not a full test-suite result.

## 2. P0 governance defect: ruleset does not require pull requests or reviews
The active ruleset contains only:
- block non-fast-forward updates;
- block branch deletion;
- require status checks `agent-pr-gate`, `selftest`, `integrity-contracts` with strict up-to-date policy.

It does **not** contain `pull_request` requirement, minimum approving reviews, Code Owner approval, stale-review dismissal, approval by someone other than the last pusher, or conversation resolution. This is a material mismatch with `.github/CODEOWNERS`, whose comment says owners are mandatory for review. A CODEOWNERS file does not itself enforce review; GitHub requires a corresponding branch rule/ruleset setting. The classic branch-protection endpoint returned 403 to this integration, so no additional classic protection is claimed.

Recommended remediation:
1. Add `pull_request` required rule for main.
2. Require at least one approval from someone other than the last pusher (or two approvals if project staffing supports it); dismiss stale approvals after new commits.
3. Enable require Code Owner review, and require all review conversations resolved.
4. Keep required checks, but validate their trigger semantics as described below.
5. Define explicit bypass policy; current ruleset has no bypass actors, which is fail-closed but may need a documented emergency path.

## 3. P0 CI defect: required check can be absent on a legitimate PR
The ruleset requires `integrity-contracts`. The workflow `.github/workflows/integrity-contracts.yml` is path-filtered for both `push` and `pull_request` to a narrow set of integrity-related paths. Live PR #48 (`agent/capability-passport-gate-v01` → `main`) changes `capability_acceptance_v01.py`, tests and migration/architecture documents, but does not touch the integrity workflow's path list. Its check-runs contain `selftest`, `agent-pr-gate` and two `genesis` runs, but **no `integrity-contracts` check**. The combined status is pending. This is consistent with the required check not being emitted for that PR and can block merge even though the other PR checks are green.

Remediation options:
- Best: create a small always-triggered required workflow (e.g. `required-checks.yml`) on every `pull_request` to main, with stable job names. It should aggregate the relevant path-filtered workflows and explicitly treat non-applicable suites as a successful, visible `skipped/not-applicable` result.
- Or remove `integrity-contracts` as a global required check and replace it with a stable aggregator that knows when the integrity suite is required.
- Do not rely on a path-filtered workflow as a universally required check unless every PR is guaranteed to emit that check.
- Test PRs touching unrelated files, integrity files, workflow files, docs only, and non-`agent/*` source branches.

## 4. Branch and PR topology needs governance
There are 51 branch refs and 21 open PRs. Several PRs are intentionally stacked (e.g. #52 → #51 → #50 and #45 → #43), while others target main. This is not automatically wrong, but it creates merge-order and review-dependency risk.

Recommended:
- Document stacked-PR policy and base-branch dependency graph.
- Mark every PR with `depends-on` / `blocked-by` metadata and a clear merge order.
- Add an automated stale-branch report (last commit date, PR link, ancestor/descendant relation, merged/closed status).
- Delete merged branches automatically; close abandoned branches only after preserving provenance.
- Add labels for `stacked`, `needs-independent-review`, `production-blocked`, `audit-only`.
- Never merge a child PR before its base PR is merged/rebased and its evidence is regenerated.

## 5. Confirmed metadata/structure drift (reconfirmed live)
- README's opening passport still says 343 files / 29 folders / 188 commits / last updated 2026-12-16 / 1 release, and identifies the project as GENESIS v0.5 and references `rtynbirf/genesis-v05`. The live main tree has 1,191 blobs and 83 directories. The README opening identity and counters are stale.
- CITATION.cff still identifies `genesis-v05`, version `0.5.0`, date `2026-11-28`, and the old repository URL.
- Root `CODEOWNERS` and `.github/CODEOWNERS` both exist. Keep `.github/CODEOWNERS` as the canonical GitHub-recognized location and remove the duplicate only after confirming no project-specific tooling reads it. Add ownership for the canonical file itself (already `/.github/`).
- `.github/dependabot.yml` exists and configures weekly GitHub Actions updates, with major-version ignores for checkout, upload-artifact and setup-python. This is a positive control; it is not evidence that dependency graph, Dependabot alerts, security updates, secret scanning, push protection or code scanning are enabled.
- `SECURITY.md` exists and directs users to Private vulnerability reporting, but the repository setting could not be verified via available integration permissions. State remains UNKNOWN.

## 6. Production and limitation register check
At the current main SHA, `KNOWN_LIMITATIONS.md` contains 46 table rows; identifiers L-29, L-30 and L-31 each appear twice. This confirms the duplicate-ID defect previously reported. The file's row count (46) is not the number of unique limitations (43). A uniqueness validator is warranted.
`MIGRATION_ACCEPTANCE.md` still states G0–G4 PARTIAL and G5 BLOCKED, G6 ABSENT, G7 NOT_RUN. No evidence in this pass authorizes resuming real production.

## 7. Priority actions updated
P0:
1. Amend main ruleset to require PRs and independent approvals, Code Owner reviews and resolved conversations.
2. Replace path-filtered required status check `integrity-contracts` with a stable always-emitted aggregator or equivalent.
3. Correct duplicate limitation IDs with a non-destructive crosswalk and uniqueness test.
4. Keep production pause and freeze in force until the existing owner approvals and production gates are satisfied.

P1:
5. Reconcile README passport and CITATION.cff with the maintained project identity and current tree; preserve historical v0.5 provenance.
6. Establish stacked PR dependency/merge policy and branch cleanup automation.
7. Verify repository security settings with an admin-capable path: dependency graph, Dependabot alerts/security updates, secret scanning, push protection, code scanning, private vulnerability reporting.
8. Add workflow coverage for all change classes and ensure required checks have stable names and always report.
9. Document a single canonical source of truth for CODEOWNERS; remove duplicate only after confirming consumers.
10. Add reproducible CI/test environment and test-to-capability evidence.

## 8. Evidence limits
- Live repository metadata, branch list, active ruleset JSON, recent workflow runs/jobs, open PR list, PR #48 file list/check-runs, README, CITATION, CODEOWNERS, Dependabot, SECURITY, migration acceptance and limitations were inspected.
- Classic branch-protection endpoint returned HTTP 403; settings not exposed by the active integration are UNKNOWN.
- Security and analysis toggles are not exposed by the available integration; do not infer them from files.
- 51 branches and 21 PRs are the observed first-page/current snapshots, not a historical census.
- No source repository changes were made. Only the separate account audit report branch was updated.


---

# Addendum — pass 9: full workflow-definition review and CI security posture
Inspection date: 2026-12-23. Target main SHA: `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`.

## 1. Scope completed
All 15 files in `.github/workflows/` were fetched and inspected for triggers, path filters, explicit permissions, action SHA pins, dependency installation, credential persistence, concurrency, error handling and write operations. The 15 names are:
`aaps-commons-integration.yml`, `aaps-cycle-registry.yml`, `aaps-genesis-integration.yml`, `aaps-singulyar-integration.yml`, `aaps-source-drift.yml`, `apo-chemu-agent-pr-gate.yml`, `apo-chemu-production-validation.yml`, `full-cycle-1585-validation.yml`, `genesis-v05-watch.yml`, `integrity-contracts.yml`, `invariant-witness.yml`, `pentad.yml`, `production-cycle-212.yml`, `source-account-audit.yml`, `stream0-closeout.yml`.

All explicit third-party `uses:` action references inspected are full commit-SHA pins. This is a positive control. Most workflows explicitly set read-only `contents: read`; the two write workflows are identified below.

## 2. P0/P1 findings from workflow review

### P1 — write-capable Pentad workflow operates on main
`.github/workflows/pentad.yml` grants workflow-level `contents: write`, checks out with default credential persistence, then commits generated `dm/` state and pushes directly to `$GITHUB_REF_NAME` (main). It also runs on a schedule and manual dispatch, not just code-change CI.

Risks:
- a scheduled automation has write credentials available for its full job;
- direct main mutation complicates immutable review/audit expectations;
- retry loop ignores `git pull --rebase` failure (`|| true`) and can proceed with an unresolved or stale rebase state;
- the workflow has no explicit job-level permission reduction or dedicated narrowly scoped GitHub App identity.

Remediation:
1. Prefer generate-only workflow plus artifact, then a PR for journal updates.
2. If direct append is an explicit design requirement, isolate the write job after all read-only tests; use a dedicated GitHub App token with only required repository/content permissions and an explicit path/branch policy; document ruleset bypass behavior.
3. Set `persist-credentials: false` on checkout steps that do not need authenticated Git operations; inject a short-lived token only in the final write step.
4. Replace `git pull --rebase ... || true` with fail-closed error handling, explicit rebase abort on conflict, bounded retry, and post-push verification.
5. Add concurrency and idempotency tests for simultaneous scheduled/manual invocations.

### P1 — source-account audit is read-only against source account, but writes into target repository
`.github/workflows/source-account-audit.yml` calls the source inventory tools with GET-only semantics as documented, but its final step commits the resulting snapshot into the target repository branch. The workflow grants `contents: write`, `actions: read`, `issues: read`, `pull-requests: read`, `security-events: read`; it pushes directly to the triggering branch. The snapshot persistence step has `continue-on-error: true`, so snapshot-commit failure can be hidden while the workflow continues to artifact upload.

This is not source-account mutation, but the phrase "read-only audit" can be misunderstood as no writes anywhere.

Remediation:
1. Clarify naming/docs: source-account API access is read-only; target-repository snapshot persistence is a separate write action.
2. Split discovery and persistence into separate jobs; keep discovery read-only and persistence least-privilege.
3. Make persistence failure visible as a warning output or separate non-blocking job conclusion; do not silently mark snapshot publication complete.
4. Use a dedicated bot identity and branch/PR workflow; disable credential persistence until the publish step.
5. Reassess whether `security-events: read` and the other read scopes are needed by the actual scripts.

### P1 — production validation installs floating package versions
`.github/workflows/apo-chemu-production-validation.yml` runs `pip install numpy Pillow` without version constraints or a lock/hash file. This makes the same commit's environment time-dependent and weakens reproducibility.

Remediation: use a checked-in, platform-appropriate lock/constraints file with pinned transitive dependencies and hashes; install with `--require-hashes` where practical; record Python and runner versions; update dependencies via reviewed Dependabot PRs.

### P1 — agent PR gate has a bootstrap self-judge fallback
`.github/workflows/apo-chemu-agent-pr-gate.yml` normally loads `agent_pr_gate.py` from the PR base branch, preventing an agent from changing its own judge. If that file is absent from base, it falls back to copying the checker from the PR head and emits a warning.

This is understandable as a one-time bootstrap, but it creates a self-validation window while the base lacks the trusted checker.

Remediation: once the base branch contains the canonical checker, remove the fallback and fail closed if the base copy is absent. Until then, protect the bootstrap PR with independent human review and a pinned checker from a separate trusted ref.

### P2 — workflow validation does not yet prove whole-repository coverage
Many workflows are intentionally path-filtered, which is efficient. However, the ruleset globally requires a path-filtered check name (`integrity-contracts`), already shown to be absent on PR #48. A stable always-triggered aggregator is required. Also test that edits to workflow files, dependency manifests, shared utility modules, test helpers and docs trigger the intended validation.

### P2 — checkout credential persistence is default
Read-only workflows mostly declare `contents: read`, and all third-party actions are SHA-pinned, both good. Still, checkout's persisted token is unnecessary in jobs that never push or fetch authenticated resources. Set `persist-credentials: false` for all non-writing jobs to reduce token exposure to later scripts/actions.

## 3. Recent Actions evidence, correctly interpreted
Latest observed main runs at 2026-12-23 05:30:45Z / SHA prefix `6357fead`:
- `GENESIS integrity contracts`: completed SUCCESS.
- `pentad`: completed SUCCESS.
- `genesis-v05-watch`: completed SUCCESS.

Additional completed runs at 2026-12-22 23:45:22Z / SHA prefix `3852a2c0`:
- `А ПОЧЕМУ? — production validation`: SUCCESS.
- `GENESIS full production cycle — 1,585 item integrity`: SUCCESS.
- `AAPS GENESIS read-only integration`: SUCCESS.
- `AAPS reconstructed cycle registry validation`: SUCCESS.
- `AAPS source artifact drift gate`: SUCCESS.
- `production-cycle-212`: SUCCESS.
- `GENESIS integrity contracts`: SUCCESS.
- `GENESIS STREAM-0 closeout contract`: SUCCESS.

Important interpretation: `apo-chemu-production-validation.yml` intentionally treats a validator exit code of 1 as expected work-in-progress if the evidence/configuration check reports zero violations; therefore a green workflow does not imply all production release gates are PASS. Likewise, a successful registry/contract workflow proves the checked invariants and tests passed, not that an end-to-end production output has been delivered. Preserve production pause until acceptance matrix says otherwise.

## 4. Positive controls
- All 15 workflows were enumerated; all explicit third-party action references inspected use full commit SHAs.
- Most workflows declare `contents: read`.
- Several workflows use explicit timeouts, concurrency groups and fail-closed tests.
- `aaps-commons-integration.yml` pins the external COMMONS dependency to a commit hash.
- `production-cycle-212.yml` uses `persist-credentials: false` on checkout.
- `genesis-v05-watch.yml` contains a broad contract/regression sequence and uses a read-only contents permission.
- Multiple workflows separate syntax/contract validation from production completion status.

## 5. Updated quantitative progress (audit work, not product readiness)
- Workflow file inventory: 15/15 (100%).
- Static workflow-definition review: 15/15 (100%).
- Recent workflow run sample: 30 latest run records reviewed; selected job summaries checked.
- Full execution of every test file across the repository: NOT DONE.
- Full semantic review of all 283 Python files: NOT DONE.
- Full security scan / runtime adversarial test campaign: NOT DONE.
- Product/production readiness percentage: NOT ESTABLISHED.

Do not convert the 100% workflow-definition review into a 100% repository audit or product-readiness claim.

## 6. Next actions
P0:
1. Fix required-check path-filter mismatch with stable always-emitted aggregator.
2. Add PR/review/Code Owner/conversation-resolution rules to main ruleset.
3. Fix duplicate limitation identifiers and add CI uniqueness validation.

P1:
4. Redesign Pentad write path or isolate and harden its write job.
5. Split source-account discovery from snapshot persistence and expose publication failures.
6. Pin/lock production validation dependencies.
7. Remove agent PR gate bootstrap fallback after trusted checker is present in base.
8. Set `persist-credentials: false` in non-writing workflows.
9. Add workflow trigger matrix tests and PR fixture matrix.
10. Verify security feature settings via an admin-capable integration; current unknowns remain unknown.

No changes were made to the target GENESIS repository in this pass. Only the separate audit report branch is updated.


---

# Addendum — pass 10: architecture-to-code traceability and runtime maturity
Inspection date: 2026-12-23. Target: `genesis-engine-project/genesis`, branch `main`.

## 1. Evidence reviewed
Read the target architecture baseline, constitution, README, TODO, KNOWN_ISSUES, 3.1 evaluation, and implementation/test files:
- `intent_runtime_v08.py` / `test_intent_runtime_v08.py`
- `planner_v06.py` / `test_planner_v06.py`
- `runtime_v06.py` / `test_runtime_v06.py`
- `independent_witness_v01.py` / `test_independent_witness_v01.py`
- `worker_admission_v01.py` / `test_worker_admission_v01.py`
- `witness_v05.py`

This is source review, not a local execution of the complete test suite. No claim is made that every test file was executed.

## 2. Positive implementation evidence
- Intent runtime compiles a typed intent, blocks capability gaps, checks required approval labels, runs the DAG, and returns requested artifact records only when the runtime status is ACCEPTED.
- Planner v0.6 builds a dependency DAG, validates intent/project brief fields, tracks required approvals, and emits explicit BLOCKED plans for missing capabilities/invalid graph states.
- Runtime v0.6 supports parallel frontiers, retries, cancellation propagation, output contract checks, content-addressed artifacts, provenance/lineage, cache fingerprints and recovery replanning.
- ArtifactRegistry supports optional durable local persistence via JSON snapshot, atomic replace, content/provenance hash checks, lineage checks and task cache reload. Execution journal supports append+flush+fsync when a journal path is supplied.
- Independent Witness v0.1 recomputes event-chain hashes, rejects unknown event fields and timestamp regressions, binds release to manifest/run/artifact hashes, requires external checkpoint verification for PASS, and returns PARTIAL when the external checkpoint is unavailable.
- Worker admission validates candidate provenance, sandbox limits, test evidence, authority scope/expiry, a trusted policy, a real signature-verifier callback, and distinct producer/verifier identities. Missing policy blocks; missing verifier is UNAVAILABLE.
- The constitution explicitly rejects self-certification and treats unknown/missing evidence as non-PASS.

## 3. Newly identified documentation and product gaps

### P1 — architecture baseline is stale relative to implemented modules
`GENESIS_ENGINE_ARCHITECTURE_TARGET_v1.md` still says the README and inspected source do not establish the universal planner, DAG scheduler, artifact registry, recovery engine, etc. as existing; it maps only the earlier v0.5 components. The same repository now contains v0.6 planner/runtime, v0.8 intent integration, media adapters, distributed v0.9 and independent witness modules, documented elsewhere.

Impact: contributors and auditors cannot determine current architecture, authoritative module, maturity, or replacement/deprecation status. This can cause duplicate implementations and incorrect readiness judgments.

Remediation: keep the target architecture document as a target, but add a dated implementation-status matrix: capability → canonical module → API/schema version → test(s) → CI workflow → evidence → limitations → status (implemented/prototype/production-validated/deferred). Remove stale present-tense statements or label them historically.

### P1 — KNOWN_ISSUES conflicts with TODO on durable persistence
`KNOWN_ISSUES.md` says the runtime registry and task cache live only in memory and there is no durable recovery after restart. `TODO.md` marks durable local registry/resume as complete and describes JSON snapshot, hashes, lineage, cache persistence and JSONL journal.

Code confirms a nuanced state: `ArtifactRegistry(storage_dir=...)` supports local durable JSON persistence, but persistence is optional. `intent_runtime_v08.execute_intent` defaults to `ArtifactRegistry()` without storage_dir and journal_path defaults to None. Therefore the default one-call path is in-memory; durable local resume exists only when explicitly configured. Cross-host durable leases/queues/shared-store locking remain TODO.

Remediation: replace binary statements with a deployment matrix:
- default intent runtime: in-memory unless caller injects configured registry/journal;
- optional local durability: implemented, needs crash/restart tests under filesystem fault injection;
- shared/distributed durability: not implemented/validated;
- production persistent store and multi-host recovery: not established.
Add integration tests proving restart recovery using the public intent API, not only direct ArtifactRegistry tests.

### P1 — generic runtime approval evidence is a string-set, not a verified authority envelope
`ExecutionEngine.execute` checks `required_approvals` against `approval_evidence: set[str]`. This verifies that labels are present, but does not itself validate principal identity, signature, expiry, action scope, revocation or binding to the exact intent/plan/artifact. The separate `worker_admission_v01.py` has stronger policy/signature callback validation, but this is not the same as generic runtime release authority.

Remediation: define a typed signed ApprovalEvidence envelope bound to intent_id, plan_hash, action, artifact hash, principal, role, scope, issued_at, expires_at, policy_version and nonce. Verify signature, trusted key, revocation and expiry in a dedicated authority service at the point of action. Treat plain string labels only as test fixtures, never production authority.

### P1 — planner/runtime acceptance is not equivalent to independent product release
`intent_runtime_v08.execute_intent` can return ACCEPTED when the runtime has accepted the graph and requested outputs exist in the registry. That is a useful execution contract, but it does not automatically invoke `independent_witness_v01.verify_final_release`, prove external checkpoint availability, or satisfy human/rights/artistic approval for media release.

Remediation: use distinct verdict fields: PLAN_READY, EXECUTION_ACCEPTED, ARTIFACT_VERIFIED, AUTHORITY_VERIFIED, PRODUCT_ACCEPTED, RELEASE_AUTHORIZED. Wire final release only through a composite gate that checks each required independent evidence source. Do not overload ACCEPTED.

### P1 — optional persistence is not yet a production durability guarantee
The local registry writes JSON via temporary file and `os.replace`, but durability depends on the configured path/filesystem and the code does not show a shared-store transactional lease model. The JSONL journal uses fsync but does not by itself establish atomic coupling between event append, artifact publication, and task state transition.

Remediation: test power-loss/crash at each write boundary; fsync containing directory after replace where required; define recovery of torn JSONL tail; add schema migrations and backup/restore drills; use transactional DB/object store plus lease fencing tokens for multi-process/multi-host deployment.

### P2 — test fixtures are not representative end-to-end validation
The reviewed unit tests often use lambda workers and synthetic dictionaries. They prove useful state/contract properties, not real provider behavior, quality, rights, latency, cost, or full production delivery. Existing README commands include integration and real-media test suites, but no complete local execution was performed in this audit.

Remediation: build a hermetic acceptance suite with recorded provider fixtures, contract tests against actual adapters, synthetic media with seeded faults, end-to-end run manifest, and repeatability checks. Report unit, integration, system, adversarial and production-evidence coverage separately.

### P2 — README repository passport is stale
README advertises the old project identity `GENESIS v0.5`, image URLs under `rtynbirf/genesis-v05`, and a passport count of 343 files / 29 folders / 188 commits updated 2026-12-16. Prior current-tree inventory on this audit recorded 1,191 files / 83 directories, and the repository now includes multiple later-generation subsystems. This makes the landing page materially misleading as a current repository guide.

Remediation:
1. Rewrite top-level title/description to current canonical repository identity and purpose.
2. Replace hardcoded counts with an automated badge/report generated from the current default branch or remove counts.
3. Replace external image references if they point to the old repository and verify they render.
4. Add a concise status panel: current stable baseline, prototype modules, deferred work, production pause, tested commands, known limitations.
5. Link to CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, SUPPORT, architecture map and release evidence.
6. Move historical v0.5 narrative to `docs/history/` or retain it under a clearly labelled history section.

## 4. Quantitative audit progress — separate scopes
- GitHub Actions definitions: 15/15 statically reviewed (100% of this file set).
- Core architecture / constitution / TODO / known issues: reviewed.
- Selected core runtime/planner/intent/witness/admission source files: reviewed.
- Full 283-file semantic code review: NOT DONE.
- Full 141-test execution: NOT DONE.
- Crash/fault-injection and adversarial runtime campaigns: NOT DONE.
- Complete production end-to-end acceptance: NOT DONE.
- Product readiness percentage: NOT ESTABLISHED.

Do not state "repository audit 100%" from these scoped completions.

## 5. Priority backlog
P0:
1. Publish one canonical architecture/implementation map and resolve contradictory status statements.
2. Separate execution ACCEPTED from independently verified product acceptance and release authorization.
3. Replace generic production approval string-set with signed, scope-bound authority evidence.

P1:
4. Make durability configuration explicit in the intent runtime API and test restart/resume end-to-end.
5. Resolve KNOWN_ISSUES/TODO contradiction and document default-vs-optional-vs-distributed persistence.
6. Update README and automate its repository passport.
7. Add crash consistency, torn-journal, duplicate delivery, stale lease and concurrent writer tests.
8. Add a composite final-release gate binding exact artifact hashes, independent witness, external checkpoint and human/rights approvals.

P2:
9. Create integration test fixtures for actual media/provider adapters.
10. Add mutation testing, property-based DAG/state-machine tests, dependency invalidation tests and test coverage mapping.
11. Publish SBOM, build provenance and artifact attestations as release evidence.
12. Establish reproducible dependency lock/constraints and scheduled dependency maintenance.

## 6. Changes made
Only this separate audit report branch was targeted. No production code, ruleset, main branch, PR, workflow, production pause, or release setting was modified by this pass.


---

# Pass 11 — GitHub repository structure, community health, ownership and governance (2026-12-23)

## Scope and evidence
Inspected the live `genesis-engine-project/genesis` default branch `main` via GitHub API. Tree response was complete (`truncated=false`), at commit `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`.

Inventory:
- 1,191 tracked files; 83 directories.
- 116 files directly at repository root; 89 of those are Python files.
- 283 Python files total; 141 files matching the repository's `test*.py` naming convention.
- 487 Markdown files; 73 files under `docs/`.
- 240 JSON files; 88 WAV files; 10 MP4 files.
- GitHub repository API reports size 217,497 KB.
- 17 tracked files are larger than 5 MiB; largest inspected asset is 37.72 MiB.

## P1 — repository root is an overloaded application namespace
89 Python files are directly in the root, including production modules, compatibility generations, CLI entry points, validators and 50+ test modules. This makes import boundaries, supported public API, ownership and test discovery harder to reason about. A `docs/` tree already exists, but the code/test separation is not consistently applied.

Recommended target layout (illustrative; do not bulk-move without import and workflow migration):
```text
src/genesis/                 # supported import package and production code
tests/unit/                  # isolated unit tests
tests/integration/           # provider/runtime integration
tests/system/                # end-to-end workflows
tests/fixtures/              # deterministic synthetic fixtures
docs/architecture/           # current architecture and capability map
docs/decisions/              # ADRs and accepted design decisions
docs/operations/             # runbooks, recovery, release procedures
docs/security/               # threat model and security controls
examples/                    # runnable examples, no production secrets
scripts/                     # developer and CI utilities
artifacts/                   # only small, explicitly versioned evidence
GENESIS/production/           # governed production project data, if intentionally versioned
```
Migration sequence: introduce packaging metadata and stable imports first; add tests against both old and new import paths; move one module family at a time; update all 15 workflows, scripts, docs, and agent instructions; enforce import/test discovery in CI; only then remove compatibility shims. Keep domain production assets separate from engine source.

## P1 — GitHub community-health entry points are incomplete
Confirmed absent on `main`: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md`, `.github/pull_request_template.md`, and `.github/ISSUE_TEMPLATE/` (directory lookup returned 404). Existing: `README.md`, `LICENSE` (MIT), `SECURITY.md`, `CITATION.cff`, `CHANGELOG.md`, Dependabot config, workflows.

Remediation:
1. Add `CONTRIBUTING.md`: supported Python versions, environment setup, test tiers/commands, formatting/type/lint checks, branch naming, commit/PR rules, evidence expectations, release process.
2. Adopt and enforce a real `CODE_OF_CONDUCT.md` with an accountable contact and enforcement path.
3. Add `SUPPORT.md` with supported channels, what belongs in Issues vs Discussions, response expectations and unsupported-use notice.
4. Add issue forms for bug, security (private reporting only), feature and documentation; add config with contact links and blank-issue policy.
5. Add a PR template requiring problem/impact, scope, risk, tests and exact run SHA, migration/rollback, security/data implications, documentation and checklist.
6. Confirm GitHub Private Vulnerability Reporting is enabled; a SECURITY.md link alone does not prove the feature is enabled.

## P1 — CODEOWNERS currently gives no meaningful subsystem separation
Both root `CODEOWNERS` and `.github/CODEOWNERS` exist. GitHub prefers `.github/CODEOWNERS`, so the root file is redundant/ignored for ownership resolution. The active file assigns `* @rtynbirf` and `/.github/ @rtynbirf`; every subsystem has the same single owner. This is valid syntax if the account has write access, but does not create independent review or reduce the single-maintainer/bus-factor risk.

Remediation:
- Keep one canonical `.github/CODEOWNERS`; remove the redundant root copy after validating consumers.
- Define ownership by subsystem: engine/runtime, media/providers, distributed execution, security/release, CI/workflows, docs and production assets.
- Use GitHub teams where available; ensure every listed owner has write access.
- Add an explicit self-ownership line for `.github/CODEOWNERS`.
- Configure required CODEOWNER approval in branch protection/rulesets if the repository's plan and workflow support it; test a PR to verify review is requested and required.
- Do not invent teams or reviewers: map only actual maintainers with authority.

## P1 — active main ruleset protects status checks but does not itself require PR review
Observed active ruleset `main-stream0-gate` targets `refs/heads/main`, disallows non-fast-forward updates and branch deletion, and requires strict status checks `agent-pr-gate`, `selftest`, `integrity-contracts`. It has no bypass actors and current user bypass is `never`. Branch metadata also reports `main` as protected and lists those three required checks.

The branch-protection detail endpoint returned 403 (integration lacks permission), so required approving-review count, stale-review dismissal, conversation resolution, signed-commit requirement and admin enforcement could not be independently confirmed. Do not treat these as verified.

Remediation:
- Inspect branch protection settings with repository admin access.
- Require PR before merge; at least one independent approval (two for security/release-critical changes if staffing permits); dismiss stale approvals; require resolution of review conversations; require CODEOWNER review for protected paths.
- Keep strict required checks and add deterministic test/lint/type/security/dependency-review checks only after they are stable and consistently reported.
- Prevent force pushes and deletion; document any emergency bypass and require an auditable post-incident review.
- Ensure required check names are unique and emitted by trusted workflows on the exact commit SHA.

## P1 — README is stale and contradicts the current repository inventory
The live README still presents the project as `GENESIS v0.5`, references assets under `rtynbirf/genesis-v05`, and displays 343 files / 29 folders / 188 commits, updated 2026-12-16. The inspected live tree has 1,191 files / 83 directories and includes v0.6-v0.9 runtime, distributed and witness modules. This is a material mismatch for contributors and users.

Remediation: make the README a current landing page, not a versioned historical scrapbook. State supported status (experimental/prototype/production), installation, one canonical quickstart, tested commands, limitations, security/reporting, contribution links, architecture map and release evidence. Move v0.5-specific narrative to `docs/history/`. Generate repository statistics in CI or remove them; do not maintain manual counts.

## P2 — .gitignore is too small for a Python engineering repository
Current file contains only `__pycache__/` and `*_run.txt`. Add justified patterns for bytecode, virtual environments, pytest/mypy/ruff caches, coverage outputs, build/dist/egg-info, local env files, editor/OS files and temporary media/render outputs. Use allow-lists/negation for intentional tracked fixtures and evidence; first audit existing tracked files so a new ignore rule does not hide required artifacts.

## P2 — media binaries need a versioning policy
The tree contains 88 WAV and 10 MP4 files; 17 files exceed 5 MiB, with a 37.72 MiB MP4 as the largest observed. This is not a current GitHub hard-limit violation (no inspected file exceeds 50 MiB), but binary churn can inflate clone/fetch/history costs.

Remediation: classify each binary as source asset, immutable release deliverable, reproducible generated output, or test fixture. Keep small deterministic fixtures in Git; use Git LFS for large source media that must be versioned; use GitHub Releases or object storage for generated/release binaries, with SHA-256 manifests and provenance retained in Git. Before moving existing files to LFS, plan history migration, bandwidth/storage costs and contributor setup. Never delete or rewrite production asset history casually.

## P2 — Dependabot is configured only for GitHub Actions
The current `.github/dependabot.yml` schedules weekly GitHub Actions updates and ignores selected major updates. This is appropriate for workflow dependencies but does not demonstrate Python dependency update coverage. Determine the canonical Python dependency mechanism first (requirements/constraints/pyproject/lockfile); then enable Dependabot for that ecosystem and add reproducible lock/constraints and CI validation. Avoid unbounded `pip install` in workflows.

## Positive findings
- MIT LICENSE and CITATION.cff are present.
- SECURITY.md exists.
- Dependabot is enabled for GitHub Actions.
- 15 workflows exist and had been statically reviewed in Pass 9.
- `main` is protected; the active ruleset has strict required status checks and no bypass actors.
- Docs are already partially categorized into architecture, assurance, decisions, engineering, governance, migration, principles, provenance and security. Preserve and strengthen this work rather than flattening it again.
- Recent workflow history endpoint returned 3,231 runs; the 10 latest listed runs included nine successful completions and one cancellation. These are historical workflow outcomes, not proof that every required check passed on the current main SHA or that product release is ready.

## Updated audit coverage statement
- Repository tree inventory: complete for the API tree snapshot (1,191 files, 83 directories; not a semantic review of every file).
- GitHub repository metadata, active ruleset, main branch protection metadata, CODEOWNERS, Dependabot, README, SECURITY and AGENTS: inspected.
- Community-health file presence checks: completed for CONTRIBUTING, CODE_OF_CONDUCT, SUPPORT, PR template and issue template directory.
- All 15 workflow definitions: statically reviewed in prior pass.
- Full semantic review of 283 Python files: NOT DONE.
- Execution of all 141 identified test files: NOT DONE.
- Branch-protection review details: NOT VERIFIED (403 access restriction).
- Full Git history size/churn and Git LFS suitability: NOT fully analyzed.
- Overall product/repository readiness percentage: NOT ESTABLISHED.

## New priority backlog
P0:
1. Preserve protected main and establish verified PR/review/CODEOWNER enforcement; do not weaken existing gates.
2. Reconcile current README and capability/status claims with the implementation and evidence.

P1:
3. Add missing community-health files and issue/PR templates.
4. Replace the flat root module/test namespace with a staged, import-safe package/test layout.
5. Make CODEOWNERS subsystem-specific and require independent reviews for critical paths.
6. Confirm branch protection details with admin access; record exact policy and test it with a controlled PR.
7. Define media asset lifecycle and Git LFS/object-storage policy.

P2:
8. Expand .gitignore safely; establish Python dependency metadata/lock and Dependabot coverage.
9. Add CI checks for CODEOWNERS syntax, required docs, markdown links, test discovery, import boundaries, repository inventory and large-file policy.
10. Generate README badges/inventory from trusted workflow output bound to the exact commit SHA.

## Changes made
This pass updated only the separate audit report branch. No file, setting, workflow, ruleset, branch protection, issue, PR or production asset in `genesis-engine-project/genesis` was changed.


---

# Pass 12 — workflow privilege boundaries and live CI evidence (2026-12-23)

## Evidence reviewed
Re-read all 15 workflow YAML files from the live `main` tree at `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`, then inspected full contents of:
- `.github/workflows/pentad.yml`
- `.github/workflows/source-account-audit.yml`
- `.github/workflows/aaps-genesis-integration.yml`
- `.github/dependabot.yml`
- both CODEOWNERS files
- `.gitignore`, README and SECURITY.

Also queried the current main branch metadata, required status checks, commit check-runs and latest 20 Actions runs.

## Positive findings
- All 15 workflows declare an explicit top-level `permissions:` block.
- No `pull_request_target` or `workflow_run` trigger was found in the 15 workflow files.
- All detected third-party action references in the 15 workflows are full commit-SHA pins; the only detected `uses:` references are pinned SHA values.
- The active `main` branch metadata confirms protection and required checks `agent-pr-gate`, `selftest`, `integrity-contracts`, with enforcement level `everyone`.
- `main` current required status-check metadata is readable; the current branch SHA is `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`.
- The current commit's Actions check-runs endpoint returned completed successful `genesis` runs. The latest 20 repository workflow runs included many successful `genesis-v05-watch` runs and one cancelled run. This does not substitute for the three required status contexts or prove all product tests pass.
- `aaps-genesis-integration.yml` uses `contents: read`, SHA-pinned checkout/setup-python/upload-artifact, and executes the integration test suite. This is a useful least-privilege pattern.

## P1 — write-capable workflow tokens are broader than the read/audit jobs require
Two workflows grant repository-wide `contents: write` at workflow scope:
1. `pentad.yml`: writes its own journal/state files and commits/pushes them to main.
2. `source-account-audit.yml`: reads and analyzes repository/account metadata, then preserves a snapshot on a feature branch.

For `source-account-audit.yml`, the audit and capability-discovery steps are read-only, but the entire job inherits `contents: write`. A compromised dependency, script, or malicious change on the branch could therefore access a write-capable token during the read-only analysis steps. The workflow currently runs on a named feature branch and workflow_dispatch; it does not use a pull_request_target trigger, but the token scope remains wider than the read-only work requires.

Remediation:
- Split source-account-audit into a read-only job with `contents: read`, `actions: read`, `issues: read`, `pull-requests: read`, `security-events: read`, and a separate persistence job with `contents: write`.
- Pass only the required, schema-validated output artifact between jobs; treat it as untrusted input and validate paths, sizes, and expected file names before committing.
- Scope the write job to the expected branch and use explicit path allowlists.
- For pentad, isolate the append-only commit/push into a small write job; keep self-test and observation read-only. Add strict validation of generated paths and diff before commit.

## P1 — pentad suppresses rebase failures before attempting push
In `pentad.yml`, the write step contains:
`git pull --rebase origin "$GITHUB_REF_NAME" || true`
This masks every rebase error, not only benign transient races. A conflict or invalid repository state can therefore be silently ignored until push retries fail. This obscures the root cause and makes the recovery loop harder to reason about.

Remediation:
- Remove unconditional `|| true`.
- Handle expected non-fast-forward races explicitly: fetch, test rebase result, abort and fail with diagnostics on conflict; retry only a bounded, known-safe path.
- Add a post-push verification that the remote branch contains the intended commit and journal/state hashes.
- Add a concurrency group for this workflow so scheduled and push-triggered runs cannot race to write the same ledger.
- Ensure the main ruleset and branch protection intentionally permit or prohibit this bot write path. The current ruleset observation did not establish a bypass; do not assume the bot can bypass protections.

## P1 — source audit declares broad read scopes at workflow scope
The source audit declares `actions: read`, `issues: read`, `pull-requests: read`, and `security-events: read` for the whole job. Only the steps that query those API families need them. Once split into collection and persistence jobs, separate scopes further where possible; use per-job permissions and do not pass a token into subprocesses that do not need it.

## P2 — workflow dependency lockfile is absent from the inspected .github/workflows inventory
The workflows use SHA-pinned actions, which is already strong practice. GitHub now documents an optional workflow dependency lockfile that can record all action dependencies and their verified source repositories. This feature is plan-dependent (GitHub Enterprise Cloud for lockfile generation/enforcement described in current docs), so treat it as a future option, not a universal requirement. If unavailable, retain full SHA pins and Dependabot updates; add a CI validator that rejects mutable tags/branches.

## P2 — explicit permissions are a positive, but need automated regression enforcement
Although every workflow declares a permissions block, static presence alone does not prove that the grants are least-privilege. Add a policy check that:
- requires explicit permissions;
- rejects `write-all`;
- rejects write scopes outside a small allowlist;
- requires a documented reason for `contents: write`;
- detects dangerous triggers and untrusted checkout patterns;
- verifies every external action is pinned to a full SHA;
- checks timeout-minutes and concurrency for workflows that mutate shared state.

## Live CI evidence limits
- Current main SHA and protected-branch status were confirmed.
- Required status check names were confirmed from branch metadata.
- Commit check-runs endpoint returned 12 completed checks, including successful `genesis` runs; it did not provide a complete proof that each required context is green on the exact current SHA.
- The latest 20 Actions runs were mostly successful `genesis-v05-watch` runs, with one cancelled run; this is a bounded sample, not a historical reliability calculation.
- No full test suite was executed in this audit.
- No production code, workflow, ruleset, branch protection, secret, or main branch was modified.

## Updated priority backlog
P0:
1. Keep the existing main protection and required checks; obtain admin-level verification of PR review and bypass settings.
2. Keep every external action SHA-pinned and make the pin policy a required CI check.

P1:
3. Split read-only collection from write-capable persistence in source-account-audit.
4. Isolate pentad's write job; remove silent rebase error suppression and add bounded conflict-safe recovery.
5. Verify the bot commit path is compatible with main ruleset/branch protection and has an auditable policy.
6. Add static least-privilege workflow policy enforcement.

P2:
7. Add optional action dependency lockfile if supported by the repository plan; otherwise maintain SHA pins plus Dependabot.
8. Add automated checks for concurrency, timeout, trigger safety, token propagation and output validation.

## Changes made
Only this separate audit report branch was updated. The GENESIS repository's `main`, production code, workflows, rulesets and settings were not changed.


---

# Pass 13 — current main, open engineering backlog, release state and workflow failure semantics (2026-12-23)

## Fresh snapshot
Rechecked `genesis-engine-project/genesis` at main SHA `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`; tree is complete (`truncated=false`):
- 1,191 files, 83 directories, repository size 217,497 KB.
- 283 Python files, 141 `test*.py` files, 487 Markdown files, 240 JSON files.
- 15 workflow files.
- No GitHub Releases returned by the releases API (zero published releases in the returned list).
- 21 open pull requests; the API issues list contained no standalone open Issues. The repository metadata's `open_issues_count=21` combines Issues and PRs, so it must not be reported as 21 open issues.
- 12 check-runs were returned for current main SHA. The check-runs endpoint showed completed successful `genesis` runs plus `integrity-contracts` and `pentad`; combined commit status endpoint returned no legacy status contexts. Do not infer the full required-check result solely from these endpoints.
- The latest 30 workflow runs were all `genesis-v05-watch` on an audit feature branch, 29 success and one cancelled. This is a bounded sample, not the full CI history or proof of main's required checks.

## P1 — pentad can report a successful workflow after all push retries fail
Current `.github/workflows/pentad.yml` still has:
`git pull --rebase origin "$GITHUB_REF_NAME" || true`
and a three-attempt push loop without a terminal nonzero failure. After the third failed push, the final `echo ... && sleep 3` succeeds, so the step can finish with exit code zero even though the journal/state change was not pushed. The earlier unconditional rebase suppression can also hide a conflict.

Remediation:
- Use `set -euo pipefail` in the write step, with explicit handling around only expected race conditions.
- On rebase conflict, abort and fail with diagnostics; do not mask it.
- Track a `pushed=false` flag; set true only after successful push; after bounded retries, exit nonzero if false.
- Add a concurrency group (not present in this workflow) so schedule/manual/push runs cannot race on the same ledger.
- After push, fetch and verify remote commit contains the exact ledger/state digest.
- Keep the observation's network-unavailable behavior distinct from persistence failure: transient read-only observation may be a recorded PARTIAL/UNKNOWN outcome, but failed journal persistence must fail the workflow.

## P1 — source-account-audit treats persistence failure as success and over-grants token
Current `.github/workflows/source-account-audit.yml` has workflow-level `contents: write` plus broad read scopes. The audit collection and static-analysis steps are read-only, while only the final snapshot commit requires write. Its persistence step is explicitly `continue-on-error: true`, so a failed preservation/commit/push can still leave the overall audit workflow green with no durable snapshot.

Remediation:
- Split read-only collection and write/publish into separate jobs; keep collection permissions read-only.
- Transfer a schema-validated artifact; validate exact expected file allowlist, path traversal, file count and size before publishing.
- Remove `continue-on-error: true` from required snapshot persistence. If persistence is optional, make it an explicit separate outcome and expose a non-green/partial summary rather than silently green.
- Scope write permissions to the publisher job only and its intended branch/path.
- Add a concurrency group for snapshot publishing and verify remote commit plus manifest hashes after push.

## P1 — main README is not an accurate current repository entry point
The live README still brands the repository as `GENESIS v0.5`, references assets hosted under `rtynbirf/genesis-v05`, and reports 343 files / 29 folders / 188 commits / one release as of 2026-12-16. The live main tree now has 1,191 files / 83 directories and the codebase includes v0.6 through v0.10, media/runtime/distributed/witness and current migration work. README has a rich feature narrative, but its identity, inventory and release statements are stale and can mislead users.

Remediation:
- Replace top-level identity with current repository/project version and supported maturity (prototype/experimental/production).
- Separate current supported capabilities from research prototypes, feature branches and unmerged work.
- Move historic v0.5 presentation to `docs/history/`; use relative assets hosted in this repository rather than another repository's default branch.
- Generate file/commit/release counts automatically or remove them.
- Make the quickstart match current test and dependency requirements; label optional ffmpeg/ffprobe/NumPy/Pillow requirements.
- Include current limitations, security contact, support, contribution and release links.

## P1 — significant engineering capabilities exist only in unmerged PRs
Live PR inventory includes 21 open PRs, many with explicit single-host/partial boundaries. Examples:
- #35 single-use retry fencing (single host);
- #38 durable side-effect intent/reconciliation ledger (single host; no provider dispatch/exactly-once);
- #40 default-deny runtime retries;
- #42 supervised one-shot continuation;
- #43 POSIX process supervision (draft);
- #44 real OS-process kill/recovery drill;
- #45 journal reservation/fencing (draft);
- #46 multi-host fencing (draft);
- #47 process identity/contract validation;
- #48 capability passport pre-gate;
- #49 real production episode-engine preflight (draft);
- #50 DAG-bound retry continuation (draft);
- #51 OS process kill/restore retry continuation drill (draft);
- #52 witnessed DAG resume after continuation (draft);
- #41 full tracked-Python dependency graph.
Several are deliberately stacked on other feature branches rather than directly on main. A PR's branch-level tests or mergeable flag do not make its code part of main. The roadmap must mark these as IN REVIEW / NOT IN MAIN until merged and verified on main.

Recommendation: establish a merge train with dependency DAG, one acceptance record per PR, exact-head CI, reviewer, migration note, and rollback plan. Do not merge stacked dependent PRs out of order. Close superseded drafts and reconcile duplicate work. Treat #46 multi-host fencing and #49 preflight as important capability boundaries, not claims already delivered by main.

## P1 — no published release evidence
The Releases API returned an empty list. README inventory says one release, but no current repository release was returned. There are release-like artifacts and release-gate code, but no published GitHub Release evidence in this snapshot.

Remediation:
- Decide whether the project is intentionally unreleased/experimental.
- If releasing: define SemVer policy, release branch/tag protection, changelog, reproducible build, test evidence, SBOM, artifact attestations, immutable release assets and rollback/support policy.
- If not releasing yet: remove stale release count and clearly state no public release exists.

## P2 — main source graph and tests remain hard to audit as a coherent product
The root still mixes source modules and test files. The repository contains many numbered production items and a wide body of narrative/evidence documents. This is not prohibited by GitHub, but it obscures the supported package boundary and complicates complete test execution.

Remediation: use the previously proposed staged `src/genesis/`, `tests/unit/`, `tests/integration/`, `tests/system/`, `tests/fixtures/`, `docs/architecture/`, `docs/decisions/`, `docs/operations/`, `examples/`, `scripts/` layout. Add package metadata and stable import tests before moving modules. Keep project-specific production content in a separately governed tree/package.

## Positive current evidence
- Protected main and active strict ruleset were confirmed in earlier passes.
- Current main tree remains complete and not truncated.
- 15 workflow definitions exist; prior static inspection found explicit permissions and full-SHA action references.
- `aaps-genesis-integration.yml` is a useful read-only integration pattern with `contents: read`.
- Several open PRs explicitly document boundaries such as single-host scope, UNKNOWN outcomes and no production authority. This is good engineering honesty; keep those boundaries in the status matrix.
- Main's check-run endpoint returned 12 completed checks, including successful runs; exact required-context satisfaction still needs the branch-protection/ruleset evaluation view.

## Updated status model
Do not collapse project maturity into one arbitrary percentage. Report:
- Main implementation inventory: measured by capability and exact file/commit.
- Test execution: measured by discovered tests actually run and pass/fail/skip.
- Integration: measured by real end-to-end scenarios.
- Governance: measured by verified settings and files.
- Release: measured by immutable tag, release artifact, SBOM/attestation and verification.
- Unmerged PRs: separately counted as proposed work, never as completed main capability.

## Changes made
Only this separate audit report branch was updated. No GENESIS main code, workflow, branch protection, ruleset, issues, PRs or production assets were modified.


---

# Pass 14 — correction of community-health inventory and package metadata (2026-12-23)

This pass adds exact-path checks against GENESIS `main`. It also corrects the prior audit's over-generalized community-file statements.

## Verified present
- `SECURITY.md` exists. Its current policy contains project-specific assertions (including a claimed 24-hour acknowledgement target and references to a private vulnerability-reporting channel); verify that private reporting is actually enabled and that the contact/response commitment is staffed.
- `LICENSE` exists and declares MIT.
- `CITATION.cff` exists but is stale: it identifies `genesis-v05`, version `0.5.0`, release date 2026-11-28, and source repository `rtynbirf/genesis-v05`. It must be updated to the present repository identity, canonical URL, current version/release status and accurate authorship metadata.
- Root `CODEOWNERS` exists (`* @rtynbirf`).
- `.github/CODEOWNERS` exists and covers `* @rtynbirf` and `/.github/ @rtynbirf`. Therefore the previous recommendation to add CODEOWNERS was incorrect as a presence/absence finding. Improvement remains: assign subsystem-specific owners only where real teams/maintainers with write access exist; otherwise retain the current single-owner policy and ensure required code-owner review is enabled where intended.

## Verified absent at exact checked paths
- `CONTRIBUTING.md`
- `CODE_OF_CONDUCT.md`
- `SUPPORT.md`
- `.github/ISSUE_TEMPLATE/config.yml`
- `.github/pull_request_template.md`
- `.github/CONTRIBUTING.md`
- `pyproject.toml`
- `requirements.txt`
- `requirements-dev.txt`
- `pytest.ini`
- `tox.ini`
- `Makefile`
- `.github/workflows/ci.yml`
- `.github/dependabot.yaml` (but `.github/dependabot.yml` does exist)

Absence was checked only at these exact canonical paths, not every possible equivalent or custom location.

## New maintainability findings
1. No root Python packaging/build metadata was found at the checked canonical paths. The project currently presents many directly-invoked Python modules and tests, but no standard `pyproject.toml` entry point. Recommendation: introduce `pyproject.toml` with explicit supported Python range, optional extras (media/QA), lint/type/test tool configuration, package discovery, and build backend. Do not convert to a distributable package until import boundaries and compatibility are tested.
2. README quickstart depends on many direct `python3 file.py` invocations and optional external media tools. Centralize canonical developer commands (Makefile or documented scripts) and declare runtime/dev/optional dependencies in a lockable manifest. Avoid pretending optional ffmpeg/ffprobe/CLI providers are guaranteed.
3. `CITATION.cff` is materially inconsistent with the current repo identity and README. Update it only after maintainers decide the canonical project name, version and release policy; do not invent a release version.
4. Community health is incomplete: add CONTRIBUTING, CODE_OF_CONDUCT, SUPPORT, issue forms (bug/feature/security-safe routing), PR template, and config.yml with blank issues disabled only if maintainers have an effective alternate support/security path.
5. The current CODEOWNERS entries are single-owner catch-alls. Consider explicit ownership for `.github/workflows/**`, runtime/recovery, artifact/provenance, media adapters, and tests, but only if distinct accountable maintainers exist. A CODEOWNERS file does not itself enforce approval; enable the corresponding ruleset/branch-protection requirement.
6. Existing Dependabot config is specifically for GitHub Actions and ignores major updates to checkout/upload-artifact/setup-python. This can be reasonable for controlled SHA-256 compatibility, but must be paired with a documented, scheduled manual major-version review and pinned-SHA verification; otherwise ignored major updates can accumulate.

## Correction to prior pass
- Do not say CODEOWNERS is absent. It exists in two locations.
- Do not say SECURITY.md is absent. It exists.
- The previous Pass 13 statements about the README and workflow failure semantics remain grounded in the fetched main-branch files.
- The earlier suggestion to add CODEOWNERS should be reframed as improve ownership granularity and verify enforcement.

## Next evidence required
- Run a complete test inventory and actual test execution on a reproducible environment, recording command, Python version, dependency set, discovered/passed/failed/skipped counts and exit status.
- Inspect all 15 workflow files and each workflow's most recent main-branch run, not only the two identified above.
- Inspect current branch ruleset/branch protection and repository security feature settings directly; do not infer them from workflow YAML.
- Enumerate root-level and top-level source/test/documentation paths before proposing any mass move.
- Inspect full PR diffs, review comments, dependency graph and branch ancestry for all open PRs before ranking merge order.

## Changes made
Only the separate audit report branch was updated. GENESIS main, repository settings, workflows, issues and PRs were not modified.


---

# Pass 15 — review of four uploaded agent-roadmap packages (2026-12-23)

## Source set and provenance
Reviewed all four uploaded ZIPs:
- `genesis_agents_roadmap_tz.zip`: initial TZ, roadmap, agent constitution, `tools/witness.py`, `tools/build_import_graph.py`.
- `genesis_agents_roadmap_tz (3).zip`: revised TZ, roadmap and constitution.
- `genesis_agents_roadmap_tz (1).zip`: proposed `.github/workflows/root-drift-gate.yml`.
- `genesis_agents_roadmap_tz (2).zip`: proposed `tools/root_drift_gate.py`.
These are proposals, not evidence that the files have been merged into GENESIS main. The four ZIPs contain differing versions; do not treat them as one immutable release.

## High-value ideas to adopt
1. Fail-closed admission and explicit PARTIAL/UNKNOWN semantics, provided the system distinguishes a failed verification from a legitimate runtime domain outcome.
2. Keep main protected; all changes via small PRs, exact commit SHA, independent review and required checks.
3. Least-privilege separation: read-only discovery/test jobs; a separate narrowly-scoped publisher for evidence.
4. Evidence reports tying task, agent, commit, test command/results and artifact digests together.
5. Rollback procedure for every change, with migration/rollback tested where stateful.
6. Import/dependency graph before moving Python modules; use history-preserving git mv and staged migration.
7. Root inventory/drift check after the baseline is deliberately reviewed and approved.
8. CI failure injection for timeout, network, malformed output, missing artifacts and persistence failures.
9. README freshness checks, SBOM, dependency provenance, media inventory and a staged release gate.
10. Explicit RACI responsibility model and merge dependency DAG for stacked PRs.

## P0/P1 defects in the supplied implementation drafts

### A. root_drift_gate.py is not yet safe to use as an admission gate
- `--strict` is parsed but has no behavioral effect; strict mode is always effectively active.
- Manifest entries are merged into a broad allowlist, and there is no schema/version validation, duplicate detection or validation that the manifest is tracked/trusted. An arbitrary item can be blessed.
- `--update-manifest` blindly records every current root item, including accidental/hostile files; it must never be exposed as an ordinary CI path. Require explicit human-reviewed baseline update in a separate command/workflow.
- The script scans `os.listdir(root)`, not tracked Git paths. Untracked local files, ignored files and symlink behavior are not clearly distinguished; CI should inspect the PR's Git tree/diff and compare base vs head.
- `.git` is hard-coded into the allowlist even though it is not part of the tracked repository tree. The check should use Git index/tree semantics.
- The manifest file is not included in the supplied ZIPs, so the proposed workflow cannot be shown to pass from the supplied materials alone.
- No tests are supplied for clean baseline, added root file, deleted tracked file, malformed manifest, path traversal, symlink, nested path, update mode or PR modifying its own gate.
- No safe root inventory baseline or hash/version pin is supplied.

### B. root-drift-gate.yml has a self-modification/trust-boundary flaw
- It checks out the PR's merge ref and executes `tools/root_drift_gate.py` from that same untrusted PR. A PR can modify the checker to always return success. This violates the no-self-review rule in the supplied TZ.
- `actions/checkout@v4` and `actions/setup-python@v5` are mutable major tags, not full commit-SHA pins, contrary to the repository's previously observed full-SHA action policy.
- No concurrency/cancellation strategy or explicit timeout is configured.
- It runs on PR opened/synchronize/reopened and push to main; validate behavior for merge queues (`merge_group`) if the repository uses them.
- No test/manifest validation step exists.

Recommended design: run a trusted checker from the protected base branch or a separately pinned trusted action; pass the PR tree as data (not executable checker code). Pin every third-party action to a reviewed full commit SHA. Validate manifest schema and exact tracked top-level entries. Keep baseline updates in a maintainer-only workflow requiring review.

### C. witness.py is a prototype, not a cryptographic attestation system
- It silently omits requested files that do not exist; a missing required artifact must make the report fail or be explicitly classified optional.
- Caller supplies `status` without validation; can emit PASSED even if artifacts are missing.
- It records no target commit SHA, test command, exit code, environment/tool versions, workflow run ID, source tree digest, or verification result.
- Hash list is not signed and the field `attested_by=Agent-Witness-Local` is self-asserted. SHA-256 integrity hashes alone are not authenticated provenance/attestation.
- It uses naive `datetime.utcnow()`; use timezone-aware UTC.
- No schema, deterministic serialization, path containment, symlink handling, duplicate path checks, or tests.
- A hash calculated after a mutable file is opened is not by itself a durable attestation; bind it to an immutable commit/artifact and signed workflow identity.

### D. build_import_graph.py is only a rough direct-import inventory
- It silently swallows all parse errors, making the graph incomplete while printing success.
- It only scans root-level Python files and records raw module names, not resolved project-local edges.
- It misses dynamic imports, namespace/package behavior, importlib, relative import resolution, entry points and test/runtime import differences.
- It writes to `scratch/import_graph.json` without checking whether the directory/file is ignored or tracked.
- It has no deterministic schema/version, parse-error report, tests or completeness status.
- It is useful as a first diagnostic, not sufficient evidence to migrate 89 modules safely.

### E. Constitution document needs normalization
- The earliest ZIP has a malformed compressed PR template/example (sections collapsed together).
- The later version has a much better PR template and JSON example, but still uses a sample SHA/hash that must be clearly marked illustrative, never real evidence.
- The rule that every PARTIAL/UNKNOWN outcome is FAILURE is too broad for all runtime domains. For CI admission and evidence collection, unknown verification should fail closed; for product runtime, represent domain uncertainty as a typed outcome and apply policy at the boundary.
- "100% successful all checks" needs an explicit required-check set and treatment for skipped/not-applicable jobs; otherwise skipped checks can be misclassified.

## Cross-document inconsistencies and unsupported assumptions
1. File count says 1,191; root entries are stated as 129; 89 Python files at root. These are different measures and need a generated inventory, not manual assumptions.
2. Test metrics vary: 141 test files, 48 test Python modules, and 141 tests in different passages. A file count is not a test-case count. Obtain actual discovery output.
3. Roadmap says merge PR #43–#52, while earlier inventory includes PR #35–#52 and the dependency DAG is not included in the package. Merge only after fresh PR inventory and ancestry graph.
4. Proposed CODEOWNERS paths refer to future `src/`, `tests/`, `tools/` ownership. Existing root and .github CODEOWNERS were observed in main; actual organization teams `@genesis-engine-project/core-engine`, `sec-ops`, `qa-team`, `dev-tools` have not been verified to exist or have access. Do not assign fictional teams.
5. TZ states create SECURITY.md although the file already exists; Pass 14 found it. The task should be "review and correct SECURITY.md", not duplicate it.
6. Roadmap's milestone says create CONTRIBUTING, SECURITY and PR template; Pass 14 found CONTRIBUTING and PR template absent, SECURITY present. Correct the backlog accordingly.
7. Root migration says 89 Python files, but later says 129 root elements. Keep these separate and generate an item-by-item manifest.
8. Claim "SLSA Level 3" is an aspiration, not an outcome. Do not claim conformance until the required build platform, provenance, isolation and verification criteria are independently demonstrated.

## Recommended execution order
- Gate 0: establish authoritative baseline from exact main SHA, full root tree, PR inventory, required checks and security settings.
- Gate 1: fix false-green workflows and untrusted-checker execution; add negative tests before enabling gates.
- Gate 2: canonicalize governance files based on actual existing files and real maintainers; add package metadata/dependency lock only after import/test inventory.
- Gate 3: build trustworthy inventory/import graph; manually classify every root item; do not bulk-move.
- Gate 4: perform small migration PRs, each with import compatibility tests, full relevant test run and rollback.
- Gate 5: evidence manifest and signed provenance; generate SBOM; verify release artifacts; only then claim release maturity.
- Gate 6: release authorization after independent review and a documented support/security process.

## Current status of uploaded proposal
- Reviewed: 4/4 ZIPs.
- Proposal quality: useful direction, not production-ready as-is.
- Proposed Root Drift Gate: NOT READY (trust boundary and test gaps).
- Proposed Witness: PROTOTYPE ONLY.
- Proposed import graph: DIAGNOSTIC ONLY.
- Main GENESIS repository changes from these ZIPs: none made in this pass.
- Audit report branch only: appended this review. No GENESIS main code/settings/PRs were changed.

## Evidence limitation
This pass reviewed the complete contents of the supplied ZIP entries. It did not execute the proposed scripts against a checkout of GENESIS main, and it did not validate the claimed file counts in the ZIP documents against a newly fetched tree in this pass.


---

# Pass 16 — architecture review: Intent-driven Dynamic DAG, Evidence Chain and Runtime Governance (2026-12-23)

## Executive assessment
The colleague's proposal contains a valuable architectural direction: GENESIS should be an intent-driven orchestration system whose execution plan is a dynamically materialized, policy-constrained DAG, with independent verification and recoverable execution. Adopt the principles selectively; do not treat the proposal as an implementation specification or evidence of existing capability.

A dynamic DAG and a CI/CD pipeline are not mutually exclusive:
- The runtime execution model can be a dynamic DAG.
- CI/CD remains one governed delivery and verification environment around source changes and release artifacts.
- The five governance layers are control planes / lifecycle gates, not necessarily five sequential runtime stages.

## Standards and accuracy checks
1. SLSA v1.2 is an approved specification with Build and Source tracks. Build L3 is not a generic label for a software project or orchestrator; it requires a hardened build platform and stronger provenance integrity, including isolation and resistance to provenance forgery/tampering. GENESIS must not claim "SLSA Level 3" until the actual build platform, provenance generation, identity, isolation and verification satisfy the applicable requirements. Track and level must be stated precisely.
2. NIST SP 800-204D (final, February 2024) provides strategies for integrating software supply-chain security into DevSecOps CI/CD pipelines. It supports the supply-chain security direction, but does not prescribe GENESIS's exact five-layer architecture.
3. NIST SP 800-207 defines Zero Trust Architecture around resource-centric access and no implicit trust based on network location or ownership. Apply this to agents, workers, tools, artifacts and control-plane APIs; "short-lived token" alone is not a complete Zero Trust implementation.
4. SQLite WAL supports concurrent readers and a writer, but all processes using the WAL database must be on the same host; WAL is not suitable as a shared multi-host coordination mechanism over a network filesystem. SQLite WAL can serve a single-host durable execution store; distributed fencing/leases require a proper cross-host coordination and transactional design.

## Architecture principles worth adopting
- Intent is a typed request with authenticated principal, requested outcome, scope, constraints, risk class, budget and authorization context.
- Planner produces a versioned execution plan / DAG; policy engine validates the plan before scheduling.
- DAG nodes have explicit input/output contracts, dependencies, idempotency class, timeout, retry policy, resource budget, capability set and compensation/recovery behavior.
- Scheduler handles parallelism, backpressure, cancellation, deadlines and bounded retries.
- State transitions are durable and versioned; execution is resumable from verified checkpoints.
- Independent Witness verifies evidence against the plan and immutable source/artifact identities; it must not trust executor-supplied PASS claims.
- Run Manifest should be schema-versioned and bind intent, plan, principal, policy decision, worker/tool identities, source revision, dependency digests, node attempts, test results, artifacts and final acceptance decision.
- Provenance should use a recognized attestation format and verifiable builder identity; SHA-256 digests provide integrity references, not signer identity or authenticity by themselves.
- Capability admission is per action/resource and should include audience, scope, expiry, revocation, isolation and audit context, not only a static component passport.

## Required corrections / risks in the proposal
### P0 — execution correctness and security
1. "Any UNKNOWN means FAILURE" is too coarse. Separate:
   - VerificationStatus (PASS/FAIL/UNKNOWN/NOT_APPLICABLE)
   - ExecutionStatus (SUCCEEDED/FAILED/CANCELLED/TIMED_OUT/RETRYING)
   - EvidenceStatus (COMPLETE/INCOMPLETE/INVALID)
   - AdmissionDecision (ALLOW/DENY/REVIEW)
   Unknown evidence for a mandatory release predicate must block acceptance, while a legitimate domain-level UNKNOWN may be a valid execution result.
2. Retry is unsafe unless node idempotency is declared. Non-idempotent operations need idempotency keys, deduplication, transactional outbox/inbox or compensating actions. Retries must be bounded and jittered.
3. Fencing epochs only work when every protected write checks the current epoch atomically at the resource boundary. Merely storing an epoch in the orchestrator does not prevent stale workers from writing.
4. Dynamic DAG generation must defend against cycles, unbounded fan-out, recursive plan expansion, resource exhaustion, prompt/tool injection, and policy bypass. Enforce graph validation, node/edge limits, depth limits, execution budgets and policy checks on every newly materialized subgraph.
5. The Witness trust boundary must be independent: do not execute PR-controlled verifier code with privileged credentials; pin verifier/tool versions and bind attestations to trusted workflow identity and immutable commit/artifact digests.
6. Runtime recovery must define cancellation semantics, partial side effects, compensation, checkpoint consistency, lease expiry, split-brain handling and manual intervention paths.

### P1 — operational reliability and maintainability
7. Define SLOs, error budgets, queue age, DAG critical-path latency, retry amplification, worker saturation and recovery-time objectives.
8. Add deterministic replay where feasible, while explicitly marking nondeterministic/external effects and recording their inputs/results.
9. Define retention, privacy, redaction and access policy for run manifests and logs; "full history" must not mean retaining secrets or personal data.
10. Add schema evolution and backward compatibility for manifests, node contracts and persisted execution state.
11. Establish a threat model and abuse cases for agents, tools, plugins, artifacts, dependencies and workflow identities.
12. Formal verification should be applied to high-risk invariants and small critical components; do not claim the entire dynamic system is formally verified without proof scope and artifacts.

## Suggested conceptual model
Intent → Authentication/Authority → Plan/DAG proposal → Policy admission → Scheduler/Workers → Durable state & event log → Independent Witness → Acceptance/Release policy.

The DAG is dynamic inside the execution domain. Governance checks constrain plan creation, node execution, evidence publication and release. A failed node may create a recovery subgraph only after policy validation; recovery is not an unrestricted retry loop.

## Proposed acceptance invariants
- No node executes without an authorized capability for its exact action and resource.
- No graph executes until structural, budget and policy validation passes.
- Every side-effecting node declares idempotency or compensation semantics.
- Every state mutation is conditional on a valid lease/fencing epoch where distributed ownership is used.
- Every accepted artifact is bound to an immutable digest and verifiable provenance.
- A release cannot pass if a mandatory verification predicate is UNKNOWN, missing or unverifiable.
- Executor identity and Witness identity are distinct trust principals.
- Cancellation and timeout produce durable terminal or recoverable states; never silently mark success.
- Every manifest is schema-valid, versioned, redacted and linked to immutable source and artifact identities.

## Implementation sequence recommended
1. Inventory existing GENESIS orchestration, state storage, worker model, authority model, CI workflows and artifact publishing before designing new abstractions.
2. Write threat model, domain glossary, invariants and sequence diagrams.
3. Prototype a minimal Intent + typed DAG schema without introducing distributed execution prematurely.
4. Add graph validator and policy admission with adversarial tests.
5. Add durable single-host execution state; evaluate SQLite WAL only if deployment topology is single-host.
6. Add idempotent node execution, bounded retries, cancellation and recovery tests.
7. Add independent evidence verifier and versioned run manifest.
8. Add SLSA-compatible provenance/SBOM generation and verification for release artifacts.
9. Scale to distributed workers only after leases, fencing, storage consistency and failure semantics are demonstrated.
10. Measure SLOs and operational behavior before claiming production readiness.

## Source references checked
- SLSA v1.2 specification: https://slsa.dev/spec/v1.2/
- SLSA Build track levels: https://slsa.dev/spec/v1.2/build-track-basics
- SLSA build requirements: https://slsa.dev/spec/v1.2/build-requirements
- SLSA provenance: https://slsa.dev/spec/v1.2/build-provenance
- NIST SP 800-204D: https://csrc.nist.gov/pubs/sp/800/204/d/final
- NIST SP 800-207 Zero Trust: https://csrc.nist.gov/pubs/sp/800/207/final
- SQLite WAL limitations: https://www.sqlite.org/wal.html

## Pass 16 status
- Architecture proposal reviewed: complete.
- Standards claims checked against primary sources: complete.
- Candidate principles and critical caveats documented: complete.
- GENESIS implementation changes: none in this pass.
- Existing runtime architecture conformance: NOT ASSESSED in this pass; requires source-level repository inspection.
- SLSA conformance: NOT CLAIMED.


---

# Pass 17 — fresh read-only snapshot of GENESIS main and GitHub repository hygiene (2026-12-23)

## Scope and evidence
Repository: `genesis-engine-project/genesis`; default branch: `main`; public; repository metadata reports size 218,452 KB. Read-only inspection only.
Fetched current-main copies of README.md, SECURITY.md, LICENSE, CODEOWNERS, .github/CODEOWNERS, .github/workflows/genesis-v05-watch.yml, .github/workflows/integrity-contracts.yml and .gitignore. Checked presence/absence of CONTRIBUTING.md, CODE_OF_CONDUCT.md, LICENSE.md, .github/pull_request_template.md, pyproject.toml, requirements.txt, and several guessed governance filenames. Queried open PRs and issues. A guessed path returning 404 is evidence only for that exact path, not proof no equivalent file exists elsewhere.

## Repository hygiene findings (confirmed)
1. `CONTRIBUTING.md` at root: absent (404).
2. `CODE_OF_CONDUCT.md` at root: absent (404).
3. `SECURITY.md`: present; contains project-specific disclosure and security claims. Review accuracy and operational ownership; do not duplicate it.
4. `LICENSE`: present (MIT). Do not add a duplicate LICENSE.md.
5. `CODEOWNERS` at root: present, currently `* @rtynbirf`.
6. `.github/CODEOWNERS`: present and also assigns all paths to `@rtynbirf`. Duplicate CODEOWNERS files should be consolidated to one supported canonical location; GitHub's documented search order should be checked and effective ownership tested. Do not invent organization teams.
7. `.github/pull_request_template.md`: absent at this exact path. Search other supported template locations before concluding there is no template.
8. `pyproject.toml` and `requirements.txt`: absent at root. This is not automatically a defect for a standard-library-first project; add packaging/dependency metadata only if the project distribution/import model requires it.
9. `.gitignore` currently contains only `__pycache__/` and `*_run.txt`. Review generated outputs, test caches, local envs, build/dist, coverage, editor/OS artifacts, secrets and temporary evidence; add patterns only after inventorying which generated files are intentionally versioned.
10. README claims a broad feature surface and gives many direct test commands. It also embeds a visual identity and a hand-maintained file/folder/commit/release passport. The passport is dated 2026-12-16 and should be generated from the exact commit or clearly labelled as a snapshot; stale hand-maintained counts are a documentation drift risk.
11. README's test section documents numerous suites, including DAG, runtime, pipeline, artifact gate, media and distributed runtime. This is meaningful evidence of implemented test surfaces, but not proof that every capability is production-ready.
12. `.github/workflows/genesis-v05-watch.yml` has an unrestricted `push` trigger, but its `pull_request` trigger has a narrow explicit `paths` allowlist. Changes to other runtime modules, tests, docs, or governance files may not trigger this workflow unless covered by another workflow. This is a material coverage/bypass risk; replace fragile path lists with always-on lightweight admission checks plus domain-specific path filters, or prove complete coverage with a generated changed-path-to-required-check map.
13. The same workflow pins checkout and setup-python actions to full commit SHAs and sets `permissions: contents: read`, both positive controls.
14. `.github/workflows/integrity-contracts.yml` also uses read-only contents permission and SHA-pinned actions. It has path filters on both push and pull_request; coverage must be reconciled with all files that influence integrity behavior.
15. The fetched `genesis-v05-watch.yml` contains a large sequential test suite and a five-minute timeout only for media-tool installation. Review job-level timeout, total runtime, test sharding, failure diagnostics and caching; do not split jobs until dependency/order requirements are mapped.
16. Root appears to use a flat Python-module layout: README directly references modules such as `runtime_v06.py`, `planner_v06.py`, `distributed_v09.py` and many test modules. This is a confirmed architectural observation from README/workflow, not a complete file-tree inventory. No bulk move is recommended without full import and workflow dependency graph.
17. Open PR search returns numerous active, stacked proposals, including #38–#52 and earlier work. PR descriptions explicitly distinguish single-host prototypes, unknown outcomes, no exactly-once claim, no production authority and pending integration. Treat PR status and each exact head's checks as separate evidence; do not count open PR implementations as merged main capabilities.
18. Open PR descriptions include a tracked-Python graph for 92 source-account repositories and 2,635 files. This is a useful bounded static-analysis result reported by the PR, but it is not a full runtime dependency graph and is not evidence that the PR is merged.

## Current GitHub-oriented recommendations
### P0
- Add a concise `CONTRIBUTING.md` explaining supported Python version, exact local test commands, change sizing, evidence requirements, PR process, security-sensitive changes and how to report defects.
- Add a PR template in a supported location with purpose, scope, risk, changed contracts, tests (including negative tests), migration/rollback, exact head SHA and limitations.
- Audit every workflow trigger and changed-path filter. Every change must receive at least one baseline admission check; critical runtime/security/governance changes must activate their owning domain checks. Add a meta-test that proves path coverage.
- Review effective branch protection/rulesets, required checks, required approvals, stale review dismissal, conversation resolution, force-push/deletion restrictions, merge queue need, and who can bypass. Repository metadata alone does not expose these settings; they remain UNVERIFIED.
- Consolidate duplicate CODEOWNERS files and verify every referenced owner/team is real and has access. Current wildcard owner is a single account; decide whether that single-maintainer model is intentional.
### P1
- Add CODE_OF_CONDUCT.md only if maintainers are prepared to enforce it; choose an appropriate policy rather than copying blindly.
- Add issue forms/templates for bug, security report pointer, feature proposal and architecture decision; validate labels referenced by templates exist.
- Expand .gitignore after checking actual tracked/generated artifacts; avoid ignoring evidence files that are deliberately part of the project.
- Generate README project metrics from the same commit being documented; separate facts, aspirational roadmap and unverified claims.
- Add a reproducible developer setup/test entry point (Makefile, tox/nox, or documented script) only after defining the project's actual environment matrix.
- Review repository-level Dependabot alerts, secret scanning/push protection, code scanning, private vulnerability reporting, Actions policy and environment protections. These settings were not readable in this inspection and are UNVERIFIED, not presumed disabled.
### P2
- Consider package layout migration only after a complete tree/import/workflow inventory, compatibility plan and history-preserving move strategy.
- Consider a docs index/architecture map, decision records (ADRs), support policy and release notes; prioritize based on contributor friction and project lifecycle.

## Progress accounting — do not fabricate one global completion percentage
A defensible percentage requires a defined denominator and acceptance criteria. The current snapshot is not a complete tree/settings/CI execution audit, so a single "GENESIS is X% complete" would be misleading.
For the GitHub hygiene subset explicitly checked:
- Present: README, LICENSE, SECURITY, root CODEOWNERS, .github/CODEOWNERS, two inspected workflows, .gitignore = 8 confirmed artifacts.
- Missing at checked canonical paths: CONTRIBUTING.md, CODE_OF_CONDUCT.md, .github/pull_request_template.md = 3.
- Not assessed: branch protection/rulesets, required checks, repository security settings, Actions policy, issue templates, tags/releases, full workflow inventory, full tracked tree, package/reproducibility policy = 8 categories.
This is a checklist count, not a quality score or repository-wide percentage.

## Updated work status
- Current main source inspection: partial, read-only.
- Governance file presence: partially verified.
- CI workflow security: two workflows inspected; SHA pinning and read-only token permissions confirmed in both.
- CI trigger completeness: a concrete narrow-PR-path risk found in genesis-v05-watch.
- Full repository structure and all workflows: not yet inventoried.
- Branch protection/security settings: not verified.
- No changes to GENESIS main, settings, PRs or source code.


---

# Pass 18 — complete recursive tree census, active ruleset and live CI snapshot (2026-12-23)

## Scope and exact snapshot
Repository: `genesis-engine-project/genesis`, public, default branch `main`.
Recursive Git tree SHA: `6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b`; GitHub returned `truncated=false`.
Repository metadata: size 218,452 KB; open_issues_count 21 (GitHub counter includes open PRs); default branch main.
No files or settings in GENESIS were modified during this pass.

## Corrected full-tree inventory
The earlier Pass 17 statement that the full tree was not inventoried is superseded for the tracked-tree census: the recursive Git tree was retrieved completely.
- 1,274 total tree entries: 1,191 blobs and 83 directories.
- 283 tracked Python files.
- 487 Markdown files.
- 240 JSON files.
- 16 YAML workflow/config files by extension; exactly 15 files under `.github/workflows/`.
- 88 WAV, 10 MP4, 29 PNG, 6 JPG, 3 SVG, 5 CSV, 10 TXT, 3 JSONL, 2 GZ, 1 SHA256SUMS, 1 CFF, 1 gitignore, and 4 extensionless blobs.
- Major top-level areas include `.dom`, `.github`, `AAPS`, `GENESIS`, `data`, `demo`, `dm`, `docs`, `noo`, `pentad`, `production`, `scripts`, `tools`, alongside a substantial flat root-level Python module/test layout.
- This is a tracked Git tree inventory, not a complete semantic dependency map, runtime reachability graph, or code quality score.

## Important correction to earlier governance findings
- Root `CODEOWNERS` is present (12 bytes) and `.github/CODEOWNERS` is present (196 bytes): two copies exist. The effective CODEOWNERS location/order and contents must be reconciled; do not assume both are applied.
- `.github/dependabot.yml` is present. Earlier generic recommendation to add Dependabot configuration is withdrawn; inspect its ecosystems/schedules and separately verify whether Dependabot alerts/security updates are enabled.
- `docs/security/THREAT_MODEL.md` exists; security documentation is more substantial than the earlier root-only check suggested.
- The repository already has substantial architecture, assurance, provenance, migration, governance and decision documentation under `docs/`. A blanket proposal to create these folders is inappropriate; improve the existing information architecture and remove duplication/drift instead.
- `docs/architecture/DEPENDENCY_GRAPH.md`, `docs/assurance/REQUIREMENT_TRACEABILITY.md`, `docs/assurance/REVIEW_PACKAGE.json`, `docs/governance/RELEASE_POLICY_v1.0.md`, `docs/security/THREAT_MODEL.md` and provenance domain documents exist. Their freshness and generated-vs-manual status need verification.
- 283 Python files coexist with a flat root-level module/test layout and multiple domain subtrees. This is a real maintainability/inventory concern, not proof the code must be moved. Use existing dependency-graph work (including PR #41) as evidence, then plan any package migration incrementally.
- `.gitignore` remains only 23 bytes; review against tracked/generated artifacts, but do not blanket-ignore current media/evidence assets.
- Earlier Pass 17 exact-path absences remain: root `CONTRIBUTING.md`, root `CODE_OF_CONDUCT.md`, and `.github/pull_request_template.md` were not found at those paths. The complete tree should be queried for alternate template locations before final absence claims.

## GitHub rules and protection — newly verified
- One repository ruleset exists: `main-stream0-gate`, ID 30273547, enforcement `active`, target `refs/heads/main`.
- Rules: prevent non-fast-forward updates; prevent branch deletion; require status checks with strict/up-to-date policy.
- Required contexts: `agent-pr-gate`, `selftest`, `integrity-contracts`.
- Bypass actors: empty; current user's bypass: `never`.
- The classic branch-protection endpoint returned 403 (integration lacks permission). Therefore classic branch protection details remain UNKNOWN; do not state that no protection exists. The active ruleset is independently confirmed.
- Ruleset is a positive control. Next verify that each required context is reliably emitted on every relevant PR and has unique job names, and that ruleset target and bypass semantics match maintainers' intended workflow.

## CI inventory and current run evidence
- Exactly 15 workflow files are present in `.github/workflows/`: aaps-commons-integration, aaps-cycle-registry, aaps-genesis-integration, aaps-singulyar-integration, aaps-source-drift, apo-chemu-agent-pr-gate, apo-chemu-production-validation, full-cycle-1585-validation, genesis-v05-watch, integrity-contracts, invariant-witness, pentad, production-cycle-212, source-account-audit, stream0-closeout.
- The prior Pass 17 inspection of two workflows was only a sample; this pass enumerates all 15 names but does not yet inspect all 15 YAML bodies.
- Actions API reported 3,239 total workflow runs at query time. The 20 most recent visible runs were overwhelmingly `genesis-v05-watch` pushes to `audit/repository-deep-audit-2026-12-23`; 19 of those 20 were completed success and one was cancelled, with the newest run still in progress at query time. This is not a representative success rate for all workflows or PRs.
- A recent audit-branch run for commit `87cc1955883026abf9ba2e2490cb0bb48c0a2029518b2a2d83c3d30c2998cd98` completed SUCCESS; a newer run for `71d29117...` was IN_PROGRESS when queried. These are audit-branch runs, not evidence that main is green.
- Workflow list and run snapshot are live at query time and may change.

## Open PR inventory — current snapshot
20 open PRs were returned. They include:
- #35 durable single-use retry fencing (base main)
- #36 event-time temporal integrity and immutable review receipts (base main)
- #37 dynamic episode registry validation (base main)
- #38 durable side-effect intent/reconciliation ledger (stacked)
- #39 immutable source commit/capability blob provenance (base main)
- #40 default-deny runtime retries (stacked)
- #41 tracked-Python dependency graph (base main)
- #42 supervised one-shot retry continuation (stacked)
- #43 POSIX worker process supervision (base main, draft)
- #44 fail-closed recovery after hard process termination (base main)
- #45 process journal concurrency fencing (stacked, draft)
- #46 multi-host fencing epochs (base main, draft)
- #47 reject ambiguous process identities (base main)
- #48 capability passport fail-closed admission (base main)
- #49 real episode-engine preflight (base main, draft)
- #50 DAG retry continuation/artifact publication (stacked, draft)
- #51 continuation across real OS process termination (stacked, draft)
- #52 resume DAG after witnessed continuation (stacked, draft)
- #30 G0 census evidence 92/92 (base main)
- #32 bind evolved runtime workers to independently tested source bytes (base main)
PR base/head/draft state must be retained as a live snapshot, not inferred from titles. Stacked PRs need dependency ordering and exact-head CI/review verification before integration. Several descriptions explicitly limit claims to single-host and disclaim exactly-once or production authorization; preserve those boundaries.

## Defect/risk register updates
### Confirmed structural / governance concerns
1. Dual CODEOWNERS files: consolidate to one canonical `.github/CODEOWNERS`, ensure it owns itself and maps real maintainers to sensitive paths. Confirm team/user access and require code-owner review through ruleset/branch policy if appropriate.
2. Very large mixed-purpose repository: 1,274 tracked entries spanning engine code, tests, production content, media, research, migration evidence and generated reports. Do not blindly split repositories; define ownership boundaries, artifact retention policy and navigation index first.
3. Root-level Python module/test concentration: 283 Python files overall; establish authoritative package/import graph, test ownership and module lifecycle before moving.
4. Workflow sprawl: 15 workflows need a purpose/trigger/required-check/owner matrix; identify overlapping validation, stale workflows, duplicated setup and checks not attached to required contexts.
5. Current required-check set has only three named contexts. Assess whether domain-specific workflows are advisory or mandatory and ensure release-critical paths cannot bypass required validation.
6. README/hand-maintained inventory drift risk remains; generate counts and capability status from the exact commit, distinguish merged code, open PRs, prototypes, tests and production-proven behavior.

### Positive controls confirmed
- Active main ruleset, strict required checks, no listed bypass actors.
- No force-update and no branch deletion.
- Dependabot configuration exists.
- SECURITY.md and a detailed threat model exist.
- License and citation metadata exist.
- Existing docs include dependency graph, requirement traceability, review package, release policy and provenance domains.
- Several workflows use least-privilege read-only permissions and SHA-pinned actions (previously sampled; full audit pending).

## Percentages — defensible scope only
- Recursive tracked-tree retrieval: 100% of GitHub's returned tree (1,274 entries; not truncated).
- Workflow name census: 100% of workflow files present in the tree (15/15).
- Workflow content/security review: partial; not assigned a percentage until all YAMLs and reusable workflows are inspected.
- Ruleset inspection: 1/1 discovered repository rulesets (100%); classic branch protection remains inaccessible/unknown.
- Open PR listing: 20/20 from the first returned page (not guaranteed all pages if >100; this snapshot returned 20).
- Runtime code correctness, feature completeness, full dependency closure, vulnerability status and production readiness: NOT SCORED. A global project percentage would be false precision.

## Next work queue
P0: inspect all 15 workflow YAMLs; map triggers and changed-path filters; prove required-check coverage for every engine/security/production/contract path; inspect all 20 PR diffs and exact-head checks; resolve duplicate CODEOWNERS and verify owner identity.
P1: inspect all security and dependency settings (dependency graph, Dependabot alerts/updates, secret scanning/push protection, code scanning, private vulnerability reporting); verify ruleset contexts and main commit status; review .gitignore and tracked binary/media policy.
P1: reconcile 283 Python files with dependency graph and tests; distinguish production modules from experiments, archived versions and generated artifacts; produce a supported entrypoint/test matrix.
P2: improve docs index and generated inventories; add CONTRIBUTING and PR template if absent at all supported locations; consider code of conduct based on project/community needs; consider package migration only after compatibility design.

## Pass 18 status
- Recursive main tree census: complete, not truncated.
- Workflow file census: complete (15/15 names).
- Ruleset detail: complete for the one discovered ruleset.
- Open PR census: 20 open PRs in returned snapshot.
- Workflow body audit, full PR diff review, security settings and runtime code audit: pending.
- No changes to GENESIS main, repository settings, workflows, PRs or source code.
