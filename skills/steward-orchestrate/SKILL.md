---
name: steward-orchestrate
description: >-
  Guides adaptive orchestration (installed-skill subagents or single-agent
  fallback), profile pacing, canonical repo rules, branching, coherence checks,
  monitoring, anti-loop guardrails, and hygiene. Use for multi-step repo work.
---

# Workflow Orchestration

## When to use

Use whenever planning, delegating, or coordinating repo work. Read `.stewardkit.toml` (plus valid user/local overrides; see `steward-init` for 4-layer precedence, profile table, and 7-key allowlist).
- **Automatic Global Mode (no `.stewardkit.toml`):** Run zero-footprint (never create kit files in the repo), respect existing repo rules first, skip git in non-git folders, and stay silent when `stewardkit config` reports `mode = "excluded"`.

Related: `steward-init`, `steward-intent-bar`, `steward-sweep`.

## Procedure

### 1. Adaptive Orchestration & Profile Pacing

Check effective `profile` and `orchestration_mode` (`auto` | `subagents` | `single-agent`):

- **Profile pacing:** `light` (fast solo, minimal docs, streamlined review); `standard` (balanced team); `strict` (subagents, parity required) — see `steward-init`.
- **`auto` (default):** use **Subagent Delegation** if subagent tools exist, else **Phased Single-Agent Fallback** — never fabricate delegation.
- **`subagents`:** require delegation; if the harness lacks subagents, ask the owner to switch harnesses or set `orchestration_mode` in `.stewardkit.local.toml`.
- **`single-agent`:** execute phases sequentially in one session.

#### Subagent Delegation (when active)

- **Installed-skill binding (`require_specialist_skills`):** Bind every delegated task/subagent (any domain) to a matching user-installed specialist `SKILL.md` for that domain (independent triage uses a specialist distinct from the reviewer; never copy skills to repos); never stretch an unrelated skill or silently fall back to a generic skill-less subagent.
- **Missing domain specialist:** Always warn the owner (name the unmatched domain; suggest `recommended_specialist_catalog` if non-empty): if `require_specialist_skills = true` (`strict` default), warn and pause for owner approval before proceeding; if `false` (`light`/`standard`), warn explicitly before any fallback/generic subagent (never silent).
- **Load-on-entry & citation:** Pass the exact `SKILL.md` path in the brief/system prompt; require reading it first (passive mentions don't auto-load) and citing `Loaded skill: <name> (<path>)`. Lead verifies every reply; uncited replies are incomplete.
- **Lead only orchestrates:** pick specialists, enforce order/freezes/hygiene, talk to owner, run quick read-only checks (`git status`, free disk), and update canonical rules. Fold small edits into the next specialist's brief; state why on rare exceptions.

#### Phased Single-Agent Fallback

- **Never fabricate delegation.** Switch hats explicitly: (1) Architect coherence check → (2) Implementer/Test edits → (3) Technical Writer docs → (4) Checkpoint + isolated read-only Reviewer (`steward-sweep`) + separate Triage → (5) Git delivery & cleanup.

### 2. Canonical Unmanaged Repo Rules

Prevent drift by keeping project-specific rules (outside `<!-- stewardkit:start/end -->`) in **one canonical file** — `AGENTS.md` (or `GEMINI.md` if Antigravity-only) — and pointing secondary harness files (`CLAUDE.md`, Copilot instructions, `.junie/guidelines.md`) to it.

### 3. Branch-First & Coherence

1. **Drift check (Project Mode):** check `stewardkit config` (`warnings` / `--json` `sync_drift`) or `stewardkit sync --check` at start; warn owner to run `stewardkit sync` if shims drifted.
2. **Branch first:** verify `git.default_branch` is clean, then branch via git specialist: `git switch --no-track -c <branch-name> <default_branch>`. Never commit new work on `git.default_branch`.
3. **Disjoint parallel ownership:** assign non-overlapping files to concurrent writers so writers never edit the same file.
4. **Whole-round coherence check (before editing):** map planned changes across files/interfaces so fixes cannot undo each other. Settle same-spot conflicts via an architecture specialist (or Architect phase) so the result satisfies every finding, passes both test sets, and is logged under **"Same-spot choices"** in `docs.how_it_works`.

### 4. Monitoring, Guardrails, & Hygiene

- **Active monitoring:** stop scope creep, freeze edits, forbidden actions (deploy, force-push, staging `git.blocked_staged_globs`, runaway tests), and low disk immediately; escalate stalls.
- **Anti-loop guardrails:** honor `hygiene.allow_overnight_loops` (`false` = stop at clean checkpoint); pause if findings repeat, fail to converge, or exceed `hygiene.max_followups_before_checkin` (`> 0`) new follow-ups; respect `bar.protected_files` and safety guards.
- **Disk, secret, & scratchpad hygiene:** check free disk at `hygiene.disk_check_path` vs. `hygiene.min_free_disk_gb` (`> 0`) before every review/fix round; pass `--basetemp <session-scratchpad>/<subagent-temp>` and delete temp copies/`--basetemp` dirs before reporting; never force-push; verify `git diff --cached --name-only` blocks `git.blocked_staged_globs` (including `.stewardkit.local.toml`; ordered `!` negations, last match wins, `"!.env.example"` default).

## Pitfalls

- **Stretching, silent fallbacks, or passive mentions:** never stretch an unrelated skill, silently fall back to a generic subagent, skip warning on an unmatched domain (and pausing if `require_specialist_skills = true`), or omit load-on-entry and `Loaded skill: <name> (<path>)` citation.
- **Fabricated delegation or lead-session edits:** never claim subagent reviews in single-agent mode or make "quick" lead edits when subagents are active.
- **Duplicating unmanaged rules:** keep one canonical rules file (`AGENTS.md`) and point secondary harness files to it.
- **Skipping coherence checks or overlapping writers:** causes silent clobbers and mutually undoing fixes.
- **Runaway loops or poor hygiene:** never ignore stalls, non-convergence, overnight limits, blocked staged files, or leftover `--basetemp` dirs.

## Verification

1. Work lives on a feature branch (not `git.default_branch`).
2. Execution matched `profile`, `orchestration_mode`, and `require_specialist_skills` without fabricated delegation: delegated tasks loaded/cited a matching user-installed specialist `SKILL.md` for that domain, or warned owner (pausing for approval if `true`).
3. Free disk at `hygiene.disk_check_path` meets `hygiene.min_free_disk_gb` (`> 0`).
4. Any same-spot choice passes both test sets and is logged under **"Same-spot choices"** in `docs.how_it_works`.
5. Zero files blocked by `git.blocked_staged_globs` (honoring ordered `!` negations) are staged; all temp copies/`--basetemp` dirs are deleted.
