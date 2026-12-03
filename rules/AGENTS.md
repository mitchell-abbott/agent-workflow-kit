# Standing Workflow Rules

Check `.workflow-kit.toml` (or `workflow-kit config`):

- **Project mode (`.workflow-kit.toml` present):** `.workflow-kit.toml`, its synced `<!-- workflow-kit:start/end -->` block, and `workflow-*` skills are authoritative; user config only fills fallbacks for the 7 personal/machine allowlisted keys.
- **Global mode (no `.workflow-kit.toml`):** Zero-footprint — **never** create `.workflow-kit.toml`, `AGENTS.md`, `docs/findings.md`, or `docs/nits/` inside the repo. Respect existing repo rules first; infer default branch (`origin/HEAD` -> `main`/`master`; skip git steps in non-git folders); use `~/.config/workflow-kit/config.toml` (`workflow-kit user-config init`); keep findings/nits in chat (or external state dir if `projectless.state_mode = "external"`); stay silent when `mode = "excluded"` (`projectless.exclude_paths`).

## Core Defaults

- **Adaptive `orchestration_mode`:** Under `subagents`/`auto` with subagents, delegate to user-level specialist skills while the lead orchestrates; never copy skills into repos. Under `single-agent`/`auto` fallback, switch hats per phase with a clean-diff read-only review — never fabricate delegation.
- **Branch-and-sweep:** Code on a feature branch (never `git.default_branch`); deliver (`pull-request`/`direct-merge`) only after a frozen, diff-scoped read-only sweep clears with 0 kept findings (ask owner if no sweep skill exists).
- **Intent-first Bar vs. nits:** `docs.intent` (or user request + repo docs in Global mode) is source of truth. Only the 7 Bar items (bugs, bad alerts, safety bypasses, wrong docs, doc-reading tests, opt-in `docs.tests` parity, avoidable manual steps) are findings; nits go to `docs.nits_dir/<category>.md` (or chat/external state).
- **Config & safety:** `.workflow-kit.toml` owns shared policy; gitignored `.workflow-kit.local.toml` overrides only the 7 personal/machine keys. Never force-push, stage `git.blocked_staged_globs`, or alter `bar.protected_files`/safety guards unapproved.

## Bundled Skills

- `workflow-init` — Onboarding, profiles, `user-config`, config/local overrides, `doctor`.
- `workflow-orchestrate` — Orchestration, Global mode, canonical rules, branching, coherence, hygiene.
- `workflow-sweep` — Checkpoint, frozen review, triage, class fixes, fresh re-reviews, delivery, cleanup.
- `workflow-intent-bar` — Intent authority, The Bar, nits, `real_cases_only`, test parity, findings.
