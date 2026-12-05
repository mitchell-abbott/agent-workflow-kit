---
name: steward-sweep
description: >-
  Executes the pre-delivery review sweep: checkpoint, frozen read-only review,
  independent triage, class fixes, fresh re-reviews, guarded PR/direct-merge
  delivery, and cleanup. Use before delivering any branch.
---

# Workflow Review Sweep

## When to use

Run before delivering **any** branch onto `git.default_branch`. Never open a final ready-to-merge PR or merge until a frozen read-only sweep clears with 0 open kept findings and 0 pending owner calls. Read `.stewardkit.toml` (and valid user/local overrides) first.
- **Automatic Global Mode (no `.stewardkit.toml`):** Infer default branch via `origin/HEAD` -> `main`/`master`, skip git branch/merge steps in non-git folders, keep findings/nits in chat (or external state dir if `projectless.state_mode = "external"`) without creating repo docs, run `stewardkit check-tests --doc-readers-only`, and stay silent when `mode = "excluded"`.

Related: `steward-orchestrate`, `steward-intent-bar`, `steward-init`.

## Procedure

### 1. Pre-Sweep Gate & Checkpoint

Scale ceremony to `[stewardkit].profile`:
- **`light`:** streamlined single-pass diff review — skip `docs/findings.md`/`docs/nits/` ceremony, fix Bar issues, verify tests, deliver per `git.delivery_mode`.
- **`standard`** (default): frozen diff review, triage, class fixes, fresh re-review, `docs.findings` + nits, `pull-request`, opt-in parity.
- **`strict`:** full subagent review, independent triage, fresh re-reviewers, `stewardkit check-tests` required, `pull-request`.

Pre-flight:
1. Check free disk at `hygiene.disk_check_path` vs. `hygiene.min_free_disk_gb` (`> 0`).
2. Run `stewardkit sync --check` (Project Mode), tests under `tests.roots` (`tests.ignore_globs`), and `stewardkit check-tests` when `bar.require_tests_doc_parity = true`.
3. **Checkpoint commit & push** (git specialist when delegating): commit with zero `git.blocked_staged_globs` files staged (ordered `!` negations, last match wins; `"!.env.example"` default); push to `origin` only if `git remote` lists it (never force-push).

### 2. Frozen Diff-Scoped Read-Only Review

1. **Freeze working tree:** zero edits (including `docs.findings`/`docs.nits_dir`) and zero commits until review finishes.
2. **Scope & inline diff handoff:** scope to `<default_branch>..HEAD` plus affected callers, schema/key readers, UI, stored data, config/deploy files, and user-facing docs (`README.md`, `docs.how_it_works`, `docs.tests`) — never whole-repo re-reads or `bar.exempt_review_files`. **Pass `git diff <default_branch>..HEAD` directly in the reviewer brief or a scratchpad file** so read-only reviewers without shell tools never read `.git/` metadata.
3. **Read-only specialist reviewers:** bind each reviewer to a matching user-installed review `SKILL.md` loaded on entry and cited (`steward-orchestrate`; mandatory when `require_specialist_skills = true`); forbid edits in briefs (cite files/lines in reply/scratchpad). In single-agent mode, run an explicit read-only **Reviewer** pass over the committed diff (prefer a fresh session for high-stakes reviews; never fabricate delegation).
4. **Apply The Bar:** report only findings clearing the 7 Bar items (plus real-instance proof when `bar.real_cases_only = true`); optional out-of-bar notes go under **`Nits (non-blocking)`**.

### 3. Independent Triage

After reviewers finish:
1. Bind a domain specialist **distinct from the reviewer** to a matching user-installed specialist `SKILL.md` loaded on entry and cited (mandatory when `require_specialist_skills = true`), or run a separate **Triage** pass in single-agent mode re-verifying every claim against code, tests, and `docs.intent`.
2. Classify: **Keep** (valid in-scope); **Open Follow-Up** (valid out-of-scope — log in `docs.findings` unless `light`; check in above `hygiene.max_followups_before_checkin > 0`); **Drop** (fails The Bar/false positive — keep marked **`Dropped`** with reason in `docs.findings`, never delete).
3. Update `docs.findings` (Technical Writer; skipped under `light`) once unfrozen.

### 4. Fix-by-Class Round

