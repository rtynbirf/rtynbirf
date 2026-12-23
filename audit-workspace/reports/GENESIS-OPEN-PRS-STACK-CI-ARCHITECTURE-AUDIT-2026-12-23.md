# GENESIS — live repository and open-PR audit (new pass)
Date: 2026-12-23 12:26 UTC
Repository: https://github.com/genesis-engine-project/genesis
Inspected main SHA: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b

## Scope and method
Read-only GitHub API inspection: recursive tree, current open PR list (page 1, per_page=100), main Actions runs, ruleset 30273547, PR base/head commit comparisons for #41–#52, PR-head workflow runs for #35–#52, and source/workflow files for selected PRs. No target-repository writes. No full local test suite, no exhaustive code review of all 21 PRs, and no deployment-level multi-host test were performed.

## Corrected current inventory
- Recursive main tree is complete (not truncated): 1,274 tree entries = 1,191 blobs + 83 tree entries/directories; 283 Python blobs; 141 filenames matching test_*.py.
- 21 open PRs at the time of this API snapshot, not 30+. The earlier “30+” wording should be corrected: it reflected a page-size/estimate error, not the current count.
- 15 workflows were inventoried in the previous audit.
- Latest inspected main SHA is green for the 12 reported check runs; recent push workflows integrity-contracts, pentad and genesis-v05-watch succeeded. This is a point-in-time snapshot.
- Ruleset main-stream0-gate remains active on main only; strict required contexts: agent-pr-gate, selftest, integrity-contracts; deletion and non-fast-forward blocked; no bypass actors. Ruleset does not require PR, approval, CODEOWNERS approval, signed commits, or linear history.

