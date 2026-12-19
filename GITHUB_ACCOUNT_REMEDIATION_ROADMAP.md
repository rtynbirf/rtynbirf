# GitHub Account Remediation — Multi-Agent Technical Specification
**Owner:** repository owner / human maintainer  
**Created:** 2026-12-19  
**Status:** Execution plan; agents may claim independent workstreams by opening focused PRs.

## Mission
Turn the account into a maintainable, reviewable engineering portfolio. Every repository must have a trustworthy default branch, every open PR must have a documented reason to remain open, CI must be reproducible, and generated state must not leak into source changes.

This is a coordinated remediation programme, not a bulk-close exercise. The target is quality and traceability, not an arbitrary reduction in PR count.

## Non-negotiable operating rules
1. **Never merge, close, delete, force-push, or rewrite history without explicit human approval.** Agents may prepare PRs and recommend disposition.
2. Never claim CI passed unless checks ran against the exact PR HEAD SHA. Record the SHA and run URLs.
3. One agent = one workstream = one branch/PR. Do not have multiple agents edit the same files concurrently.
4. Start from the current default branch. If a change depends on another PR, declare the dependency and target the dependency branch only when the stack is intentional.
5. Do not commit generated state, caches, local databases, secrets, credentials, personal data, build outputs, or temporary `dm/` sidecars unless the repository explicitly versions them.
6. Never invent approvals, safety sign-offs, test results, measured media values, or production readiness.
7. Preserve unique useful work when superseding a PR. Close old PRs only after the replacement contains all required behavior and a human approves closure.
8. Keep changes minimal, tested, reversible, and documented. No mass formatting or unrelated refactors.
9. Agents must stop and report if permissions, secrets, CI infrastructure, production data, or safety-critical decisions are required.
10. The human maintainer is the final merge authority.

## Agent roles and work packages

### AGENT 0 — Coordinator / auditor (read-only except issue comments)
**Scope:** all repositories accessible to the account.
- Enumerate repositories, default branches, archived status, open PRs/issues, workflows, branch protection, stale branches, and latest activity.
- Build a canonical inventory with: repo, PR/issue number, author, draft/state, base/head SHA, ahead/behind, changed files, CI state, dependencies, duplicate candidates, risk.
- Classify each PR as: READY_FOR_REVIEW, NEEDS_REBASE, BLOCKED_CI, DEPENDENCY_STACK, POSSIBLE_DUPLICATE, SUPERSEDED_CANDIDATE, or NEEDS_HUMAN_DECISION.
- Do not close anything. Publish a dated audit report and update the tracking issue.
**Acceptance:** inventory covers every accessible non-archived repository; all open PRs have a classification and next action; no unverified counts.

### AGENT 1 — GENESIS baseline and production contract
**Scope:** `rtynbirf/genesis-v05`, primarily #148 and the production validator/roadmap files.
- Verify #148 against the current default branch and inspect its exact HEAD checks.
- Establish one source of truth for product/gate counts across roadmap, registry, pipeline snapshot, validator, and release contract.
- Reconcile the known 20/32 vs 20/24 discrepancy using the actual current product set; do not hardcode a count merely to make CI green.
- Add regression tests proving the validator rejects inconsistent counts and accepts a consistent snapshot.
- Keep generated `dm/ledger.jsonl` and `dm/state.json` out of the PR unless the repo explicitly requires them.
**Acceptance:** clean focused diff; validator + unit tests + required production-contract checks pass on exact HEAD; report the resulting canonical count and source files.

### AGENT 2 — GENESIS watcher and authority pointers
**Scope:** `rtynbirf/genesis-v05`, #149 and #142. Coordinate with Agent 1; do not edit the same files simultaneously.
- Rebase/recreate #149 only after the baseline contract from #148 is settled. Verify watcher is read-only and fail-closed.
- Verify #142 authority pointers, canonical TZ references, historical aliases, and all inbound references.
- Compare #142's requirements with #148; retain non-overlapping authority semantics rather than collapsing unrelated work.
- Add tests for missing, stale, ambiguous, and historical pointers.
**Acceptance:** watcher cannot mutate production state; authority links resolve deterministically; no generated sidecars; exact-HEAD CI green.

### AGENT 3 — GENESIS validator parser correction
**Scope:** `rtynbirf/genesis-v05`, #139.
- Preserve the unique embedded-pipe/parser correction; verify it is absent from current default branch.
- Remove generated `dm/` sidecars and unrelated changes.
- Rebase only after Agent 1 establishes the new production-contract baseline.
- Add regression fixtures for quoted/unquoted embedded pipes, malformed rows, empty fields, and backwards compatibility.
**Acceptance:** focused parser-only PR; deterministic tests; production validator green on exact HEAD.

### AGENT 4 — GENESIS audio provenance / loudness
**Scope:** `rtynbirf/genesis-v05`, #143 and older candidate #64.
- Compare both patches and preserve all unique behavior.
- Port `subprocess.run(..., check=True)` and actual WAV metadata extraction (sample rate, channels, sample width, frame count, duration) into the current-base implementation.
- Compute loudness from the actual final post-limiter WAV; bind report to its SHA-256. Do not substitute predicted normalization values.
- Add tests with a generated fixture WAV and a failing subprocess.
- Remove generated state sidecars.
- Recommend #64 as superseded only after proving #143 contains all required behavior; do not close it.
**Acceptance:** metadata is read from the measured artifact; subprocess failures fail the pipeline; report includes artifact SHA and measured values; exact-HEAD tests pass.

