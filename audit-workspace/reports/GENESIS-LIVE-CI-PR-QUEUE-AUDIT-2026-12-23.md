# GENESIS — live CI, PR queue and runtime audit addendum
Date: 2026-12-23
Repository: genesis-engine-project/genesis
Inspected main SHA: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b

## Executive delta
This pass checked live GitHub Actions runs, PRs, required checks, exact workflow YAML and failed job logs. This goes beyond static file inventory.

## Confirmed live state
- Recursive tree: 1,274 entries, not truncated; 283 Python files; 141 files matching test_*.py.
- 15 workflow files were inventoried in the prior report.
- Active ruleset `main-stream0-gate` targets only `refs/heads/main`, requires strict checks `agent-pr-gate`, `selftest`, `integrity-contracts`, blocks deletion and non-fast-forward, has no bypass actors. It does NOT contain PR requirement or approval/code-owner-review rules.
- 12 check runs were returned for inspected main SHA; all completed successfully. Recent main push runs for integrity contracts, pentad and genesis-v05-watch were successful. This is a snapshot, not proof every PR passes.
- At inspection time there were 30+ open PRs; the API returned at least 30 open PRs on page 1. This indicates a large, actively changing integration queue. Many PRs target other feature branches, not main; dependency order matters.

## New finding CI-08 — HIGH: full integration workflow fails on stale review-package digest
Observed failing PR workflow runs:
- https://github.com/genesis-engine-project/genesis/actions/runs/51271762491
- https://github.com/genesis-engine-project/genesis/actions/runs/51271099117

Job log for run 51271762491 shows:
- `tools/refresh_review_package_digests.py --check` returned status `STALE`.
- Changed path: `runtime_v06.py`.
- Actual digest: `8ccd944a1990b8beeab21248c6d31dc8926edc7013067636f7a5821d13121f75`.
- Expected digest: `fc721653c40e7e0896ff8d6d156226df17b7581ed87fae9030c640b53744fd2f`.
- Command exited 1, correctly failing closed.
- The remaining 27+ downstream steps were skipped, including review package validation, MCR package checks, core integration, media and runtime acceptance.

Interpretation: this is not a false positive; the integrity gate correctly detects stale evidence. The engineering issue is operational coupling: one digest refresh blocks a very large monolithic integration job, preventing unrelated independent checks from reporting results.
Fix:
1. Keep stale digest check as a required blocking gate.
2. Split the huge genesis-v05-watch job into independent jobs: unit/regression, review-package, runtime, media, source-account audit.
3. Use explicit `needs` only for true dependencies; preserve independent results with job-level isolation.
4. Refresh digest manifest in the PR and rerun exact-head checks.
5. Add a dedicated test proving a changed tracked artifact fails until manifest is refreshed, and a refreshed manifest passes.
Do not weaken the fail-closed check or auto-refresh on untrusted PRs.

## New finding CI-09 — HIGH: required integrity check can be skipped by path filtering
Ruleset requires `integrity-contracts`. Workflow `.github/workflows/integrity-contracts.yml` has `paths:` filters for push and pull_request. A PR that changes only an unrelated file can skip the workflow; GitHub documents that a path-filter-skipped workflow leaves its associated check Pending and can block merge.
Official evidence: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax and https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks
Fix: make the required check always start for every PR and conditionally skip only its internal expensive job while preserving a successful always-on gate, or require a separate always-on aggregator and remove the path-filtered workflow's context from ruleset. Validate with a README-only PR and an integrity-source PR.

## New finding CI-10 — MEDIUM: agent-pr-gate check is conditional on branch naming
`.github/workflows/apo-chemu-agent-pr-gate.yml` always runs the `selftest` job, but `agent-pr-gate` itself has an `if` condition that only runs when the PR head branch starts with `agent/` or `review/`. The ruleset requires the `agent-pr-gate` context. GitHub treats skipped jobs as successful for required status checks. Therefore ordinary PR branch names may satisfy this required context without executing the agent-specific checker. This is valid if the policy intentionally scopes that gate only to agent/review branches, but the context name should not imply a universal PR gate.
Fix: use an always-run required check with explicit outcome for non-agent branches (e.g. success with "not applicable" reason), or split contexts and require the generic PR gate for all PRs plus agent-specific check for agent/review PRs. Verify actual check-run contexts on a non-agent test PR.

