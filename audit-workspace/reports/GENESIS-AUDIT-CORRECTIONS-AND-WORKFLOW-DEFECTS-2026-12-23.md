# GENESIS audit addendum — corrected test inventory and confirmed workflow defects
Date: 2026-12-23
Repository: genesis-engine-project/genesis
Branch reviewed: main
Tree SHA: 6357fead7f43e62bc147872d26b5ae53d7e534846198eebb845e0153dbcac74b

## Correction to earlier audit numbers
The earlier report stated 48 Python test files overall. That number is incorrect: it counted only root-level test files. The recursive Git tree shows:
- 283 Python files total.
- 141 files named `test_*.py` across the full repository.
- 48 of those test files are directly in the repository root.
- 89 Python files total are directly in the root (48 tests plus 41 non-test Python files).
- 129 direct root entries total.
This correction supersedes the earlier “48 test files overall” statement. Counts are based on tracked paths, not tests executed or tests passed.

## Confirmed workflow defect: pentad push loop can report success after all pushes fail
File: `.github/workflows/pentad.yml`
Observed logic:
- `git pull --rebase origin "$GITHUB_REF_NAME" || true` suppresses rebase failures.
- A push loop attempts up to three pushes, but after the third failure the script does not exit non-zero.
- Therefore the job can finish with exit status 0 even though the journal update was not pushed.
- The observation command also uses `|| echo ...`, making observation failure non-fatal. That may be an intentional degraded mode, but the workflow must report it as a distinct degraded outcome rather than silently treating it as a normal successful tick.
Recommended fix:
1. Use `set -euo pipefail` for the write step.
2. Do not suppress rebase errors. Handle only known non-conflict conditions explicitly.
3. Track successful push with a flag; after all retries, `exit 1` if no push succeeded.
4. Add concurrency at workflow/job level to serialize journal writers.
5. Emit explicit outputs/status: OBSERVED_AND_PERSISTED, OBSERVATION_DEGRADED, PERSISTENCE_FAILED.
6. Prefer a dedicated short-lived GitHub App token for the write step. Set checkout `persist-credentials: false`; provide the token only to the step that pushes.
7. Test simulated push rejection, rebase conflict, unchanged journal, and concurrent runs.

## Confirmed least-privilege issue: source audit grants write permission to the entire job
File: `.github/workflows/source-account-audit.yml`
Observed:
- Workflow name says “read-only source-account audit”.
- Workflow-level permissions include `contents: write`.
- The same job performs read-only source collection and then commits/pushes a snapshot.
- Snapshot step has `continue-on-error: true`, so snapshot persistence may fail while workflow remains successful.
- Checkout defaults to persisting the workflow token in Git configuration; the job-wide write token is therefore available beyond the narrow snapshot step.
Recommended fix:
1. Split into an audit job with read-only permissions and a separate snapshot-publish job with `contents: write`.
2. Make publish depend on successful audit and restrict it to a trusted branch/manual approval.
3. Set checkout `persist-credentials: false` in the audit job.
4. Supply a short-lived write token only to the publishing step.
5. Remove `continue-on-error` if persisted snapshot is part of the promised result; otherwise report separate audit and publication statuses.
6. Restrict publish paths and validate destination branch before committing.
7. Add a concurrency group to avoid concurrent snapshot races.

## Additional observed repository hygiene details
- Root `.gitignore` contains only `__pycache__/` and `*_run.txt`.
- Root and `.github/CODEOWNERS` both exist and contain overlapping catch-all ownership. Keep one canonical CODEOWNERS file and add subsystem-specific ownership only where accountable teams/maintainers exist.
- Root has 89 Python files, including 48 tests. Production modules, test modules, validators and executable scripts are mixed together.
- README still brands the project as “GENESIS v0.5” and shows a manually maintained passport of 343 files / 29 folders / 188 commits / 2026-12-16. These figures do not match the current tracked tree and should be generated or removed.
- README documents several important limits honestly (e.g. structural QA is not aesthetic review; distributed storage is not yet a networked object store). Preserve these boundaries when rewriting the landing page.
- The workflows inspected use pinned full commit SHAs for the referenced Actions in the two reviewed examples. This does not certify every security property of every workflow.

## Next engineering tasks
1. Inspect all 15 workflow files step-by-step, not only permissions and triggers.
2. Build import/reference graph for all 283 Python files, including dynamic imports, subprocess calls, CLI entrypoints, workflow references and docs references.
3. Execute tests in a reproducible environment after establishing dependency/runtime requirements; record actual passed/failed/skipped counts and command.
4. Inspect the 141 test modules for coverage gaps, brittle assumptions, test-only fake signatures/credentials, network dependence, and missing negative tests.
5. Add CI path-coverage tests so every source/test/config change triggers the correct gate.
6. Verify live GitHub branch rulesets, Actions policy, secret scanning, Dependabot alerts, CodeQL and private vulnerability reporting. Their current enabled state is UNKNOWN until read successfully.
7. Do not move files until the reference graph and CI path matrix are captured.

## Percentages — corrected scope
- Recursive tracked Python path inventory: 283/283 = 100%.
- Recursive test-file path inventory: 141/141 = 100%.
- Root path inventory: 129/129 = 100%.
- Workflow high-level inventory: 15/15 = 100% (from prior pass).
- Full source behavior review: not complete.
- Test execution: not performed in this addendum.
- Fixes applied to target Genesis repository: 0%.
- Product completion: not scorable without an approved acceptance-requirements denominator.

No files or settings in genesis-engine-project/genesis were modified by this addendum.