If kept findings exist:
1. **Fix all kept findings in one round** — never one-by-one. Check repeats in `docs.findings` and fix the underlying class across the diff.
2. **Run coherence check** (`steward-orchestrate`); settle same-spot conflicts upfront and log under **"Same-spot choices"** in `docs.how_it_works`.
3. **Write failing unit tests first** for the failure class under `tests.roots`, fix the class, update `docs.tests` + run `stewardkit check-tests` when parity is enabled.
4. **Never punt re-review findings** — fix in the same round. Commit (push if `origin` exists) before re-review.

### 5. Fresh Re-Review & Exit

- **Zero-change exit:** 0 code/test lines changed (`bar.exempt_review_files` only) never triggers another sweep.
- **Fresh re-reviewers:** launch a **fresh** same-specialty reviewer (or fresh single-agent pass) with written prior report, triage notes, added tests, and new diff — never rely on prior memory.
- **Stop condition:** repeat until frozen review reports **0 new kept findings** (pause on repeats, non-convergence, or `hygiene.allow_overnight_loops = false`).

### 6. Delivery & Final Cleanup

Once clean with 0 open owner calls:
1. **Findings & nits** *(skipped under `light`)*: update `docs.findings` (`docs.timezone`/`docs.clock_format`), log `Nits (non-blocking)` in `<nits_dir>/<category>.md`, commit (push if `origin` exists).
2. **Deliver** (`git.delivery_mode`; git specialist when delegating):
   - **`pull-request`** (`standard`/`strict` default): check `git remote` — if none, ask whether to add a remote or switch to `direct-merge`. Push `<branch>`, open/update a PR targeting `<default_branch>` noting `git.merge_strategy`, delete any `wip/<branch>` backup. **Never merge a PR (or bypass checks) before all required CI/status checks pass.**
   - **`direct-merge`** (`light` default, or configured):
     - `git switch <default_branch>` (if `git remote` lists `origin`: `git pull --ff-only origin <default_branch>`).
     - **`no-ff` / `ff-only`:** `git merge --<strategy> <branch> && git branch -d <branch>`
     - **`squash`:** `git merge --squash <branch> && git commit -m "<msg>" && git branch -D <branch>` (`-d` fails after squash)
     - **If `origin` exists:** `git push origin <default_branch> && git push origin --delete <branch>`.
3. **Final cleanup (mandatory):** delete scratchpad copies, temp DBs, `--basetemp`, and `pytest-of-*` dirs (keep shared caches); confirm free disk meets `hygiene.min_free_disk_gb` (`> 0`).

## Pitfalls

- **Breaking freeze, missing inline diff handoff, or whole-repo re-reads:** never edit during review; pass `git diff <default_branch>..HEAD` in brief/scratchpad so read-only reviewers never read `.git/` metadata; scope to diff + affected surfaces.
- **Skill-less reviewers/triagers, self-triage, one-by-one fixes, or punted re-review findings:** bind reviewers/triagers to matched installed `SKILL.md` files loaded on entry, separate reviewer/triager, fix by class in one round, fix re-review findings immediately.
- **Re-reviewing exempt-only rounds or stale memory:** 0-code/test-line rounds exit; re-reviews use fresh reviewers with written context.
- **Premature PR merge, broken `squash`, or unguarded `origin`:** never merge a PR before all required CI/status checks pass; `squash` needs `git commit` + `git branch -D`; check `git remote` before pull/push.
- **Wrong delivery mode or skipped cleanup:** never direct-push under `pull-request`, force-push, or stage blocked files; always clean temps.

## Verification

1. Final frozen review (matched installed `SKILL.md` loaded on entry + inline/scratchpad diff handoff) reports **0 new kept findings** and 0 open owner calls.
2. `stewardkit sync --check` (Project Mode), tests under `tests.roots`, and `stewardkit check-tests` (if parity enabled) pass.
3. `docs.findings` is updated/committed (unless `light`), with nits only in `<nits_dir>/<category>.md`.
4. Delivery matches `git.delivery_mode`/`git.merge_strategy` with `git remote` guards, zero force-pushes, and all required CI/status checks passing before any PR merge.
5. Temps (`--basetemp`, `pytest-of-*`, scratchpad copies) are deleted and free disk meets `hygiene.min_free_disk_gb` (`> 0`).
