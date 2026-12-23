# GENESIS — complete workflow inventory addendum
Date: 2026-12-23
Repository: genesis-engine-project/genesis
Branch: main
Tree SHA: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b

## Scope
All 15 files under `.github/workflows/` were retrieved from the raw main branch and inspected for top-level permissions, timeout-minutes, concurrency, path filters, checkout credential persistence, and known write-back patterns. This is a configuration-level pass, not a complete semantic audit of every shell command, action input, artifact, expression, and event trust boundary.

## Inventory summary
- Workflows inspected: 15/15.
- Explicit top-level permission blocks: 15/15.
- Read-only `contents: read`: 13/15.
- Workflows granting `contents: write`: 2/15 (`pentad.yml`, `source-account-audit.yml`).
- Explicit job timeout: 3/15; missing timeout: 12/15.
- Explicit concurrency: 5/15; missing concurrency: 10/15.
- Path filters: 13/15; no path filters: 2/15.
- Explicit `persist-credentials: false`: 1/15 (`production-cycle-212.yml`); missing explicit setting: 14/15.
- All action uses references previously observed are pinned to full commit SHAs in the inspected set.

## Full workflow checklist
| Workflow | contents permission | timeout | concurrency | path filter | persist-credentials:false |
|---|---|---:|---:|---:|---:|
| aaps-commons-integration.yml | read | no | no | yes | no |
| aaps-cycle-registry.yml | read | no | no | yes | no |
| aaps-genesis-integration.yml | read | no | no | yes | no |
| aaps-singulyar-integration.yml | read | no | no | yes | no |
| aaps-source-drift.yml | read | no | no | yes | no |
| apo-chemu-agent-pr-gate.yml | read | no | no | no | no |
| apo-chemu-production-validation.yml | read | no | no | yes | no |
| full-cycle-1585-validation.yml | read | yes | yes | yes | no |
| genesis-v05-watch.yml | read | yes | yes | yes | no |
| integrity-contracts.yml | read | no | no | yes | no |
| invariant-witness.yml | read | no | no | no | no |
| pentad.yml | write | no | no | yes | no |
| production-cycle-212.yml | read | no | yes | yes | yes |
| source-account-audit.yml | write | yes | yes | yes | no |
| stream0-closeout.yml | read | no | yes | yes | no |

## Confirmed findings

### WF-01 — HIGH: pentad can silently report persistence success after all pushes fail
In `.github/workflows/pentad.yml`, the write loop tries up to three pushes, but does not exit non-zero if all attempts fail. The preceding `git pull --rebase ... || true` suppresses rebase failure. The observation command also degrades to a successful shell status after a failed observation via `|| echo`.
Impact: workflow green status does not reliably mean the append-only journal was updated.
Fix:
- Use explicit outcome states (observed+pushed, unchanged, observation degraded, persistence failed).
- Fail the job on exhausted push retries.
- Handle rebase conflicts explicitly; do not blanket-ignore them.
- Serialize the journal writer with concurrency.
- Restrict write token exposure to the publication step; use `persist-credentials: false` on checkout and a narrowly scoped short-lived token for push.
- Add tests for conflict, rejection, no-op and concurrent runs.

### WF-02 — HIGH: source audit grants write permission to the same job that performs collection
In `.github/workflows/source-account-audit.yml`, workflow-level permissions include `contents: write` while the source collection, capability discovery and overlap analysis run in the same job. The snapshot publication step is marked `continue-on-error: true`, so snapshot persistence can fail while the workflow remains green. Checkout does not disable persisted credentials.
Impact: least-privilege separation is not enforced; the audit's name overstates its read-only execution boundary; evidence persistence can silently fail.
Fix:
- Split collection/analysis into a read-only job and snapshot publication into a dependent write job.
- Set checkout `persist-credentials: false` in the read-only job.
- Pass only required outputs to publisher; issue short-lived write token only to publishing step.
- Restrict publisher to trusted branch and protected environment/approval if necessary.
- Remove `continue-on-error` when persistence is part of the promised outcome, or expose distinct audit/persistence conclusions.
- Limit write paths to the snapshot destination.

### WF-03 — MEDIUM: timeout policy is missing from 12 workflows
Most workflows have no `timeout-minutes`. A hung runner can consume runner minutes indefinitely up to platform defaults and delay feedback.
Fix: set a justified per-job timeout based on observed runtime, with a modest buffer; do not use one arbitrary global value for every workload.

### WF-04 — MEDIUM: concurrency policy is missing from 10 workflows
Workflows without concurrency may duplicate expensive runs or race over shared outputs when triggered repeatedly.
Fix: define concurrency by workload and ref. Use `cancel-in-progress: true` for superseded PR validation where safe; use `false` and serialization for append-only or stateful jobs.

### WF-05 — MEDIUM: checkout credential persistence is implicit in 14 workflows
Only production-cycle-212 explicitly sets `persist-credentials: false`. Read-only workflows should opt out explicitly so the checkout token is not left in local Git configuration.
Fix: add `persist-credentials: false` to read-only checkout steps. For workflows that push, isolate a dedicated write step and explicitly provide its token only there.

### WF-06 — MEDIUM: path-filter completeness must be proven, not assumed
13 workflows use path filters. Narrow filters can skip validation when shared modules, fixtures, configuration, helper scripts, or workflow files change outside the listed paths.
Fix:
- Add a stable aggregate PR gate that always runs.
- Create tests that map changed paths to expected workflow jobs.
- Include shared dependencies and configuration paths in filters.
- Consider a workflow_call reusable test suite with a central always-on orchestrator.

### WF-07 — LOW/MEDIUM: two workflows have no path filter
`apo-chemu-agent-pr-gate.yml` and `invariant-witness.yml` have no path filters. This may be intentional if they are global gates; document that intent and measure unnecessary runs before adding filters.

## Positive findings
- All 15 workflows declare explicit top-level permissions.
- 13 workflows request read-only contents access.
- Action references are pinned to full commit SHAs in the inspected set.
- Some workflows already implement concurrency and timeout controls.
- `production-cycle-212.yml` explicitly disables checkout credential persistence and uses read-only contents permission.

## GitHub best-practice alignment
GitHub recommends minimum necessary GITHUB_TOKEN permissions and recommends defaulting token access to read-only. Workflows that need writes should scope those permissions to the job/step that needs them, isolate trusted publishing from untrusted execution, and avoid exposing secrets unnecessarily.
Official guidance:
- https://docs.github.com/en/actions/reference/security/secure-use
- https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication

## Prioritized remediation
P0:
1. Fix pentad false-green push loop and rebase handling.
2. Split source-account audit into read-only and publishing jobs; remove silent persistence failure.
3. Confirm repository default GITHUB_TOKEN permissions and organization Actions policy.

P1:
4. Add explicit checkout credential policy to all workflows.
5. Add timeout-minutes to each job.
6. Add concurrency where duplicate runs or shared writes are possible.
7. Add always-on aggregate PR gate and test path-filter coverage.

P2:
8. Review each shell script for injection through event-controlled values, unquoted variables, unsafe checkout refs, and external API trust.
9. Add actionlint and workflow schema validation.
10. Add runtime duration telemetry to tune timeout/concurrency.

## Completion and confidence
- Workflow file inventory: 15/15 = 100%.
- Static metadata inventory: 15/15 = 100%.
- Full workflow semantic/security review: not complete.
- Runtime tests/simulated failure tests: not executed.
- Fixes in target Genesis repository: 0%.
- No claim is made that branch rulesets, Actions organization policy, secret scanning, CodeQL or vulnerability reporting are enabled; live settings require admin-level verification.