## PR inventory — current open set
21 open PRs: #52, #51, #50, #49, #48, #47, #46, #45, #44, #43, #42, #41, #40, #39, #38, #37, #36, #35, #32, #30, #28.
The latest 18 heads (#35–#52) were queried for pull_request workflow runs:
- 17 had successful reported workflow runs.
- PR #46's dedicated multi-host fencing workflow was CANCELLED; its agent PR gate succeeded. A cancelled test is not a passing test and must be rerun/understood before merge.
- PR #41's source dependency discovery workflow and agent PR gate succeeded.
- PR #49's production validation, AAPS read-only integration, drift gate, genesis-v05-watch and agent gate succeeded on the queried head.
- PRs #52, #51, #50 and #42 show successful agent gate and genesis-v05-watch runs on the queried SHAs.
These results are for the queried head SHAs only. A successful PR workflow does not imply all ruleset-required contexts were emitted; exact required-context mapping needs check-runs inspection.

## New structural finding PR-DAG-01 — stacked branches and divergence
Commit comparisons reveal:
- #52 base=agent/process-kill-restore-drill-v01; head=agent/runtime-dag-resume-v01; 3 commits ahead.
- #51 base=agent/dag-retry-runtime-v01; head=agent/process-kill-restore-drill-v01; compare reports ahead 2, behind 11 (DIVERGED).
- #50 base=agent/retry-continuation-v01; head=agent/dag-retry-runtime-v01; 18 commits ahead.
- #42 base=agent/retry-safety-default-deny-v01; head=agent/retry-continuation-v01; 15 commits ahead.
- #40 base=agent/retry-effect-reconciliation-v01; head=agent/retry-safety-default-deny-v01.
- #38 base=agent/retry-fencing-v01; head=agent/retry-effect-reconciliation-v01.
- #45 base=agent/os-process-supervisor-v01; head=agent/process-supervisor-journal-fencing-v01.
This is a stacked PR graph, not 21 independent merge candidates. #51 divergence is a concrete rebase/stack-integrity blocker: reconcile its base/head history before relying on its PR diff or merging #52 above it. For each stack, merge from bottom upward, then update descendants and rerun checks against the final merge base. Avoid merging child PRs directly into main before parent dependencies.

## New CI-12 — PR #46 dedicated multi-host test workflow cancelled
Run: https://github.com/genesis-engine-project/genesis/actions/runs/51267360601
Job `multihost-fencing` was cancelled during step “Fencing epoch, split-brain, restart, race, tamper and fail-closed storage tests”. The general agent PR gate passed, but that does not replace the cancelled dedicated concurrency/race test.
Action: rerun dedicated workflow on exact current head; if cancelled by concurrency policy, inspect cancellation source and use a unique concurrency group or avoid cancel-in-progress for stateful race tests. Do not mark PR #46 ready until the dedicated test has a completed successful run.

## New architecture risk AR-01 — multi-host fencing storage contract must be explicit
PR #46's implementation uses a SQLite WAL journal and local filesystem path. SQLite provides durable transactional coordination for clients sharing one correctly supported database file; it does not, by itself, create a distributed coordination service across hosts. If each host opens its own local database, fencing epochs are not globally serialized and split-brain protection fails. If a shared filesystem is intended, its locking/WAL semantics and failure modes must be explicitly supported and integration-tested.
Required acceptance:
1. Document exact deployment topology and storage backend.
2. Prove all hosts share one authoritative linearizable epoch source.
3. Run two-host concurrent grant/takeover tests against the actual supported storage.
4. Test partition, host pause/resume, stale lease, storage outage, and restart.
5. If SQLite is only single-host, rename/scope feature honestly and defer multi-host guarantee until a supported distributed store exists.
This is an architectural risk pending environment contract, not yet a reproduced runtime bug.

## New quality/portability risk AR-02 — POSIX supervisor relies on Linux /proc identity
PR #43 process supervisor uses /proc/<pid>/stat to discriminate PID reuse. On POSIX systems without Linux procfs (e.g. macOS, BSD), identity lookup returns unavailable and execution outcome becomes UNKNOWN. The module already returns UNAVAILABLE for non-POSIX and documents process identity as UNKNOWN when unavailable, but the platform support contract should be explicit. Either declare Linux-only, or add platform-specific process identity providers and tests. Do not weaken UNKNOWN to NOT_EXECUTED.

## New security boundary finding SEC-01 — generated code execution is not a sandbox
Inspected genesis_loop_v01.py in PR #47. Its module docstring explicitly states generated code executes in a child process with CPU/memory limits only; files and network remain reachable. This is an important documented limitation, not a bug hidden by tests. Any production use with untrusted model-generated code needs OS/container isolation, filesystem/network restrictions, unprivileged identity, syscall controls and resource limits. Do not call subprocess + RLIMIT a security sandbox.

## PR #41 — dependency graph status corrected
The implementation exists in an open PR, not main. The analyzer uses AST, captures immutable source commits and explicitly disclaims complete runtime call graph coverage for reflection, dynamic imports, DI, generated code and cross-language calls. The PR adds a bounded analyzer, tests, manifest and scheduled/dispatch workflow. Workflow run 51265348504 succeeded. Track as “implemented in open PR; review and merge pending”, not “not started” or “done in main”.

## Other PR diff-size / review observations
- #46 adds 585 lines of fencing module + 259 lines tests + workflow; needs a storage topology review before claiming multi-host.
- #43 adds 274 lines supervisor + 170 tests + dedicated workflow; needs Linux-vs-POSIX contract.
- #41 adds 413 lines analyzer + 152 tests + 655-line source repository manifest + workflow.
- #50 adds 215-line DAG bridge + 213 tests and changes runtime/workflow/review manifest.
- #47 modifies genesis_loop_v01.py and its tests; the generated-code sandbox limitation remains material.
These are review priorities, not claims that all changes contain defects.

## Updated priorities
P0:
1. Fix required integrity-contracts/path-filter mismatch (previously confirmed by workflow config; validate with README-only PR).
2. Resolve PR #51 divergence before merging the #50/#51/#52 stack.
3. Rerun PR #46 dedicated fencing test and establish supported shared storage semantics before accepting multi-host guarantee.
4. Verify required check contexts on exact PR heads; ensure every ruleset-required context is produced for every PR and merge_group if merge queue is enabled.
5. Treat generated code execution as untrusted until a real sandbox exists.

P1:
6. Review PR #41 and integrate dependency graph rather than duplicate it.
7. Build explicit stack DAG for #38→#40→#42→#50→#51→#52 and #43→#45; rebase/rerun each child after parent integration.
8. Define Linux-only vs portable process-supervisor support.
9. Add a PR dashboard with head SHA, base SHA, ahead/behind, checks, cancelled runs, review state, and dependency parents.

P2:
10. Finish GitHub repository hygiene from prior report: CONTRIBUTING, CODE_OF_CONDUCT, issue/PR templates, single canonical CODEOWNERS, pyproject tooling baseline, .gitignore, CFF identity, generated README counters.
11. Add security feature verification: secret scanning/push protection, CodeQL/code scanning, dependency review, SBOM/provenance.

## Completion percentages — explicitly scoped
- Main Git tree census: 100% (for current tree snapshot).
- Open PR census: 100% of the 21 currently returned open PRs.
- Commit comparisons: 12/12 for PR #41–#52.
- PR workflow-head checks: 18/18 queried (#35–#52); 17 with successful runs, PR #46 dedicated check cancelled.
- Full review of all 21 PR diffs: incomplete.
- Full runtime/test execution from this audit environment: not performed.
- Cross-host storage integration reproduction: not performed.
- Target main modifications: 0%.
- Overall product completion: not defensibly quantifiable from repository counts or CI green rate.

## Official GitHub references
- Skipped required workflows stay Pending and can block merge: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs
- Required status check troubleshooting and skipped jobs: https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks
- PR templates, code owners, protected branches, rulesets: https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests
- Code owners and ownership of CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- Secure use of GitHub Actions: https://docs.github.com/en/actions/reference/security/secure-use
