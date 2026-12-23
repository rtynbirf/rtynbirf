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
