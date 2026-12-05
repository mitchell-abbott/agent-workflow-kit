---
name: steward-sweep
description: >-
  Executes the pre-delivery review sweep: checkpoint commit, diff-scoped frozen
  read-only review, independent triage, all-inclusive class fixes, fresh
  re-reviews, PR or direct-merge delivery, and cleanup. Use before delivering
  any feature, fix, or refactor branch.
---

# Workflow Review Sweep

## When to use

Run before delivering **any** feature, fix, or refactor branch onto `git.default_branch`. Never open a final ready-to-merge PR or merge until a frozen read-only sweep clears with zero open kept findings and zero pending owner calls. Read `.stewardkit.toml` (and valid user/local overrides) first.
- **Automatic Global Mode (no `.stewardkit.toml`):** Infer the default branch via `origin/HEAD` -> `main`/`master`, skip git branch/merge steps in non-git folders, keep findings/nits in chat (or the external per-repo state dir when `projectless.state_mode = "external"`) without creating repo docs, and run `stewardkit check-tests --doc-readers-only` (works without `docs/tests.md`). Stay silent when `mode = "excluded"`.

Related skills: `steward-orchestrate` (orchestration, coherence, hygiene), `steward-intent-bar` (The Bar, nits, `real_cases_only`, parity), `steward-init` (profiles & config).

## Procedure

### 1. Pre-Sweep Gate, Profile Ceremony, & Checkpoint

Scale ceremony to `[stewardkit].profile`:
- **`light`:** streamlined single-pass diff review — skip `docs/findings.md` and `docs/nits/` ceremony, fix Bar issues, verify tests, deliver per `git.delivery_mode` (default `direct-merge`).
- **`standard`** (default): frozen diff review, triage, class fixes, fresh re-review, `docs.findings` + categorized nits, `pull-request`, opt-in parity.
- **`strict`:** full subagent review, independent triage, fresh re-reviewers, `stewardkit check-tests` required, `pull-request` (unless overridden).

Pre-flight:
1. Check free disk at `hygiene.disk_check_path` against `hygiene.min_free_disk_gb` (`> 0`).
2. Run tests under `tests.roots` (honoring `tests.ignore_globs`), plus `stewardkit check-tests` when `bar.require_tests_doc_parity = true`.
3. **Checkpoint commit & push** (via git specialist when delegating): commit branch changes with zero files blocked by `git.blocked_staged_globs` staged (gitignore-style `!` negations evaluated in order, last match wins; `"!.env.example"` allowed by default); check `git remote` and push to `origin` only if configured (never force-push; skip pushes cleanly in local-only repos).

### 2. Frozen Diff-Scoped Read-Only Review

1. **Freeze the working tree:** zero edits (including `docs.findings`/`docs.nits_dir`) and zero commits until the review pass finishes.
2. **Scope to `<default_branch>..HEAD` + interaction surface:** inspect `git diff <default_branch>..HEAD` plus directly affected callers, key/schema readers, UI, stored data, config/deploy files, and user-facing docs (`README.md`, `docs.how_it_works`, `docs.tests`). Never do whole-repo re-reads; never inspect `bar.exempt_review_files`.
3. **Read-only reviewers:** forbid edits in reviewer subagent briefs (cite exact files/lines in reply/scratchpad), or run an explicit read-only **Reviewer** pass over the committed diff in single-agent mode (prefer a fresh session for high-stakes reviews; never fabricate delegation).
4. **Apply The Bar:** report only findings clearing the 7 Bar items (plus real-instance proof when `bar.real_cases_only = true`). Optional out-of-bar notes go under **`Nits (non-blocking)`**.

### 3. Independent Triage

After all reviewers finish:
1. Assign a domain specialist **distinct from the reviewer** (or run an explicit **Triage** pass in single-agent mode re-verifying every claim against code, tests, and `docs.intent`).
2. Classify: **Keep** (valid in-scope); **Open Follow-Up** (valid out-of-scope — log in `docs.findings` unless `light`; check in above `hygiene.max_followups_before_checkin > 0`); **Drop** (fails The Bar/false positive — keep marked **`Dropped`** with reason in `docs.findings`, never delete).
3. Update `docs.findings` (Technical Writer; skipped under `light`) once the tree unfreezes.

