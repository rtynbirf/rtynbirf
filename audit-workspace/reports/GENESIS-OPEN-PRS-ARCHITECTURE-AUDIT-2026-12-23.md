# GENESIS — open PR, architecture and multi-host safety audit
Date: 2026-12-23
Repository: genesis-engine-project/genesis
Main SHA inspected: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b
Audit workspace: rtynbirf/rtynbirf
Scope: read-only inspection; no changes to target repository.

## Executive status
This pass enumerated all 21 open PRs, retrieved metadata and changed filenames for all 21, and inspected targeted patches for 11 PRs, with deeper source review of the multi-host fencing, process supervisor, dependency scanner, retry ledger/continuation, capability passport and DAG bridge work. Five PR head commits were checked for associated pull_request workflow runs.

The PR portfolio is not a flat list: several branches are intentionally stacked. A merge sequence must respect the base-branch dependency chain. In particular:
- #43 process supervisor -> #45 journal reservation/fencing -> #44 crash recovery follow-up.
- #35 retry fence -> #38 effect ledger -> #40 default-deny runtime retry -> #42 continuation -> #50 DAG bridge -> #51 process-kill restore -> #52 runtime DAG resume.
- #46 multi-host fencing is currently based directly on main, not integrated into the retry continuation/DAG chain.
- #41 source dependency graph and #39 source pin verifier are separate main-based capabilities.
Do not merge stacked PRs directly into main out of order or merge a child while its parent is absent.

## 1. Complete open-PR census
21 open PRs found at inspection:
#52 Resume DAG Runtime after witnessed supervised continuation
#51 Prove retry continuation across real OS process termination
#50 Bind supervised retry continuation to DAG execution and artifact publication
#49 Require real episode-engine preflight before production mutations
#48 Add fail-closed capability passport acceptance pre-gate
#47 Reject ambiguous process identities in GENESIS loop contracts
#46 Add durable multi-host fencing with fail-closed epochs
#45 Fence process journal creation against concurrent dispatch
#44 Prove fail-closed recovery after hard OS-process termination
#43 Implement durable POSIX worker process supervision
#42 Add supervised one-shot retry continuation
#41 Build full tracked-Python source dependency graph
#40 Default-deny runtime retries without explicit worker safety
#39 Verify immutable source commit and capability blob provenance
#38 Add durable side-effect intent and reconciliation ledger
#37 Make episode registry validation dynamic on current main
#36 Implement event-time temporal integrity assessment and immutable review receipts
#35 Add durable single-use retry fencing
#32 Bind evolved runtime workers to independently tested source bytes
#30 docs(migration): G0 census evidence 92/92 + session green-light log
#28 Implement durable OS-process supervision and crash-safe recovery classification

## 2. CI evidence for selected PR heads
Observed pull_request runs:
- #52: agent PR gate SUCCESS; genesis-v05-watch SUCCESS.
- #51: agent PR gate SUCCESS; genesis-v05-watch SUCCESS.
- #50: agent PR gate SUCCESS; genesis-v05-watch SUCCESS.
- #41: dependency discovery SUCCESS; agent PR gate SUCCESS.
- #46: agent PR gate SUCCESS; dedicated multi-host fencing workflow CANCELLED.
Important: success of the agent gate does not imply the dedicated workflow ran. #46's dedicated test workflow was cancelled at the time checked; do not report the PR as fully green until a fresh successful run is observed.
Other PR head checks were not fetched in this pass. Status of their current exact head commits remains UNKNOWN.

## 3. New critical finding MHF-01 — PR #46 does not yet prove true multi-host fencing (CRITICAL for distributed deployments)
Evidence:
- multihost_fencing_v01.py implements its durable store with SQLite WAL.
- Official SQLite WAL documentation states all processes using the database must be on the same host; WAL does not work over a network filesystem because the wal-index depends on shared memory.
- The PR's “concurrent acquirers” test uses Python threads and separate SQLite connections within one process/host, not two independently scheduled machines.
- The PR's split-brain test simulates host A and host B in one test process with a shared local database.
- The side_effect_ledger helper calls check_write(token), then appends to a local list. This does not make the fencing check atomic with a real provider mutation.

Why this matters:
1. A local SQLite WAL database is suitable for multiple processes on one host, not a shared multi-host lease service.
2. Even with a correct remote coordinator, a check-then-act sequence can race: host A checks epoch 1 as valid; host B takes over with epoch 2; host A then performs the external write. A fencing token is effective only if the protected resource/provider itself atomically rejects stale epochs, or the operation is serialized through a trusted executor that does so.
3. A client-side check cannot by itself guarantee exactly-once or prevent stale writes after the check.

