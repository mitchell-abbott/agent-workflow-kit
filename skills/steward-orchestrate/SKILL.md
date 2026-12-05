---
name: steward-orchestrate
description: >-
  Guides adaptive orchestration (subagents or phased single-agent fallback),
  profile pacing, canonical unmanaged repo rules, branch-first setup, coherence
  checks, active monitoring, anti-loop guardrails, and disk/scratchpad hygiene.
  Use when coordinating multi-step work in a repo.
---

# Workflow Orchestration

## When to use

Use whenever planning, delegating, or coordinating work in a repo. Read `.stewardkit.toml` (plus valid user-level and gitignored `.stewardkit.local.toml` overrides; see `steward-init` for the 4-layer precedence, profile table, and 7-key allowlist).
- **Automatic Global Mode (no `.stewardkit.toml`):** Run zero-footprint (never create kit files inside the repo), respect existing repo rules/conventions first, skip git steps in non-git scratch folders, and stay silent when `stewardkit config` reports `mode = "excluded"`.

Related skills: `steward-init` (onboarding & profiles), `steward-intent-bar` (intent, The Bar, nits, locks), `steward-sweep` (pre-delivery sweep).

## Procedure

### 1. Adaptive Orchestration (`orchestration_mode`) & Profile Pacing

Check effective `profile` and `orchestration_mode` (`auto` | `subagents` | `single-agent`):

- **Profile pacing:** `light` (fast solo: `auto`, `direct-merge`, minimal docs, streamlined review); `standard` (balanced team: `auto`, `pull-request`, opt-in parity, follow-up cap `2`); `strict` (maximum rigor: `subagents`, `pull-request`, parity required, follow-up cap `2`).
- **`auto` (default):** use **Subagent Delegation** when subagent tools exist; otherwise run **Phased Single-Agent Fallback** — never fabricate delegation.
- **`subagents`:** require specialist delegation; if the harness lacks subagent tools, ask the owner to switch harnesses or set `orchestration_mode = "auto"`/`"single-agent"` in `.stewardkit.local.toml`.
- **`single-agent`:** execute phases sequentially in one session.

#### Subagent Delegation (when active)

- Delegate execution to matching user-installed specialist skills (never copy skills into repos; suggest `recommended_specialist_catalog` optionally only if none exist locally): code → engineering; tests/QA → test specialist; docs/`docs.findings`/`docs.nits_dir` → technical writer; conflicts → architecture; triage → domain specialist distinct from the reviewer; git → git specialist; research → research; cleanup → devops/cleanup.
- **Lead only orchestrates:** select specialists, enforce order/freezes/hygiene, talk to the owner, run quick read-only checks (`git status`, free disk), and record owner rules from chat into the repo's canonical rules file. Fold small edits into the next specialist's brief; state why if a rare exception occurs.

#### Phased Single-Agent Fallback (`single-agent`, or `auto` without subagents)

- **Never fabricate delegation.** Switch hats explicitly per phase: (1) Architect coherence check → (2) Implementer/Test edits → (3) Technical Writer doc updates → (4) Checkpoint commit + isolated read-only Reviewer pass (`steward-sweep`) + separate Triage pass → (5) Git delivery & cleanup.

### 2. Canonical Unmanaged Repo Rules

Prevent multi-harness drift by recording project-specific rules (outside `<!-- stewardkit:start/end -->`) in **one canonical file** — `AGENTS.md` (or `GEMINI.md` if Antigravity-only) — and pointing secondary harness files (`CLAUDE.md`, Copilot instructions, `.junie/guidelines.md`) to it instead of duplicating rules.

### 3. Branch-First Workflow & Coherence Checks

1. **Branch first:** verify `git.default_branch` is clean, then branch via git specialist: `git switch --no-track -c <branch-name> <default_branch>`. Never commit new work onto `git.default_branch`.
2. **Disjoint parallel ownership:** assign non-overlapping file paths to concurrent writers so two subagents never edit the same file.
3. **Whole-round coherence check (before editing):** map planned changes across files/interfaces so fixes cannot undo each other. Settle same-spot conflicts via an architecture specialist (or Architect phase) so the result satisfies every finding, passes both test sets, and is logged under **"Same-spot choices"** in `docs.how_it_works`.

### 4. Monitoring, Guardrails, & Hygiene

- **Active monitoring:** stop scope creep, reviewer edits during freeze, forbidden actions (deploying, force-pushing, staging `git.blocked_staged_globs`, runaway tests), and low disk space immediately; escalate stalls right away.
- **Anti-loop guardrails:** honor `hygiene.allow_overnight_loops` (`false` = stop at a clean checkpoint); pause to check in if findings repeat, fail to converge, or exceed `hygiene.max_followups_before_checkin` (`> 0`) new follow-ups; respect `bar.protected_files` and safety guards.
- **Disk, secret, & scratchpad hygiene:** check free disk at `hygiene.disk_check_path` against `hygiene.min_free_disk_gb` (`> 0`) before every review/fix round; pass `--basetemp <session-scratchpad>/<subagent-temp>` and delete temp repo copies/`--basetemp` dirs before reporting; never force-push; verify `git diff --cached --name-only` blocks `git.blocked_staged_globs` (including `.stewardkit.local.toml`; gitignore-style `!` negation allowlists are evaluated in order, last match wins, with `"!.env.example"` allowed by default).

## Pitfalls

- **Fabricated delegation or lead-session edits:** never claim subagent reviews in single-agent mode or make "quick" lead edits when subagents are active.
- **Duplicating unmanaged rules across harness files:** keep one canonical rules file (`AGENTS.md`) and point other harness files to it.
- **Skipping coherence checks or overlapping parallel writers:** causes silent clobbers and mutually undoing fixes.
- **Runaway loops or poor hygiene:** never ignore stalls, non-convergence, overnight limits, blocked staged files, or leftover `--basetemp` dirs.

## Verification

1. Work lives on a dedicated feature branch (not `git.default_branch`).
2. Execution matched effective `profile` and `orchestration_mode` cleanly without fabricated delegation.
3. Free disk at `hygiene.disk_check_path` meets `hygiene.min_free_disk_gb` (`> 0`).
4. Any same-spot choice passes both test sets and is logged under **"Same-spot choices"** in `docs.how_it_works`.
5. Zero files blocked by `git.blocked_staged_globs` (honoring ordered `!` negations) are staged, and all temp copies and `--basetemp` dirs are deleted.
