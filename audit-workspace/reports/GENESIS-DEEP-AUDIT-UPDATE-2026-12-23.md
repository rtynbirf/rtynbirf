# GENESIS audit — evidence update
Date: 2026-12-23
Target: https://github.com/genesis-engine-project/genesis
Mode: read-only audit of target. Report stored in isolated personal audit branch.

## Executive status

This is an evidence-based interim audit, not a product certification. No target PR was approved or merged, no target branch was modified, and no production run was initiated.

### Coverage metrics (do not confuse with product completion)
- Open PR inventory: 21/21 enumerated (100%).
- PR patch bodies fetched for 11 PRs: #35, #38, #40, #43, #44, #45, #46, #48, #50, #51, #52 (11/21 = 52.4% patch acquisition).
- Full code review with every changed line, exact head-SHA CI, dependency stack, review threads, and reproducible local tests: 0/21 completed (0%).
- Main branch earlier observed HEAD: 6357fead7f43e62bc147872d26b5ae53d7e53484.
- Earlier main branch CI observation: 3 successful workflow runs at that SHA; not proof of full correctness.
- Open issue search: 0 results; not evidence that no defects exist.
- Product completion: NOT SCORABLE until maintainers' acceptance criteria are enumerated and mapped to executable evidence.

## What appears implemented in PR patches (implementation claims and code observed, not independently executed here)

1. PR #35 — SQLite/WAL single-host retry authorization fence, transactionally consumes a retry authorization, unique (execution_id,next_attempt), deterministic idempotency token; includes concurrent process race and reopen durability tests. Explicitly does not launch worker, reconcile provider effects, or provide multi-host consensus.
2. PR #38 — side-effect intent/reconciliation ledger keyed by retry token and effect name; supports idempotent intent, payload conflict rejection, independent-observer evidence fields, UNKNOWN state. No provider is called; no provider adapter or exactly-once guarantee.
3. PR #40 — runtime retries default-deny; generic workers require retry_safe=True and positive caller retry budget. The flag is a declaration, not proof of provider idempotency.
4. PR #43 — POSIX process supervisor, process groups, fsynced receipts, timeout/termination, interrupted run classification, trusted host-side command adapter. Explicitly not a sandbox or distributed lease service.
5. PR #44 — hard OS process-kill recovery drill. It verifies fail-closed behavior and refuses resume absent independent NOT_EXECUTED evidence; not full media restore/rollback acceptance.
6. PR #45 — concurrent journal reservation hardening, no-follow handling and UNKNOWN for empty reserved journal. Patch needs full race/security review (open flags, permissions, symlink/TOCTOU behavior, fsync ordering).
7. PR #46 — SQLite WAL fencing ledger with monotonic epochs and hash chain. Tests create multiple store objects/threads against the same local SQLite path and simulate host identities; they do not establish a deployed multi-host coordination topology. Module explicitly says callers must present token to executor; the demonstrated test helper checks token then appends to a local Python list. It does not show downstream provider atomically rejecting stale epochs at effect commit time.
8. PR #48 — capability passport completeness pre-gate. Status READY_FOR_INDEPENDENT_ACCEPTANCE is correctly distinct from PASS/ADMITTED. Passport validation checks presence and formats, but the evidence truth and independent admission remain external.
9. PR #50 — DAG bridge connecting continuation and artifact publication; downstream task blocked until witness. Full provider contract and independent verifier behavior require integration review.
10. PR #51 — real OS process exit drill using multiprocessing/fork and os._exit; restart reads durable SQLite ledgers and is expected to avoid duplicate dispatch. This is stronger than exception-only tests, but it does not demonstrate host loss, network partitions, provider-side dedupe, or full production recovery.
11. PR #52 — runtime resume after supervised continuation and artifact publication. Acceptance depends on injected evidence_verifier/output_verifier callbacks; tests use lambdas returning True, which proves control flow under a passing verifier, not the independent verifier's correctness.

## Highest-priority risks / findings

### R1 — HIGH: multi-host fencing is not yet demonstrated end-to-end
PR #46 is a durable local fencing ledger, but a check_write() decision followed by an external side effect is a check/use gap. A stale host can pass a check, pause, lose its lease, then resume and call the provider after a newer host has taken over. Unless the provider/resource atomically checks the fencing epoch at the actual write/commit point, local fencing alone cannot prevent that stale write. The local SQLite/thread tests do not establish a safe cross-host shared-store deployment.
Required acceptance: use a coordination backend with a documented multi-host consistency/locking model; propagate monotonically increasing epochs into the downstream resource; resource rejects stale epochs atomically; adversarial test pauses host A after check, host B takes over and writes, then A resumes and must be rejected by the resource.

### R2 — HIGH: independence of Witness/verifier is injectable, not proven by control-flow tests
PR #38/#48/#50/#52 depend on observer/verifier callbacks and evidence digests. A digest binds bytes, not truth. Tests with lambda _: True only show successful branch behavior. Need a separately deployed/credentialed verifier, trust-root/key lifecycle, signed evidence, replay/expiry protection, verifier failure/unavailability tests, and common-mode analysis.

### R3 — HIGH: production remains blocked by project-authored gates
PR descriptions and project limitations explicitly keep production disabled / not admitted pending external provider contracts, approved Docker image, media store retention/replication, human sign-offs, and independent acceptance. Do not equate synthetic tests with production readiness.