### 4. All-Inclusive Fix-by-Class Round

If kept findings exist:
1. **Fix all kept findings together in one round** — never one-by-one. Check repeats first in `docs.findings` and fix the underlying class across the diff.
2. **Run coherence check** (`steward-orchestrate`); settle same-spot conflicts upfront and log under **"Same-spot choices"** in `docs.how_it_works`.
3. **Write failing unit tests first** for the full failure class under `tests.roots`, fix the class, update `docs.tests` + run `stewardkit check-tests` when parity is enabled.
4. **Never punt re-review findings** — fix them in the same round. Commit (push if `git remote` lists `origin`) before re-review.

### 5. Fresh Re-Review & Zero-Change Exit

- **Zero-change exit:** 0 code/test lines changed (`bar.exempt_review_files` only) never triggers another sweep.
- **Fresh re-reviewers:** launch a **fresh** same-specialty reviewer (or fresh session/diff pass in single-agent mode) with the written prior report, triage notes, added tests, and new diff — never rely on prior memory.
- **Stop condition:** repeat until a frozen review reports **0 new kept findings** (pause on repeats, non-convergence, or overnight limit when `hygiene.allow_overnight_loops = false`).

### 6. Delivery (`git.delivery_mode`) & Final Cleanup

Once clean with zero open owner calls:
1. **Findings & nits** *(skipped under `light`)*: update `docs.findings` (`docs.timezone`/`docs.clock_format`), log `Nits (non-blocking)` into `<nits_dir>/<category>.md` (when enabled), and commit (push if `origin` exists).
2. **Deliver** (via git specialist when delegating):
   - **`pull-request`** (`standard`/`strict` default): check `git remote` — if none, stop and ask whether to add a remote or switch to `direct-merge`. Push `<branch>`, open/update a PR targeting `<default_branch>` noting `git.merge_strategy`, and delete any `wip/<branch>` backup.
   - **`direct-merge`** (`light` default, or configured):
     - `git switch <default_branch>` (and `git pull --ff-only origin <default_branch>` **only if `git remote` lists `origin`**).
     - **`no-ff`:** `git merge --no-ff <branch>` && `git branch -d <branch>`
     - **`ff-only`:** `git merge --ff-only <branch>` && `git branch -d <branch>`
     - **`squash`:** `git merge --squash <branch>` && `git commit -m "<msg>"` && `git branch -D <branch>` (`-d` fails after squash)
     - **Only when `git remote` lists `origin`:** `git push origin <default_branch>` and `git push origin --delete <branch>`.
3. **Final cleanup (mandatory):** delete leftover scratchpad copies, temp DBs, `--basetemp`, and `pytest-of-*` dirs (keep shared caches); confirm free disk meets `hygiene.min_free_disk_gb` (`> 0`).

## Pitfalls

- **Breaking the freeze or whole-repo re-reads:** never edit during review; scope to `<default_branch>..HEAD` + affected surfaces.
- **Self-triage, one-by-one fixes, or punting re-review findings:** separate reviewer/triager, fix by class in one round, fix re-review findings immediately.
- **Re-reviewing exempt-only rounds or reusing stale memory:** 0-code/test-line rounds exit; re-reviews use fresh reviewers with written context.
- **Broken `squash` merge or unguarded `origin` commands:** `squash` requires explicit `git commit` + `git branch -D`; check `git remote` before pull/push.
- **Wrong delivery mode or skipped cleanup:** never direct-push under `pull-request`, never force-push/stage blocked files, always clean temps.

## Verification

1. Final frozen review reports **0 new kept findings** and zero open owner calls.
2. Tests pass under `tests.roots` (and `stewardkit check-tests` passes when parity is enabled).
3. `docs.findings` is updated and committed (unless `light`), with nits only under `<nits_dir>/<category>.md`.
4. Delivery matches `git.delivery_mode` and `git.merge_strategy` with `git remote` guards honored and zero force-pushes.
5. Scratchpad copies, `--basetemp`, and `pytest-of-*` dirs are deleted and free disk meets `hygiene.min_free_disk_gb` (`> 0`).
