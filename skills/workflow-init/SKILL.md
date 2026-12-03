---
name: workflow-init
description: >-
  Onboards a new or existing repo onto Agent Workflow Kit: selects a profile,
  configures .workflow-kit.toml and optional gitignored .workflow-kit.local.toml,
  runs workflow-kit init around existing rules, pre-populates docs, and verifies
  workflow-kit doctor. Use when setting up workflow config, rules, or docs.
---

# Workflow Onboarding & Initialization

## When to use

Onboard a **new repo (Mode A)** (no established code/tests/docs) or an **existing repo (Mode B)** (existing code, tests, docs, rules, or git history — always work on a feature branch such as `chore/init-workflow-kit`, never `git.default_branch`).

Related skills: `workflow-orchestrate` (orchestration, canonical repo rules, hygiene), `workflow-intent-bar` (intent, The Bar, nits, `real_cases_only`, parity), `workflow-sweep` (pre-delivery sweep).

## Procedure

### Profile Defaults (`--profile`)

Explicit CLI flags or `.workflow-kit.toml` keys override profile defaults:

| Setting | `light` | `standard` (default) | `strict` |
| --- | --- | --- | --- |
| `orchestration_mode` | `auto` | `auto` | `subagents` |
| `git.delivery_mode` | `direct-merge` | `pull-request` | `pull-request` |
| `bar.require_tests_doc_parity` | `false` | `false` | `true` |
| `bar.no_test_figures_in_docs` | `false` | `true` | `true` |
| `bar.real_cases_only` | `false` | `false` | `false` |
| `hygiene.max_followups_before_checkin` | `0` | `2` | `2` |
| `hygiene.allow_overnight_loops` | `false` | `false` | `false` |

- Solo owners on `strict` wanting direct merges pass `--delivery-mode direct-merge`.
- `hygiene.min_free_disk_gb` defaults to `5.0` (`0` disables; `hygiene.disk_check_path = ""` checks repo root).
- `--scaffold-docs` under `light` creates only `docs.intent` and `docs.how_it_works`; under `standard`/`strict` it adds `docs.findings` (when non-empty) and `<nits_dir>/README.md` (when `nits_dir` is non-empty); `docs.tests` is scaffolded only when `bar.require_tests_doc_parity = true`. Directory-configured doc paths (no `.md` suffix, or existing directories) scaffold `<dir>/README.md`.

### `init` Flags, Lifecycle Commands, & Local Overrides

All repo commands accept an optional `[PATH]` defaulting to `.`. `config`, `sync`, `uninstall-repo`, `check-tests`, and `doctor` walk upward from nested subdirectories to the nearest `.workflow-kit.toml` (stopping at `.git` boundaries) and support `--json` for CI/automation; `init` always targets the exact requested directory. Install global workflow skills separately via `workflow-kit install-global` (auto-detects installed harnesses by default; pass `--harnesses ...` or `--all`; never copy skills into repos).

- **`workflow-kit init` flags:** `--profile`, `--orchestration-mode`, `--delivery-mode`, `--require-tests-doc-parity` / `--no-require-tests-doc-parity`, `--harnesses`, `--antigravity-file` (`AGENTS.md`|`GEMINI.md`), `--junie-legacy-guidelines`, `--copilot-apply-to`, `--default-branch`, `--merge-strategy` (`no-ff`|`squash`|`ff-only`), `--min-free-disk-gb`, `--disk-check-path`, `--timezone` (`local`|IANA), `--clock-format` (`12h`|`24h`), `--nits-dir`, `--test-roots`, `--real-cases-only`, `--recommended-specialist-catalog`, `--scaffold-docs`, `--update-gitignore`, `--full`, `--force`, `--dry-run`.
- **Fail-closed, minimal TOML & `schema_version`:** existing `.workflow-kit.toml` blocks `init` unless `--force` is passed (prefer editing `.workflow-kit.toml` + `workflow-kit sync`). `init` writes `schema_version = 1` and omits profile-matching keys by default so changing `profile` switches them automatically (`--full` writes all keys explicitly). Newer `schema_version` values ignore unknown keys/tables with advisory warnings in `config` and `doctor`.
- **Directory-or-file docs & findings opt-out:** `docs.intent`, `docs.how_it_works`, `docs.tests`, and `docs.findings` accept either a `.md` file or a directory path (e.g., `docs/tests` for multi-file parity scanning, skipping `README.md` and symlinks). Setting `docs.findings = ""` opts out of `docs/findings.md` for PR-only teams and omits it from default `bar.exempt_review_files`.
- **Inspect & uninstall:** `workflow-kit config [--home <dir>] [--json]` auto-detects `project`, `global`, or `excluded` mode and prints `git_repo`, `inferred_default_branch`, `user_config`, `[workflow_kit.projectless]` (including `external_state_dir` in `global` mode when `state_mode = "external"`), `resolved_timezone`, `user_overrides`, `local_overrides`, `warnings`, and per-key provenance (`default`|`profile`|`user`|`shared`|`local`). `workflow-kit uninstall-repo [--remove-config] [--dry-run] [--json]` strips managed blocks cleanly while preserving user rules, EOLs, and POSIX modes.
- **User-level config & 4-layer precedence (`workflow-kit user-config {init,path,show}`):** Cross-OS `~/.config/workflow-kit/config.toml` (`$XDG_CONFIG_HOME` / `%APPDATA%`) configures personal/Global Mode defaults plus `[workflow_kit.projectless]` (`state_mode = "chat" | "external"`, `exclude_paths`). Resolution follows 4 layers (`profile -> user -> shared -> local`): in `project` mode user config fills only omitted keys from the 7-key personal/machine allowlist; in `global` mode full user defaults apply with zero repo files created; paths matching `exclude_paths` (without `.workflow-kit.toml`) enter `excluded` mode.
- **`.workflow-kit.local.toml` (gitignored via `--update-gitignore`, in default `blocked_staged_globs`):** allows **only 7 personal/machine keys**: `[workflow_kit]` (`orchestration_mode`, `recommended_specialist_catalog`), `[workflow_kit.docs]` (`timezone`, `clock_format`), `[workflow_kit.hygiene]` (`min_free_disk_gb`, `disk_check_path`, `allow_overnight_loops`). Every shared key/table (`schema_version`, `[workflow_kit.bar]`, `[workflow_kit.git]`, `[workflow_kit.tests]`, `profile`, harness/sync keys, doc paths, `hygiene.max_followups_before_checkin`, and user-only `[workflow_kit.projectless]`) is locked out of `.workflow-kit.local.toml` and raises `ConfigError`.

