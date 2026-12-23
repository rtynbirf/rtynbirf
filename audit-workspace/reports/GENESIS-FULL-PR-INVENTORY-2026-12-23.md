# GENESIS audit progress — full PR patch inventory and CI evidence
Date: 2026-12-23
Target: genesis-engine-project/genesis
Mode: read-only audit of target repository. No target writes, approvals, merges or production actions.

## Current repository baseline
- Public, non-archived Python repository, MIT license.
- Default branch: main.
- Main HEAD observed: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b.
- Commit signature on this HEAD: GitHub API reports verified=true, reason=valid.
- Main push-triggered Actions runs on this SHA: 11 completed/success (8 genesis-v05-watch runs plus GENESIS integrity contracts and pentad among them). Combined commit status endpoint returned no legacy statuses; Actions runs are separate evidence.
- PR #49 exact head SHA 25e5752e5d59fca1ea5104b0edaea0d45f3da9823cd89ca9675fc00937158251: 5/5 workflow runs completed/success, including production validation and genesis-v05-watch.
- PR #52 exact head SHA ad8b217ff35fdecfc4b7d10ec3472b15c86a39e78b17a3c6de235a92689cd0b3: 2/2 observed runs completed/success.
- PR #46 exact head SHA d6d968056b09992720aa896b420fb85f700b4be3267f1aef712caf58b335a5f9: multi-host fencing workflow run cancelled; separate agent gate succeeded. Therefore do NOT report PR #46 CI as all-green.
- Branch protection endpoint returned 403 Resource not accessible by integration. Protection/ruleset status is UNKNOWN, not absent.
- Repository metadata currently allows auto-merge and squash/merge/rebase merge methods. This does not itself mean they are used.
- Repository metadata reports open_issues_count=21; GitHub counts open PRs in this aggregate. Separate issue search previously returned zero actual open issues. Keep these measures distinct.

## PR inventory and patch acquisition
All 21 open PRs were enumerated and patch payloads were obtained:
#28, #30, #32, #35, #36, #37, #38, #39, #40, #41, #42, #43, #44, #45, #46, #47, #48, #49, #50, #51, #52.
- Patch acquisition: 21/21 = 100%.
- Full line-by-line code/security review with independent execution, all exact-head checks and review-thread resolution: not complete. Patch acquisition is not full review.
- 8 draft PRs in the earlier inventory: #28, #43, #45, #46, #49, #50, #51? (Reconcile current draft flags directly before publishing any draft count; PR state can change.) Do not rely on the earlier count without refresh.

## Newly established implementation evidence from patch contents

### PR #28 — local OS process lifecycle adapter
Adds process launch/wait, durable invocation record, /proc start-time identity, terminal receipt and conservative UNKNOWN/NO_RETRY recovery. Explicitly cannot reattach/reap a child after supervisor restart; record digest is unkeyed, not signer authentication. Not a host daemon, sandbox, distributed lease or release authority.

### PR #30 — 92-repository census and organization session record
Adds two census JSON snapshots and source-pin comparison evidence. The documents claim 92/92 public repositories were enumerated, HEAD captured, and two runs had no differences; 10 pinned source commits are reachable, while all 10 current HEADs differ from pinned baseline (expected active development, not necessarily drift failure).
Important governance/security concern: the PR's session document states that organization settings were applied including Actions allowed_actions=all, SHA pinning not required, default workflow token permissions=write, permission to approve PR reviews, member repository creation enabled, and that branch protection/rulesets were absent on 24 branches at that session time. These are author-authored session claims, not independently verified current organization settings. The GitHub connector cannot read organization admin settings. Treat as HIGH PRIORITY verification and least-privilege review, not as confirmed current state. Recommended baseline: pin actions to full commit SHAs, default GITHUB_TOKEN read-only, narrow allowed actions, require review and required checks, protect main, restrict who can approve/merge, and audit org-level repo creation rights.

