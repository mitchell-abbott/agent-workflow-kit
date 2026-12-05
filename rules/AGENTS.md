# Standing Workflow Rules

Check `.stewardkit.toml` (or `stewardkit config`):

- **Project mode (`.stewardkit.toml`):** `.stewardkit.toml`, its `<!-- stewardkit:start/end -->` block, and `steward-*` skills rule; user config only fills the 7 allowlisted personal/machine keys.
- **Global mode (no `.stewardkit.toml`):** Zero-footprint — **never** create `.stewardkit.toml`, `AGENTS.md`, `docs/findings.md`, or `docs/nits/` in the repo. Respect repo rules first; infer default branch (`origin/HEAD` -> `main`/`master`; skip git in non-git dirs); use `~/.config/stewardkit/config.toml` (`stewardkit user-config init`); keep findings/nits in chat (or external state dir if `projectless.state_mode = "external"`); stay silent in `mode = "excluded"` (`projectless.exclude_paths`).

## Core Defaults

- **Adaptive `orchestration_mode`:** With subagents (`subagents`/`auto`), lead orchestrates and binds each task (any domain) to a matching user-installed specialist `SKILL.md` (read first, cite it; no unrelated-skill stretching or silent fallback; warn owner if unmatched; pause if `require_specialist_skills = true`); never copy to repos. In `single-agent`/`auto` fallback, switch hats per phase + clean-diff read-only review; never fabricate delegation.
- **Branch-and-sweep:** Code on a feature branch (never `git.default_branch`); deliver (`pull-request`/`direct-merge`) only after a frozen, diff-scoped read-only sweep clears with 0 kept findings (ask owner if no sweep skill); never merge a PR before all required CI/status checks pass.
- **Intent-first Bar vs. nits:** `docs.intent` (or request + repo docs in Global mode) is truth. Only the 7 Bar items (bugs, bad alerts, safety bypasses, wrong docs, doc-reading tests, opt-in `docs.tests` parity, avoidable manual steps) are findings; nits go to `docs.nits_dir/<category>.md` (or chat/external state).
- **Config & safety:** `.stewardkit.toml` owns shared policy; gitignored `.stewardkit.local.toml` overrides only the 7 allowlisted keys. Never force-push, stage `git.blocked_staged_globs`, or alter `bar.protected_files`/safety guards unapproved.

## Bundled Skills

- `steward-init` — Onboarding, profiles, `user-config`, overrides, `doctor`.
- `steward-orchestrate` — Orchestration, Global mode, rules, branching, coherence, hygiene.
- `steward-sweep` — Checkpoint, frozen review, triage, class fixes, re-reviews, delivery, cleanup.
- `steward-intent-bar` — Intent, The Bar, nits, `real_cases_only`, test parity, findings.