Required redesign before claiming multi-host safety:
- Replace SQLite WAL shared-file coordination with a server-side transactional coordinator or a proven consensus/lease service (e.g. PostgreSQL row-lock/transaction with a single authoritative database, etcd/ZooKeeper/Consul, or cloud-native conditional writes). Select one based on deployment topology and operational needs.
- Require every protected external sink to enforce a monotonically increasing fencing epoch atomically with the mutation. If a provider cannot enforce fencing, route operations through a single trusted gateway or mark the capability as not multi-host safe.
- Define lease clock semantics, monotonic vs wall clock, coordinator failover, partitions, stale coordinator behavior, and recovery after storage restore.
- Add integration tests using separate OS processes and, before claiming distributed correctness, separate hosts/containers connected only through the actual coordinator. Inject network partition, delayed stale writer, coordinator outage, failover and provider timeout.
- Rename current module/claim to “single-host/multi-process fencing prototype” until these gates pass, or keep it explicitly experimental.
References: https://www.sqlite.org/wal.html ; https://www.sqlite.org/howtocorrupt.html

## 4. New MHF-02 — fencing is not enforced by the resource itself (CRITICAL)
The PR documentation itself says callers that skip check_write are outside the safety envelope. However, check_write followed by a separate provider call is vulnerable to a TOCTOU race unless the provider mutation validates the epoch in the same atomic operation.
Fix: expose a provider adapter contract like apply(resource, epoch, idempotency_key, payload), where the destination atomically stores/rejects epoch and operation. Tests must pause the stale host between check and mutation, grant a new epoch, then prove the old operation is rejected at the sink. A test that only checks the coordinator's verdict is insufficient.

## 5. New SUP-01 — process supervisor journal reservation is a necessary parent dependency
PR #43 originally creates the child process before writing the STARTED journal event. A crash in that window can leave an external process without a durable identity record.
PR #45 adds exclusive O_CREAT|O_EXCL|O_NOFOLLOW reservation, fsyncs the reserved file and parent directory before dispatch, and treats an empty reservation as UNKNOWN. This is the correct direction and must be merged/tested as part of the supervisor foundation, not treated as optional cleanup.
Additional review gates:
- verify parent directory and every path component against symlink substitution and unsafe ownership/permissions;
- test crash at every boundary: reservation, directory fsync, Popen return, STARTED append, child completion, FINISHED append;
- ensure cleanup does not remove a reservation for an execution whose child may have started;
- retain bounded output capture without allowing unbounded temporary-disk growth (current implementation spools full stdout/stderr to temporary files before truncating the receipt).

## 6. New RETRY-01 — retry chain has strong fail-closed direction but not production proof
Positive evidence:
- #40 makes retries default-deny and requires worker retry_safe=True.
- #35 persists single-use retry claims.
- #38 persists effect intent and requires independent outcome observation.
- #42 binds continuation to the durable token and idempotency contract.
- #50 binds continuation to DAG task and gates publication on witness/read-back/output verification.
- #51 adds process-kill/reopen tests across durable SQLite files.
- #52 attempts to resume ordinary DAG execution after witnessed publication.

Remaining gaps:
- retry_safe=True is a declaration, not independently verified provider idempotency.
- test callbacks use evidence_verifier=lambda _: True in synthetic tests; this proves orchestration behavior, not real signature, identity or evidence custody.
- the current process-kill tests use multiprocessing.get_context("fork"), making them POSIX-specific. Current Ubuntu CI supports that, but supported platform claims must be explicit.
- #51 tests use os._exit to terminate child at specific points; add kill-after-real-provider-acceptance-before-receipt and duplicate-delivery drills against a controllable provider emulator.
- #52 uses in-memory/catalog/cache behavior in its integration test; require restart/reopen of the Runtime artifact store and task cache across a fresh engine process before calling recovery durable end-to-end.
- validate plan digest, run ID, process contract, worker version, artifact parent lineage and approval evidence on every resume path, not only in the bridge's first dispatch.
- do not claim exactly-once semantics; state the narrower guarantee: durable single-dispatch fencing plus idempotent provider contract and independently witnessed reconciliation, subject to sink support.

## 7. New DAG-01 — runtime resume API needs stale-plan and cache replay acceptance
PR #52 adds resume_after_supervised_continuation(plan, task_id, effect_id, observation, ...), checks READY and approval evidence, reconciles and republishes, then calls execute(plan, max_retries=0).
Acceptance tests should prove:
- the supplied plan is the exact original plan digest bound to the failed run;
- no unrelated plan can reuse the task/effect identity;
- a task ID cannot be rebound to a different process contract or worker implementation;
- all cached upstream outputs are revalidated against artifact content/record digests and lineage after restart;
- only downstream tasks execute, while already accepted tasks are not re-run;
- stale or changed plan is BLOCKED;
- human approvals are bound to exact plan digest, target action and expiry/revocation state.
The current test is useful but does not yet demonstrate all of these conditions.

## 8. New DEP-01 — source dependency graph is a useful census, not a complete dependency graph
PR #41's source explicitly states that it discovers Python imports and conservative same-file calls, and does not claim a complete runtime call graph. It scans pinned default-branch archives with explicit byte/file limits. This is useful for source inventory and migration planning.
Required additions before using it as the sole basis for file moves:
- dynamic imports, plugin registries, importlib, reflection, dependency injection, entry points, generated code and subprocess boundaries;
- non-Python edges: shell scripts, workflow YAML, Dockerfiles, config references, data schemas, docs/links and generated artifacts;
- runtime import tracing and test coverage mapping;
- cross-repository dependency/version compatibility and license constraints;
- unresolved edges classified as UNKNOWN, never assumed absent.
Keep the graph's stated scope honest: static Python dependency evidence, not the complete system dependency graph.

