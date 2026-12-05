# StewardKit (`stewardkit`)

This repository dogfoods `stewardkit` itself: Python `>=3.11` stdlib-only on macOS/Linux (`tzdata` on Windows) and a dual-native Antigravity (`plugin.json`) + Claude Code (`.claude-plugin/plugin.json`) plugin root.

<!-- stewardkit:start -->
## Workflow Contract (`stewardkit`)

Read `.stewardkit.toml` (`[stewardkit]` `profile`, `git`, `hygiene`, `bar`, `docs`, `tests`) first; honor gitignored `.stewardkit.local.toml` overrides (never shared rules). Light profile streamlines review/findings/nits ceremony. Keep unmanaged repo rules in one canonical file (e.g., `AGENTS.md`); point secondary harness files to it.

### Specialists Do the Work
- Per `orchestration_mode`: bind every delegated task/subagent (any domain) to a matching user-installed specialist `SKILL.md`; subagents must read that `SKILL.md` first and cite the loaded skill; never invent generic skill-less subagents when a match exists (lead orchestrates; state rare exceptions), or switch hats per phase with an isolated clean-diff review pass.
- `skills_mode`: global only (never copy into repos). If no installed specialist matches a task's domain, warn the owner (pause for approval when `require_specialist_skills = true`; suggest `recommended_specialist_catalog` if set).

### Branches & Clean Sweep Gate
- Put new code on its own branch, never `git.default_branch`; after a clean sweep (if no sweep skill exists, ask owner), deliver per `git.delivery_mode` with `git.merge_strategy`. Never merge a PR before all required CI/status checks pass.
- Reviews cover only the branch diff and interaction surface (callers, readers, UI, data, docs), never whole-repo re-reads.

### Intent First, The Bar & Real Cases
- `docs.intent` is source of truth (`steward-init` onboards repos). Gaps vs it are findings; propagate owner decisions (`docs.intent`, `docs.how_it_works`, README) in the same turn. Format timestamps per `docs.timezone` (`local` = local TZ, fallback UTC) and `docs.clock_format`.
- **Only findings:** bugs; noisy/wrong alerts; bypassed safety rules; wrong docs; doc-reading tests (`tests.check_doc_readers`); `docs.tests` parity gaps (when `bar.require_tests_doc_parity = true`); avoidable manual owner steps.
- Everything else (wording, style, coverage edges, refactors) is **not** a finding: if `docs.nits_dir` is set, log by category in `<nits_dir>/<category>.md` (sweep-exempt; owner's schedule).
- When `bar.real_cases_only = true`, handle domain edge cases only with a verified real instance (entity, dates, primary source) cited beside its test in `docs.tests` (or test docstring/comment when `bar.require_tests_doc_parity = false`); drop hypotheticals, never safety/intent guards.

### Fix by Class, Fresh Re-Reviewers & Coherence
- Reviewers/repeat checkers are read-only; never edit while one runs.
- Enumerate each failure class as failing tests under `tests.roots` (`tests.ignore_globs`); fix the whole class in one round.
- Re-reviews use a fresh same-specialty reviewer with prior report and tests; fix re-review findings in the same round.
- On same-spot conflicts, run a coherence check, pass both test sets, and log under "Same-spot choices" in `docs.how_it_works`.

### Tests, Parity & Findings Hygiene
- When `bar.require_tests_doc_parity = true`, map `docs.tests` 1:1 by category and `### <file>` (`stewardkit check-tests`).
- When `bar.no_test_figures_in_docs = true`, keep test figures only in unit tests, never `.md`; never hand-validate figures.
- `docs.findings` tracks branch status, findings, and follow-ups; `bar.exempt_review_files` are never flagged; dropped items stay `Dropped` with reason. Zero-code/test-line rounds never re-trigger sweeps.

### Anti-Loop, Owner Lock & Hygiene
- Follow `hygiene.allow_overnight_loops` (`false` = stop at clean checkpoint). Pause on non-convergence or > `hygiene.max_followups_before_checkin` new follow-ups (`> 0`).
- Owner lock: never narrow rules, edit `bar.protected_files` unapproved, or weaken safety guards.
- If `hygiene.min_free_disk_gb > 0`, check free disk at `hygiene.disk_check_path` (default: repo root) before sweeps/fixes; use scratchpad `--basetemp` and clean temps. Never force-push or stage `git.blocked_staged_globs`.
<!-- stewardkit:end -->