### AGENT 5 — SINGULYAR SUCP stack
**Scope:** `rtynbirf/singulyar`, PR dependency chain #243 → #244 → #246 → #248 → #249 → #250 → #251 (verify actual graph before acting).
- Draw the exact dependency DAG using base refs and merge bases; do not assume numerical order is sufficient.
- Run/inspect Rust SUCP Core, two-client Chromium/Firefox/WebKit, crash-recovery, protocol, and security workflows at each relevant head.
- Fix test races and cleanup failures in the lowest responsible PR, not only in the top PR.
- Keep stable device/account identity, key continuity, durable outbox, replay, and ACK semantics covered by explicit assertions.
- Avoid merging a top-of-stack PR independently of its prerequisites.
**Acceptance:** each stack layer has a single purpose and documented dependency; all required checks pass on the final top SHA; restart/replay assertions pass; no skipped or cancelled mandatory workflow is treated as success.

### AGENT 6 — CI / supply-chain / repository hygiene
**Scope:** all active repositories, in batches of no more than 3 repos per PR.
- Audit workflow permissions, token scopes, action pinning, untrusted PR execution, artifact retention, cache keys, secret exposure, and concurrency.
- Prefer least privilege and pinned immutable action SHAs; document why any exception exists.
- Add or repair CODEOWNERS, contribution guidance, PR templates, issue templates, Dependabot/Renovate configuration where appropriate.
- Never rotate, print, or copy secrets. Report required human secret/config changes separately.
**Acceptance:** security changes are narrowly scoped; workflow lint/security checks pass; no secret values enter logs or commits.

### AGENT 7 — Account presentation and documentation
**Scope:** repository profiles, READMEs, descriptions, topics, contribution docs.
- Identify genuinely maintained flagship projects; do not inflate maturity or claim unsupported production use.
- Standardize README structure: purpose, status, architecture, quickstart, tests, security, roadmap, contribution.
- Add clear project maturity labels (experimental/beta/stable) backed by evidence.
- Check links, badges, command examples, and license metadata.
**Acceptance:** documentation is accurate, build/test commands are reproducible, no empty vanity badges or unsupported claims.

## Parallelization and ownership
- Agents 1, 2, 3, 4, 6, and 7 may work in parallel only when file ownership does not overlap.
- Agent 2 must wait for Agent 1 before rebasing #149.
- Agent 3 must wait for Agent 1 before final rebase/CI.
- Agent 5 is independent of GENESIS.
- Agent 0 continuously audits and updates the dependency graph but does not edit implementation files.
- Each agent claims a package by posting: `CLAIM: AGENT N — branch — files — expected PR`.
- If a package is already claimed, do not start a competing branch.

## Required PR format
Every agent PR must include:
- **Problem:** observable defect or missing capability.
- **Scope:** exact files and behavior changed.
- **Out of scope:** what was intentionally not changed.
- **Dependency:** prerequisite PRs and base SHA.
- **Tests:** commands, results, environment, exact HEAD SHA.
- **CI:** links to required runs; pending/cancelled is not passing.
- **Risk / rollback:** failure modes and revert strategy.
- **Human decisions required:** explicit list, or “none”.

## Coordinator automation (safe first version)
Implement a scheduled GitHub Actions audit bot in a dedicated PR:
- Run daily and on manual dispatch.
- Read-only GitHub token permissions by default: `contents: read`, `pull-requests: read`, `issues: read`, `actions: read`, `metadata: read`.
- Enumerate open PRs, stale branches, required-check states, draft status, base/head SHAs, and duplicate-candidate signals.
- Generate a Markdown report artifact and update a single tracking issue only when content changes.
- Create *suggested* task issues only behind an explicit opt-in input; never assign agents automatically unless configured.
- No automatic merge, close, branch deletion, force-push, code modification, or secrets handling.
- Use concurrency groups to prevent overlapping runs; cap API calls and handle rate limits.
- Pin all third-party actions to immutable commit SHAs.
- Add unit tests using recorded/mock GitHub API fixtures; do not test against live account data in CI.
**Acceptance:** dry-run works with read-only permissions; repeated runs are idempotent; report links every finding; no destructive write permissions.

## Suggested delivery order
1. Agent 0 inventory and dependency DAG.
2. Agent 1 establishes GENESIS production contract baseline (#148).
3. Agent 5 completes SUCP stack from the lowest failing dependency upward.
4. Agents 2 and 3 rebase on the accepted GENESIS baseline and close their CI blockers.
5. Agent 4 consolidates audio provenance; only then recommend #64 disposition.
6. Agent 6 addresses cross-repo CI/security in small batches.
7. Agent 7 polishes project presentation after technical status is evidence-backed.
8. Coordinator runs full-account verification and produces a final scorecard.

## Definition of done
The account is “showcase-ready” only when:
- Every accessible active repository is inventoried and has an accurate description/README/status.
- Every open PR is classified, has a current base, an owner, a reason to remain open, and a next action.
- No PR is merged solely to reduce counts; no duplicate is closed before unique behavior is preserved.
- All required checks pass on exact HEAD for PRs declared ready.
- No generated state, secrets, or unexplained binary artifacts pollute source diffs.
- Critical workflows use least privilege and immutable action references.
- Issues have owners/next actions or are closed with evidence.
- A human maintainer signs off the final scorecard.

## Reporting cadence
Each agent posts a short daily update: **Done / Evidence / Blockers / Next**. The coordinator updates the tracking issue and keeps a table of completed, active, blocked, and awaiting-human-review packages.
