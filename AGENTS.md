# Agent Workflow Kit (`agent-workflow-kit`)

This repository dogfoods `agent-workflow-kit` itself: Python `>=3.11` stdlib-only on macOS/Linux (`tzdata` on Windows) and a dual-native Antigravity (`plugin.json`) + Claude Code (`.claude-plugin/plugin.json`) plugin root.

<!-- workflow-kit:start -->
## Workflow Contract (`agent-workflow-kit`)

Read `.workflow-kit.toml` (`[workflow_kit]` `profile`, `git`, `hygiene`, `bar`, `docs`, `tests`) first; honor gitignored `.workflow-kit.local.toml` overrides (never shared rules). Light profile streamlines review/findings/nits ceremony. Keep unmanaged repo rules in one canonical file (e.g., `AGENTS.md`); point secondary harness files to it.

### Specialists Do the Work
- Per `orchestration_mode`: delegate code, tests, docs, checks, git, research, triage, and cleanup to specialists (lead orchestrates; state rare exceptions), or switch hats per phase with an isolated clean-diff review pass.
- Follow `skills_mode` (global only; never copy into repos). If none exist and `recommended_specialist_catalog` is set, suggest optionally.

### Branches & Clean Sweep Gate
- Put new code on its own branch, never `git.default_branch`; after a clean sweep (if no sweep skill exists, ask owner), deliver per `git.delivery_mode` with `git.merge_strategy`.
- Reviews cover only the branch diff and interaction surface (callers, readers, UI, data, docs), never whole-repo re-reads.

### Intent First, The Bar & Real Cases
- `docs.intent` is source of truth (`workflow-init` onboards repos). Gaps vs it are findings; propagate owner decisions (`docs.intent`, `docs.how_it_works`, README) in the same turn. Format timestamps per `docs.timezone` (`local` = local TZ, fallback UTC) and `docs.clock_format`.
- **Only findings:** bugs; noisy/wrong alerts; bypassed safety rules; wrong docs; doc-reading tests (`tests.check_doc_readers`); `docs.tests` parity gaps (when `bar.require_tests_doc_parity = true`); avoidable manual owner steps.
- Everything else (wording, style, coverage edges, refactors) is **not** a finding: if `docs.nits_dir` is set, log by category in `<nits_dir>/<category>.md` (sweep-exempt; owner's schedule).
- When `bar.real_cases_only = true`, handle domain edge cases only with a verified real instance (entity, dates, primary source) cited beside its test in `docs.tests` (or test docstring/comment when `bar.require_tests_doc_parity = false`); drop hypotheticals, never safety/intent guards.

### Fix by Class, Fresh Re-Reviewers & Coherence
- Reviewers/repeat checkers are read-only; never edit while one runs.
- Enumerate each failure class as failing tests under `tests.roots` (`tests.ignore_globs`); fix the whole class in one round.
- Re-reviews use a fresh same-specialty reviewer with prior report and tests; fix re-review findings in the same round.
- On same-spot conflicts, run a coherence check, pass both test sets, and log under "Same-spot choices" in `docs.how_it_works`.

### Tests, Parity & Findings Hygiene
- When `bar.require_tests_doc_parity = true`, map `docs.tests` 1:1 by category and `### <file>` (`workflow-kit check-tests`).
- When `bar.no_test_figures_in_docs = true`, keep test figures only in unit tests, never `.md`; never hand-validate figures.
- `docs.findings` tracks branch status, findings, and follow-ups; `bar.exempt_review_files` are never flagged; dropped items stay `Dropped` with reason. Zero-code/test-line rounds never re-trigger sweeps.

### Anti-Loop, Owner Lock & Hygiene
- Follow `hygiene.allow_overnight_loops` (`false` = stop at clean checkpoint). Pause on non-convergence or > `hygiene.max_followups_before_checkin` new follow-ups (`> 0`).
- Owner lock: never narrow rules, edit `bar.protected_files` unapproved, or weaken safety guards.
- If `hygiene.min_free_disk_gb > 0`, check free disk at `hygiene.disk_check_path` (default: repo root) before sweeps/fixes; use scratchpad `--basetemp` and clean temps. Never force-push or stage `git.blocked_staged_globs`.
<!-- workflow-kit:end -->
