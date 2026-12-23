# GENESIS repository audit — interim evidence snapshot
Date: 2026-12-23
Target: https://github.com/genesis-engine-project/genesis
Scope: read-only inspection; no target-repository writes, merges, approvals, or production actions.

## Evidence baseline
- Default branch: main.
- Previously observed main HEAD: 6357fead7f43e62bc147872d26b5ae53d7e53484 (PR #46 reports the same base revision).
- Open PRs: 21 (GitHub search result, 2026-12-23).
- Draft PRs: 8; non-draft open PRs: 13.
- Open Issues search: 0 (does not establish absence of defects).
- Earlier observation: 3 successful Actions runs on the then-observed main HEAD. These do not establish whole-system correctness.
- Main branch protection/rules were not readable in the earlier audit; status remains UNKNOWN.

## Governance/document conflict
- AGENTS.md directs agents to consult the account-wide INITIATIVES register and role matrix; its local role label is “Operator Genesis, lattice and fixed-point experiments”, and says no direct task means UNKNOWN/NO DIRECT TASK.
- GENESIS_CONSTITUTION.md §7 explicitly says historical account rtynbirf is read-only and the exclusive target is genesis-engine-project/genesis.
- The target repository's own TODO.md and KNOWN_ISSUES.md still label their scope “genesis-v05” and contain a legacy-looking task ledger. This is a material documentation/ownership-scope ambiguity. Resolve with a recorded maintainer decision; do not silently override either rule.
- Constitution §11 says a PR, green CI, or synthetic fixture is not completion; actual requested artifact, lineage, independent verification, authority and reproducible release evidence are required.

## Confirmed documented limitations (not automatically bugs)
- Witness shares generator rule semantics; independent semantic implementation is open.
- Runtime v0.6 is described as in-memory in KNOWN_ISSUES.md; durable queues, leases, restart recovery, binary media storage and provider adapters are listed as missing there. TODO.md separately claims later durable local registry/resume and media adapters. Reconcile this apparent document drift against current source and exact SHA.
- Distributed execution / inter-process and cross-host leases / shared-store locking / multi-worker deployment remain open in TODO.md.
- Visual/aesthetic QA and release adapters remain open.
- Banach contraction q-hat is sampled, not a proof over all states.
- DAG planning is heuristic; global optimality is not proven.
- Automated invention/compilation of new executable operation types is incomplete.

## PR queue: observed scope and declared implementation
- #28 local OS-process supervision/recovery classification; explicitly not a distributed scheduler or full production supervisor.
- #30 G0 census evidence for 92 source-account repositories; a census is not a functional audit.
- #32 worker source-byte/runtime-callable binding; builder attestation is not proof of semantic equivalence.
- #35 durable single-use retry fence; single-host boundary.
- #36 event-time temporal integrity receipts; criteria supplied by caller, governance/independent review remain open.
- #37 dynamic episode registry validation.
- #38 durable side-effect intent/reconciliation ledger; single-host, no provider-side idempotency or exactly-once claim.
- #39 immutable source commit/blob provenance; proves Git object identity, not behavior/license compliance.
- #40 default-deny runtime retries; worker retry_safe declaration is not independent proof of provider idempotency.
- #41 tracked-Python static dependency graph across 92 repos; explicitly not a complete runtime graph or multi-language graph.
- #42 supervised one-shot retry continuation; single-host, no provider adapter or multi-host consensus.
- #43 POSIX process supervision; draft, trusted host-side command adapter, not sandbox/distributed fencing.
- #44 OS-process kill recovery drill; blocked recovery on ambiguity, not full media restore.
- #45 concurrent process-journal reservation hardening; draft, stacked on #43.
- #46 multi-host fencing proposal; draft. Its implementation uses a local SQLite database and tests simulate hosts with separate connections/threads to the same local file. This is not yet evidence of a deployed cross-host shared coordination service. Safe external fencing also requires the side-effecting resource/provider to atomically reject stale epochs; a local check followed by an external action has a time-of-check/time-of-use window. Treat as architectural acceptance gap requiring design and adversarial integration tests, not as a confirmed code defect until implementation and deployment model are fully reviewed.
- #47 duplicate/ambiguous process identity validation.
- #48 capability passport pre-gate; explicitly returns READY_FOR_INDEPENDENT_ACCEPTANCE, not PASS/ADMITTED.
- #49 real episode-engine preflight; draft and explicitly not a production render/release.
- #50 DAG bridge for supervised retry/artifact publication; draft, single-host.
- #51 real process-kill drill for retry continuation; draft, single-host.
- #52 DAG runtime resume after witnessed continuation; draft, single-host.

PR body claims and run IDs are author-supplied descriptions unless independently checked against GitHub check-runs for the exact head SHA. No PR was approved or merged by this audit.

## Initial risk register
1. HIGH — multi-host safety not demonstrated by PR #46's local SQLite/thread test topology; require a real coordination topology and downstream-enforced fencing epochs.
2. HIGH — time-of-check/time-of-use risk if external resource does not atomically validate fencing token at commit/apply time.
3. HIGH — governance scope conflict between AGENTS role matrix and Constitution §7 target-repository statement.
4. MEDIUM — TODO/KNOWN_ISSUES version/scope drift; current implementation state must be reconciled to source and CI.
5. MEDIUM — CI evidence must be verified per exact PR head; author prose is not equivalent to check-runs.
6. UNKNOWN — branch protection/ruleset enforcement, security alerts/advisories, release artifacts and deployment state until readable evidence is obtained.

## Percentages — do not conflate
- 21/21 open PRs enumerated: 100% queue enumeration.
- 0/21 PRs fully reviewed at code+tests+exact-head checks at this snapshot: 0% full PR review.
- 0 open Issues found: not a completion metric.
- Repository/product completion percentage: NOT ESTABLISHED. It requires a versioned acceptance-criteria denominator and evidence per criterion.

## Next audit actions
1. Verify all PR head/base SHAs, changed files, dependency/stack relationships, reviews, review threads, and check-runs.
2. Inspect all workflow definitions and verify path filters, permissions, action pinning, required checks and exact-SHA status.
3. Reconcile architecture docs, TODO/KNOWN_ISSUES and current source tree.
4. Build module/dependency map and test matrix; identify tests not executed by CI.
5. Review threat model, authority, sandbox, provider idempotency, multi-host fencing, provenance and release gates.
6. Publish per-subsystem completion scores only after acceptance criteria are enumerated and evidence checked.