### PR #32 — worker callable/source binding
Adds builder-supplied worker_source_sha256 equality check against tested source bytes. This closes a simple mismatch path but remains an attestation from builder adapter; digest equality does not prove a Python callable is semantically equivalent to those bytes. Need isolate/reconstruct callable from the exact artifact or verify builder attestation in a trusted execution boundary.

### PR #36 — event-time temporal integrity
Adds criteria revisions selected by event time and immutable assessment history/hash chaining. Need audit trusted time source, revision authority, append-only storage, concurrency/rollback, and criteria callback provenance. Caller-supplied timestamps and criteria do not automatically provide trusted temporal truth.

### PR #37 — dynamic episode registry
Replaces hard-coded episode JSON filenames with dynamic discovery and validation; catches malformed entries and duplicate identifiers. Need confirm symlink/path traversal policy, canonical ID normalization and behavior for nested/hidden/unexpected files.

### PR #39 — immutable source pin verifier
Checks source commit existence and pinned Git blob SHAs. Workflow has least-privilege contents:read and pinned action SHAs. This proves object identity/reachability, not behavior, safety, license compatibility, or donor admission. Tree truncation/network failures should remain UNKNOWN, never silently PASS.

### PR #41 — tracked Python dependency graph
Adds a static AST-based import and same-file call graph across 92 public repositories at pinned HEADs. Its own docstring explicitly excludes reflection, dynamic imports, DI, generated code and cross-language calls. It is not a complete runtime dependency graph. Archive size limits and skipped files must be represented in output as coverage gaps.

### PR #42 — single-host retry continuation
Adds one-shot dispatch fence; PREPARED -> UNKNOWN is a one-way transition before worker invocation; worker return is explicitly untrusted and awaits Witness reconciliation. Tests cover duplicate delivery, crash before dispatch and after dispatch. The test verifier is lambda _: True, so tests exercise control flow, not independent evidence authenticity.

### PR #47 — process contract identity validation
Rejects duplicate process IDs, duplicate outputs and malformed contract structures before LLM execution. Useful input-hardening. Need inspect all field validation, duplicate producer semantics, and whether contract IDs/outputs are normalized consistently.

### PR #49 — real episode-engine read-only preflight
Adds --check-inputs and calls the actual apo-chemu EP002 engine before ART/ASSEMBLE/VERIFY; validates 42 referenced audio inputs and checks that preflight does not mutate release artifacts; missing audio input fails closed. PR exact-head CI: 5/5 success observed. It does not render/release EP003; project freeze and production HOLD remain. Existing full G0-G7 acceptance, OS-level isolation, full media QA and human approvals remain out of scope.

### Earlier reviewed patch groups
#35 retry authorization fence; #38 side-effect intent/reconciliation ledger; #40 retry default-deny; #43 POSIX process supervision; #44 real process-kill recovery drill; #45 process journal reservation hardening; #46 local SQLite fencing epochs; #48 capability passport pre-gate; #50 DAG bridge; #51 process-kill continuation; #52 runtime DAG resume.
For #46, observed PR-head workflow run 51267360601 is CANCELLED; do not treat as green. Tests against separate connections/threads to a local SQLite file are not a real cross-host coordination test. A check-then-external-write sequence needs downstream atomic stale-epoch rejection.