## 9. New CAP-01 — capability passport is a completeness pre-gate, not proof
PR #48 is careful to say it does not authenticate evidence truth or grant admission. This is correct. The validator checks required fields, digests and producer/verifier IDs, but a self-reported JSON passport can still claim arbitrary PASS statuses and evidence references. Keep the output label READY_FOR_INDEPENDENT_ACCEPTANCE, never PASS/ADMITTED. A separate verifier must retrieve exact source and target blobs, validate signed CI attestations, bind evidence to exact commit/run/workflow identity and verify independent signer custody.

## 10. Repository and GitHub standards — refreshed action list
Prior hygiene audit findings remain:
- README identity/status drift (v0.5 framing and stale counts).
- CITATION.cff points to genesis-v05 instead of genesis-engine-project/genesis.
- duplicate root and .github CODEOWNERS.
- missing CONTRIBUTING.md, CODE_OF_CONDUCT.md, issue forms and PR template.
- missing pyproject.toml/canonical Python developer-tool configuration.
- path-filtered required integrity workflow risk.
- classic branch-protection API read was 403; settings not confirmed beyond visible main ruleset.
Additional best-practice actions:
1. Require at least one independent PR approval on main; use CODEOWNERS for critical paths and protect CODEOWNERS itself.
2. Require conversation resolution, unique required check names, strict up-to-date checks and expected GitHub App identity for critical statuses.
3. Keep default GITHUB_TOKEN read-only; scope contents:write only to the exact writer job and path. Maintain action SHA pinning or adopt workflow dependency lockfiles.
4. Add CodeQL workflow scanning, dependency review on PRs, secret scanning and push protection where available, Dependabot alerts and grouped update policy.
5. Add SBOM and provenance attestation for releases; publish checksummed build artifacts and release notes.
6. Add a release branch/tag policy, signed release artifacts, supported Python/platform matrix, and documented deprecation policy.
7. Add issue/PR templates, triage labels, support policy and a public roadmap.
8. Keep generated evidence separate from source-of-truth docs; generate counters and capability dashboards rather than hand-editing them.

Official GitHub references:
- Required checks/rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- Workflow path filtering and pending required checks: https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow
- CODEOWNERS and required owner approval: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- Protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- Secure Actions usage: https://docs.github.com/en/actions/reference/security/secure-use

## 11. Updated progress percentages
These are audit coverage metrics, not product completion:
- Open PR census and metadata: 21/21 = 100%.
- Changed-file inventory: 21/21 = 100%.
- Targeted patch review: 11/21 = 52.4%.
- Exact-head workflow run checks: 5/21 = 23.8%.
- Full diff + source-level review of every PR: 0/21 complete; still outstanding.
- Main tracked-tree inventory from previous report: 100% for inspected SHA.
- Full workflow source review: incomplete.
- Runtime execution by this audit: not performed.
- Admin-only repository settings: UNKNOWN.
- Target repository modifications: 0.

Do not calculate overall GENESIS completion until a weighted capability/requirement catalogue exists with evidence. Count only a capability that has an acceptance criterion, implementation, automated test, CI evidence, independent verification where required, and explicit production boundary.

## 12. Next execution order
P0:
1. Resolve PR #46 naming/architecture gap: single-host prototype vs real multi-host coordinator; enforce fencing at destination atomically.
2. Finish #43 -> #45 supervisor base chain and run crash-window tests.
3. Validate retry/DAG stacked chain in order (#35 -> #38 -> #40 -> #42 -> #50 -> #51 -> #52); do not merge children out of order.
4. Re-run #46 dedicated workflow and inspect why prior run was cancelled.
5. Add real provider emulator test for timeout-after-acceptance, duplicate request and stale fencing epoch.

P1:
6. Complete source-level review for remaining 10 open PRs.
7. Expand #41 dependency graph to non-Python/static and runtime evidence.
8. Complete capability passport independent evidence retrieval/attestation.
9. Fix README, CITATION, CODEOWNERS, CONTRIBUTING and Python tooling.
10. Add required CI aggregator to remove path-filter pending-check risk.

P2:
11. Build machine-readable capability-to-evidence traceability and weighted score.
12. Migrate source/test/docs layout only after dependency graph and compatibility map.
13. Add SBOM, provenance attestations, release policy and supported-platform matrix.

## Sources
- SQLite WAL: https://www.sqlite.org/wal.html
- SQLite corruption and filesystem locking: https://www.sqlite.org/howtocorrupt.html
- GitHub Actions path filtering: https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow
- GitHub ruleset checks: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- GitHub CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- GitHub secure Actions: https://docs.github.com/en/actions/reference/security/secure-use