## New finding CI-11 — MEDIUM: oversized monolithic workflow and test result starvation
The failed genesis-v05-watch job contains dozens of sequential checks. A failure at step 28 caused all later checks to be skipped, even where they may be logically independent. The job output showed 27+ skipped steps. This makes feedback slower and obscures the true health of independent subsystems.
Fix: split by bounded domains and run independent suites in parallel; publish one final required aggregate job using `always()` and explicit dependency evaluation. Never let a successful aggregate hide failed required jobs.

## New finding PR-01 — dependency graph work already exists; do not duplicate
Open PR #41, "Build full tracked-Python source dependency graph", targets main. Its description reports a completed bounded scan of 92 source-account repositories, 2,635 tracked Python files, 1,361 internal import edges and 57,057 conservative same-file call edges, with a successful exact-head scan run and 90-day evidence artifact. The PR is still open and mergeable but blocked. This is not yet a merged, main-branch deliverable. The prior audit plan item "build Python dependency graph" should be marked IN PROGRESS / IMPLEMENTED IN PR, not NOT STARTED. Review the PR's code, exact-head CI and evidence artifact before accepting it; the PR description itself is a claim, not independent proof of correctness.

## New finding PR-02 — integration queue and branch topology need a merge plan
At least 30 open PRs were returned. Several are stacked on feature branches (e.g. retry-fencing -> retry-effect-reconciliation -> default-deny -> continuation -> DAG runtime -> process-kill drill -> runtime DAG resume). Do not merge out of order. Create a dependency DAG, identify base branches and merge prerequisites, and rebase/re-run exact-head CI after each parent merge. Track stale branches and superseded PRs explicitly.

## New finding PR-03 — useful functional defects are being addressed in current PRs
Examples from open PR descriptions:
- PR #47 rejects duplicate process IDs and duplicate required outputs before registry mutation.
- PR #46 proposes durable multi-host fencing with epochs; it is a draft and reports local tests only, CI not yet run.
- PR #49 adds real engine input preflight before production mutation; exact-head CI was still running per PR description.
- PR #48 adds capability passport acceptance pre-gate and documents its bounded authority.
These are candidate improvements, not completed main-branch functionality. They should be tracked as open work until merged and verified on main.

## Corrected status language
- Main branch latest inspected checks: green snapshot.
- At least two recent PR-triggered genesis-v05-watch runs failed due to stale review-package digest for runtime_v06.py.
- Integrity contracts workflow path-filter issue: configuration-confirmed; no README-only PR reproduction has yet been run.
- Agent gate branch-name conditional: configuration-confirmed; no non-agent PR reproduction has yet been run.
- PR #41 Python graph: implementation and successful scan reported in open PR description; not merged.
- No changes were made to target repository during this audit.

## Next actions (priority)
P0:
1. Fix required `integrity-contracts` check/path-filter mismatch.
2. Refresh review package digests on affected PR head and rerun.
3. Split genesis-v05-watch into independent jobs and a final always-run aggregator.
4. Make required check semantics explicit for non-agent PR branches.

P1:
5. Review and integrate PR #41 rather than duplicating its dependency-graph work.
6. Build a PR dependency DAG for stacked runtime/retry branches; merge in dependency order.
7. For each open PR, compare exact head SHA with latest successful CI SHA; rerun when changed.
8. Add automated detection of required check contexts whose workflow/job is conditionally skipped.

P2:
9. Track PR age, stale heads, repeated failed checks, and queue depth.
10. Publish a machine-readable engineering dashboard: PR state, base/head relation, CI state, artifact evidence, blockers and next action.

## Completion
- Live ruleset and main check snapshot: inspected.
- Open PR page 1: inspected (at least 30).
- Two failed job logs: inspected to exact failing step and digest mismatch.
- Runtime reproduction of skipped required check: not performed.
- Full review of all open PR diffs: not performed.
- Target repository changes: none.