## Priority risk register
1. CRITICAL/HIGH governance verification: PR #30 records organization-wide Actions settings with all actions allowed, SHA pinning disabled, write-default token, approval capability and no branch protection at that time. Current org settings are inaccessible to this connector; owner/admin must verify immediately and adopt least privilege.
2. HIGH multi-host fencing: PR #46 lacks evidence of a shared distributed coordination topology and downstream atomic fencing. Its dedicated CI run was cancelled.
3. HIGH Witness independence: callback-based verifier and tests returning True do not establish independent verification, key separation, signer authenticity or replay protection.
4. HIGH production admission: preflight is not production acceptance; apo-chemu remains frozen/blocked; no production release should be inferred.
5. MEDIUM retry idempotency: worker self-declaration is not provider-side dedupe proof; use provider idempotency and reconciliation.
6. MEDIUM source graph completeness: Python static graph cannot represent dynamic/runtime/cross-language dependencies.
7. MEDIUM evidence semantics: source pins prove bytes/objects, not code behavior or license/operational safety.
8. MEDIUM documentation drift: constitution, agent instructions, TODO, known issues and migration records must be reconciled to one versioned status ledger.
9. UNKNOWN branch protection/ruleset status due GitHub integration 403; not evidence of no protection.
10. UNKNOWN full exact-head CI and review status for all 21 PRs. Selected exact-head runs above are verified; do not generalize to all PRs.

## Bugs vs gaps
No confirmed exploitable code defect has yet been established by this patch-level review. The highest-confidence findings are acceptance/security gaps. Candidate code review targets:
- #28/#43/#45: PID identity race, file ownership/modes, symlink/TOCTOU and fsync ordering.
- #36: trusted timestamp, append-only semantics, concurrent revisions, replay and criteria authority.
- #37/#47: canonicalization, duplicate identities and malformed nested structures.
- #41: graph coverage accounting and archive truncation handling.
- #46: stale token TOCTOU, database placement/locking, epoch monotonicity and external enforcement.
- #49: preflight report parser, path confinement, timeouts, subprocess environment and ensure no mutation before all gates.
- #52: artifact/task cache invalidation when worker, plan, schema or verifier version changes.

## Features recommended
P0: org-level least-privilege policy; branch protection/rulesets; provider-side atomic fencing and idempotency; separately deployed Witness with independent credentials and signed/expiring evidence; production gate manifest; adversarial fault injection at every side-effect boundary.
P1: SLSA provenance from trusted ephemeral CI; SBOM and dependency/license scanning; policy-as-code for required checks; schema migrations and backup/restore drills; end-to-end OpenTelemetry traces; durable shared coordination backend; secret scanning and security advisory process.
P2: run replay/audit UI; capability lifecycle discover→sandbox→test→independent accept→admit→monitor→revoke; separate semantic, visual, rights and human editorial QA.

## Percentages — defensible only
- PR inventory: 21/21 = 100%.
- PR patch acquisition: 21/21 = 100%.
- Exact-head CI verified for selected PRs only: #49 5/5 success; #52 2/2 success; #46 dedicated fencing workflow cancelled. Do not assign a repository-wide CI percentage from selected PRs.
- Full independent code review: 0/21 complete.
- Product completion: NOT ESTABLISHED; denominator of versioned acceptance criteria is not yet fixed.
- Migration census evidence in PR #30: claims 92/92 public repositories enumerated, not 92/92 technically audited.

## Best-practice references
- NIST SP 800-218 SSDF v1.1 final: https://csrc.nist.gov/pubs/sp/800/218/final
- OpenSSF Scorecard: https://scorecard.dev/ (heuristic diagnostic, not definitive verdict)
- SLSA v1.1 FAQ/provenance: https://slsa.dev/spec/v1.1/faq
- OWASP Software Supply Chain Security Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html

## Next actions
1. Verify current organization settings with an organization admin (connector cannot read org admin APIs).
2. Review exact changed lines and tests of all 21 PRs, beginning with PR #30 governance and PR #46 fencing.
3. Fetch all exact-head Actions runs, review submissions, unresolved threads and dependency/base graph.
4. Audit all workflow YAML for permissions, action pinning, path filters, secrets, concurrency, required checks and artifact handling.
5. Build module map and requirement/evidence matrix.
6. Execute tests in isolated reproducible environment; no local execution is claimed in this audit.
7. Score each subsystem PASS/PARTIAL/FAIL/UNKNOWN against explicit acceptance criteria.