### Mode A — New Project

1. **Interview concisely** (one question at a time when ambiguous): goal, safety invariants, non-goals, profile, harnesses, delivery mode, test layout (ask `bar.real_cases_only` only for external-world/real-data domains).
2. **Run `workflow-kit init ... --scaffold-docs --update-gitignore`**, tune any non-CLI keys (e.g., `tests.ignore_globs`, custom/directory `docs.*`, or `docs.findings = ""`), inspect `workflow-kit config`, and run `workflow-kit sync`.
3. **Draft starter docs** (via Technical Writer when delegating): `docs.intent` tagged `(Owner)`, `docs.how_it_works` tagged `(Owner, intent N.M)` / `(Default)`, plus `docs.tests` (only if parity enabled) and `docs.findings` / `<nits_dir>/README.md` (unless `light` or disabled).
4. **Verify** via `## Verification`. Suggest `recommended_specialist_catalog` optionally only if no user specialist skills exist locally.

### Mode B — Existing Project

Never overwrite existing docs unapproved; never leave blank placeholder stubs.

1. **Discover (read-only):** inspect `README.md`, existing rule files (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, Copilot/Junie), `.gitignore`, `git log`, test languages/roots (`check-tests` parses Python and JS/TS/TSX), and chat context.
2. **Run `workflow-kit init --update-gitignore` first** with detected flags (`--antigravity-file GEMINI.md` if `GEMINI.md` exists; keep parity off for non-Python/JS suites).
3. **Tune non-CLI keys & sync:** set `tests.ignore_globs` / `docs.*` (file, directory, or `docs.findings = ""`) / `bar.*` (align `bar.exempt_review_files` if manually changing `docs.nits_dir` or `docs.findings`), run `workflow-kit config` and `workflow-kit sync`, and check `git diff` confirms unmanaged rules stayed byte-identical.
4. **Pre-populate real drafts:** `docs.intent` with `(Owner)` vs `(Inferred — confirm)`, `docs.how_it_works`, `docs.tests` via `workflow-kit check-tests` (if parity enabled, organized by behavioral category), and `docs.findings` / `<nits_dir>/README.md` (unless `light` or disabled).
5. **Confirm inferred intent** with the owner before locking `docs.intent`.

## Pitfalls

- **Using `init --force` after manual TOML edits:** overwrites custom settings; edit `.workflow-kit.toml` and run `workflow-kit sync` instead.
- **Locked keys in or git-tracking `.workflow-kit.local.toml`:** fails `doctor` (`local_config` / `git_hygiene`); use `--update-gitignore` to ignore it safely.
- **Enabling parity on non-Python/JS repos:** keep `bar.require_tests_doc_parity = false` unless on Python or JS/TS/TSX.
- **Confusing `init` with `install-global` or copying specialist skills into repos:** workflow and specialist skills stay global.
- **Onboarding directly on `git.default_branch` or leaving empty stubs:** branch first on existing repos and backfill from real code/history.

## Verification

```bash
workflow-kit config
workflow-kit sync --check
workflow-kit check-tests   # when bar.require_tests_doc_parity = true
workflow-kit doctor
```

Confirm: (1) `git diff` keeps unmanaged rules outside markers byte-identical; (2) `.workflow-kit.local.toml` is gitignored and untracked; (3) all `(Inferred — confirm)` intent items are surfaced to the owner; (4) existing-repo onboarding is on a feature branch ready for `workflow-sweep`.