### R4 — MEDIUM: retry-safe worker declaration is not idempotency proof
PR #40's retry_safe=True is an assertion by the worker author. Require capability-contract review and provider-side idempotency key semantics or read-after-write reconciliation before retries of external effects.

### R5 — MEDIUM: documentation/architecture state drift
AGENTS.md role and account initiative references differ from Constitution §7's exclusive target-repository rule. TODO.md and KNOWN_ISSUES.md still describe some genesis-v05 items while newer PRs partially implement them. Establish one current, versioned status source; historical ledgers should be explicitly marked historical and cross-linked.

### R6 — MEDIUM: CI path filters and policy coverage need audit
Several PRs append new files to the legacy genesis-v05-watch workflow's path filters and add focused tests. Need ensure each security-critical source file is paired with tests, test paths trigger for all relevant changes, workflow_dispatch/push behavior is intentional, and required checks cannot be skipped by path filtering. Verify action pinning and permissions across all workflows.

### R7 — UNKNOWN: target branch protection, rulesets, security advisories, release artifacts and deployment
Earlier connector request did not establish these controls. They remain UNKNOWN, not absent.

## Bug status

No confirmed exploitable code defect has been established from the partial patch review alone. The following are confirmed acceptance gaps or risks, not asserted code bugs:
- Multi-host fencing lacks downstream atomic enforcement evidence.
- Verifier independence and evidence authenticity are not established by passing lambdas.
- Provider exactly-once semantics are not established; project docs appropriately avoid claiming them.
- Full production restore/rollback and production release remain blocked.

Potential code-level review targets:
- PR #45 journal creation/reservation race, no-follow semantics and file mode/ownership behavior under concurrent processes.
- PR #46 clock assumptions, TTL/epoch semantics, SQLite file placement/locking, database tamper model, and downstream fencing enforcement.
- PR #52 artifact cache fingerprint and task reuse invalidation across code/version/contract changes; ensure resume cannot reuse stale outputs after a changed worker or plan.

## Feature proposals, prioritized

P0 — Before any production/external side effects
1. Provider fencing adapter: pass epoch/idempotency token to the external provider; provider atomically rejects stale epochs and deduplicates same token.
2. Independent Witness service: separately deployed verifier, separate credentials and trust roots; signed evidence with subject digest, verifier identity/version, timestamp, expiry/nonce, policy version.
3. Production gate manifest: explicit machine-readable requirements for sandbox image digest, network/credential isolation, storage retention/replication/GC, backup/restore, human approval and rollback.
4. Fault-injection integration suite: pause/resume stale host, kill worker at every side-effect boundary, duplicate delivery, provider timeout after commit, network partition, DB corruption, clock skew and restore.

P1 — Reliability and maintainability
5. Replace ad hoc local SQLite for distributed coordination with a supported transactional coordination service or a documented single-host deployment restriction. Do not put SQLite WAL on arbitrary network filesystems.
6. End-to-end observability: trace_id/run_id/task_id/effect_id/epoch/artifact_id; structured events, metrics for UNKNOWN, duplicate suppression, stale-epoch rejection, retry outcomes and recovery latency.
7. SBOM + dependency scanning + signed build provenance + release attestations; verify artifacts from isolated CI builders.
8. Versioned contracts and schema migration tests for journals, passports, manifests, and artifact cache.

P2 — Product capabilities
9. Explicit run replay UI/CLI showing provenance, state transitions, unresolved UNKNOWN and human approval points.
10. Capability lifecycle: discover → propose → sandbox → test → independent accept → admit → monitor → revoke, with rollback evidence.
11. Semantic/visual/editorial/rights QA as separate claims; technical artifact integrity must not imply content correctness or aesthetic acceptance.

## Standards and current reference basis
- NIST SP 800-218 SSDF v1.1 is final; SP 800-218 Rev.1 / SSDF 1.2 is an Initial Public Draft published 2025-12-17, not final.
- OpenSSF Scorecard: automated checks for source, build, dependencies, tests and maintenance posture; use as evidence input, not a single quality verdict.
- OWASP Software Supply Chain Security Cheat Sheet: dependency inventory/SBOM, secure VCS, least privilege, signed artifacts, build isolation, provenance and monitoring.
- SLSA-style provenance: builder-generated, verifiable evidence linking artifacts to source, build platform and process.

## Next measurable work
1. Fetch all 21 PR metadata, file lists, diffs, review submissions, review threads and check-runs.
2. Build dependency DAG for stacked PRs; identify base/head conflicts and merge ordering.
3. Audit every workflow YAML: permissions, pinned actions, path filters, secrets, concurrency, artifact handling, required status.
4. Inspect changed source modules and test assertions, not only PR descriptions.
5. Reconcile current source tree with KNOWN_ISSUES/TODO/REVIEW_PACKAGE.
6. Run reproducible tests only in a safe isolated environment; this connector currently provides GitHub read/write APIs, not a local execution environment, so test execution is not claimed.
7. Publish acceptance matrix per subsystem with PASS/PARTIAL/FAIL/N/A/UNKNOWN and evidence URL + SHA.

## Reference links
- NIST SSDF v1.1: https://csrc.nist.gov/pubs/sp/800/218/final
- NIST SSDF 1.2 initial public draft: https://csrc.nist.gov/pubs/sp/800/218/r1/ipd
- OpenSSF Scorecard: https://scorecard.dev/
- OWASP Software Supply Chain Security Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html
- OpenSSF projects / SLSA: https://openssf.org/projects/
