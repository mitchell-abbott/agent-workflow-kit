# Agent Workflow Kit

**`agent-workflow-kit` gives AI coding agents across 10 harnesses one consistent engineering workflow—branch-first discipline, adaptive specialist orchestration, an intent-first quality bar, and frozen read-only review sweeps—without bloating your repositories.** Install the workflow skills globally once per machine, pair them with thin `< 4 KB` managed repo shims (or run zero-footprint Global Mode with zero committed files), and enforce everything with a pure-stdlib Python `>=3.11` CLI.

[Quickstart](#10-second-quickstart) · [Install Options](#install-options) · [Day-to-Day Workflow](#how-day-to-day-work-feels) · [Profiles](#workflow-profiles) · [Configuration](#configuration-overview-3-files-4-layers) · [Operating Modes](#three-operating-modes) · [Harnesses](#supported-harnesses) · [Recipes](#common-recipes) · [Full Config & CLI Reference](docs/configuration.md)

## Why `agent-workflow-kit` (Hybrid Distribution)

Teams mix AI coding harnesses (`Antigravity`, `Claude Code`, `Codex`, `Copilot`, `Junie`, `OpenCode`, `Pi`, `Qwen Code`, `DeepSeek Harness`, `Goose`) on the same codebase. Copying specialist skills into repos bloats git history and drifts across tools, while leaving workflow rules in chat lets agents forget them.

- **Global plugin & workflow skills (once per machine):** `workflow-kit install-global` installs the dual-native Antigravity + Claude Code plugin and four portable workflow skills (`workflow-init`, `workflow-orchestrate`, `workflow-sweep`, `workflow-intent-bar`) at the user level. User specialist skills stay in your home directory and are **never** copied into repositories (`skills_mode = "global"`).
- **Thin `< 4 KB` managed-block repo shims:** `workflow-kit init` writes `.workflow-kit.toml` and inserts a compact `<!-- workflow-kit:start --> ... <!-- workflow-kit:end -->` contract into each enabled harness's rule file—preserving your project-specific rules outside those markers byte-for-byte (including `CRLF`).

## 10-Second Quickstart

**Prerequisites:** Python `>=3.11` and `git` (zero third-party runtime dependencies on macOS/Linux; `tzdata` installed automatically on Windows).

```bash
# 1. Install the CLI (bundles plugin manifests, rules, and all 4 workflow skills)
uv tool install git+https://github.com/mitchell-abbott/agent-workflow-kit.git

# 2. Register workflow skills globally for auto-detected harnesses (or pass --all)
workflow-kit install-global

# 3. Initialize a repo and idempotently gitignore .workflow-kit.local.toml
workflow-kit init --update-gitignore

# 4. Run full diagnostics (works from any nested subdirectory inside the repo)
workflow-kit doctor
```

## Install Options

### Full CLI + Plugin & Skills (Recommended)

Installs both `workflow-kit` and `agent-workflow-kit` console entry points with all plugin manifests, `rules/AGENTS.md`, and the four workflow skills bundled inside the wheel (`workflow_kit/_kit_data` — no local git checkout required):

```bash
# With uv (recommended)
uv tool install git+https://github.com/mitchell-abbott/agent-workflow-kit.git

# Or with pipx
pipx install git+https://github.com/mitchell-abbott/agent-workflow-kit.git

# Or with mise
mise use -g "pipx:git+https://github.com/mitchell-abbott/agent-workflow-kit.git"
```

Then register global skills/plugin assets once per machine (`workflow-kit install-global` auto-detects installed harnesses; pass `--all` or `--harnesses ...` to select explicitly):

```bash
workflow-kit install-global
```

### Zero-Install Runners (`uvx` / `pipx run`)

Run any command without a permanent global CLI install:

```bash
# With uvx
uvx --from git+https://github.com/mitchell-abbott/agent-workflow-kit.git workflow-kit install-global

# Or with pipx run
pipx run --spec git+https://github.com/mitchell-abbott/agent-workflow-kit.git workflow-kit install-global
```

When running from a wheel's bundled `_kit_data`, `install-global --mode auto` automatically **copies** assets rather than symlinking into ephemeral `uvx` / `pipx run` caches, so your global skills never break when the cache is evicted (local source checkouts still symlink on macOS/Linux, and explicit `--mode symlink` is honored).

### Skills-Only (`npx skills add`)

Install only the 4 bundled workflow skills globally (`-g` keeps skills in your user directory rather than polluting project repos):

```bash
npx skills add mitchell-abbott/agent-workflow-kit --all -g
```

> **Skills-only note:** `npx skills add` installs the 4 `SKILL.md` skills only. Pair it with the `workflow-kit` CLI (`uv tool install` or `uvx`) for managed repo shims (`init` / `sync` / `uninstall-repo`), `doctor`, `check-tests`, `user-config`, and Antigravity's `plugin.json` + `rules/AGENTS.md`.

### Claude Code Native Plugin Marketplace

Install directly inside Claude Code as a user-scoped plugin (skills/plugin only — pair with the `workflow-kit` CLI for repo shims and checks):

```text
/plugin marketplace add mitchell-abbott/agent-workflow-kit
/plugin install agent-workflow-kit@agent-workflow-kit --scope user
```

> **Optional specialist skills:** `agent-workflow-kit` delegates coding, testing, docs, and git work to **user-level** specialist skills. If you do not have any installed yet, [`agency-agents`](https://github.com/msitarzewski/agency-agents) is suggested as an optional default (`recommended_specialist_catalog`; set `""` to silence).

## How Day-to-Day Work Feels

### The 4 Bundled Skills

| Skill | What It Does | Example Prompt |
| --- | --- | --- |
| **`workflow-init`** | Onboards a new repo (short interview + starter docs) or an existing repo (reads code/history, backfills `docs/intent.md` with `(Inferred — confirm)` tags, preserves existing rules). | *"Run `workflow-init` on this repo with the `standard` profile."* |
| **`workflow-orchestrate`** | Plans branch-first work, adapts to subagents or phased single-agent hats, checks cross-file coherence, and enforces disk/secret/anti-loop hygiene. | *"Use `workflow-orchestrate` to implement webhook retries on a feature branch."* |
| **`workflow-sweep`** | Runs checkpoint commit, diff-scoped frozen read-only review, independent triage, all-inclusive class fixes, fresh re-reviews, PR/merge delivery, and temp cleanup. | *"Run `workflow-sweep` on this branch before opening the PR."* |
| **`workflow-intent-bar`** | Enforces `docs.intent` authority, the 7-item Quality Bar, categorized out-of-bar nits, optional `real_cases_only`, and test/doc parity standards. | *"Triage these review findings against `workflow-intent-bar`."* |

### 4-Step Branch Lifecycle

1. **Branch & plan (`workflow-orchestrate`):** Create a feature branch off `git.default_branch` and check cross-file coherence before editing.
2. **Implement & test:** Delegate to user-level specialists (or switch hats cleanly in single-agent mode) with unit tests covering the full behavior class.
3. **Frozen sweep (`workflow-sweep`):** Checkpoint-commit, freeze the working tree, run a diff-scoped read-only review + separate triage against The Bar, fix all kept findings in one round, and re-review with a fresh reviewer until clean.
4. **Deliver & clean up:** Open/update a PR (`pull-request`) or merge (`direct-merge`) per `git.delivery_mode` and delete temporary scratch files.

### The Bar vs. Categorized Nits

| What **IS** a Finding (The Bar — 7 Items) | What Is **NOT** a Finding (Categorized Nits) |
| --- | --- |
| 1. **Bug** (wrong logic, state, output, or corrupted data) | Wording polish or doc phrasing tweaks |
| 2. **Bad alert** (wrong, misleading, noisy, or high-volume) | Formatting or stylistic preferences |
| 3. **Bypassed safety/security rule** (auth, isolation, halts, caps) | Speculative coverage edges |
| 4. **Incorrect docs** (contradicting code, CLI flags, or `docs.intent`) | Optional internal refactors |
| 5. **Doc-reading test** (test reading repo Markdown instead of app behavior) | Minor DX / ergonomics polish |
| 6. **Tests-doc parity gap** *(when `bar.require_tests_doc_parity = true`)* | *(Logged by category in `<nits_dir>/<category>.md`—never one giant `nits.md`—sweep-exempt and cleaned up only on the owner's schedule.)* |
| 7. **Avoidable manual owner step** (command/edit an agent can automate) | |

## Workflow Profiles

Choose a preset with `workflow-kit init --profile <light|standard|strict>` (default: `standard`):

- **`light`** — Fast solo repos: direct merges, minimal starter docs (`intent` + `how-it-works` only), streamlined single-pass review without `docs/findings.md` or `docs/nits/` ceremony.
- **`standard` (default)** — Balanced teams: PR delivery, full frozen sweep, categorized nits, `no_test_figures_in_docs`, and opt-in test parity disabled by default.
- **`strict`** — High-rigor / regulated repos: requires subagent delegation, PR delivery (override with `--delivery-mode direct-merge` for solo owners), and 1:1 `docs.tests` parity enforced in `doctor`.

| Setting | `light` | `standard` (default) | `strict` |
| --- | --- | --- | --- |
| `orchestration_mode` | `"auto"` | `"auto"` | `"subagents"` |
| `git.delivery_mode` | `"direct-merge"` | `"pull-request"` | `"pull-request"` |
| `bar.require_tests_doc_parity` | `false` | `false` | `true` |
| `bar.no_test_figures_in_docs` | `false` | `true` | `true` |
| `bar.real_cases_only` | `false` | `false` | `false` |
| `hygiene.max_followups_before_checkin` | `0` | `2` | `2` |
| `hygiene.allow_overnight_loops` | `false` | `false` | `false` |

- **Effortless profile switching:** By default, `workflow-kit init` omits any of the 7 keys above that match the chosen profile (`--full` writes them all). Editing `profile = "strict"` later switches every omitted key automatically; explicitly written keys stay pinned.
- **When to run `workflow-kit sync`:** Only when changing `harnesses`, `antigravity_file`, `junie_legacy_guidelines`, `copilot_apply_to`, or after upgrading `agent-workflow-kit`. Changing `profile`, `git.*`, `hygiene.*`, `bar.*`, `docs.*`, or `tests.*` requires **no** `sync` because managed blocks reference `.workflow-kit.toml` keys generically.

## Configuration Overview (3 Files, 4 Layers)

| File | Scope | Committed? | Purpose |
| --- | --- | --- | --- |
| **`.workflow-kit.toml`** | Team / CI | **Yes** | Shared policy (`profile`, harnesses, `git`, `bar`, `hygiene`, `docs`, `tests`). |
| **`.workflow-kit.local.toml`** | Per-repo personal | **No** (gitignored) | 7 personal/machine overrides only (`orchestration_mode`, `recommended_specialist_catalog`, `docs.{timezone,clock_format}`, `hygiene.{min_free_disk_gb,disk_check_path,allow_overnight_loops}`). |
| **`~/.config/workflow-kit/config.toml`** | Per-machine user | **No** (user home) | Personal Project Mode fallbacks (same 7 keys) + full Global Mode defaults & `[workflow_kit.projectless]`. |

**4-Layer Precedence:** `1. Profile defaults` → `2. User config` → `3. Shared .workflow-kit.toml` → `4. Local .workflow-kit.local.toml` *(inspect effective values and provenance anytime with `workflow-kit config [--json]`)*.

```toml
# .workflow-kit.toml (minimal — profile-matching keys omitted so switching `profile` updates them)
[workflow_kit]
schema_version = 1
profile = "standard"
harnesses = ["antigravity", "claude", "codex", "copilot", "junie", "opencode", "pi", "qwen", "deepseek", "goose"]

[workflow_kit.git]
default_branch = "main"
merge_strategy = "no-ff"

[workflow_kit.docs]
timezone = "local"       # Detects TZ / /etc/localtime, falls back to UTC
nits_dir = "docs/nits"   # Set "" to disable categorized nits
```

```toml
# .workflow-kit.local.toml (gitignored personal override — 7 allowlisted keys only)
[workflow_kit]
orchestration_mode = "single-agent"

[workflow_kit.docs]
timezone = "America/Chicago"
```

```toml
# ~/.config/workflow-kit/config.toml (user-level defaults — `workflow-kit user-config init`)
[workflow_kit]
schema_version = 1
profile = "standard"

[workflow_kit.projectless]
state_mode = "chat"               # "chat" or "external"
exclude_paths = ["~/scratch"]     # Silence Global Mode in throwaway folders
```

> **See [`docs/configuration.md`](docs/configuration.md)** for all 32 shared keys, all 14 user-level keys, validation rules, opt-in gates (`real_cases_only`, `nits_dir`, directory docs), and the complete CLI & `doctor` reference.

## Three Operating Modes

| Mode | Trigger | Repo Files Written | Typical Use Case |
| --- | --- | --- | --- |
| **Project Mode** (`project`) | `.workflow-kit.toml` exists (always wins, even inside `exclude_paths`) | `.workflow-kit.toml` + managed harness shims | Your own or team-adopted repositories. |
| **Automatic Global Mode** (`global`) | No `.workflow-kit.toml` and path not excluded | **Zero** | Company, client, or open-source repos where you cannot commit kit files. |
| **Excluded Mode** (`excluded`) | No `.workflow-kit.toml` and path matches `projectless.exclude_paths` | **Zero** | Throwaway scratch folders where you want workflow automation silent. |

Set up Global Mode once per machine with zero repo footprint:

```bash
workflow-kit user-config init --profile standard --timezone local --state-mode chat --exclude-path ~/scratch
```

In Global Mode, agents respect the repository's existing rules first, infer the default branch from git (`origin/HEAD` → `main`/`master`), skip git steps in non-git folders, keep findings/nits in chat (or an external `$XDG_STATE_HOME` / `%LOCALAPPDATA%` directory when `state_mode = "external"`), and run `workflow-kit check-tests --doc-readers-only` without needing `docs/tests.md`.

## Supported Harnesses

### First-Class Harnesses (10)

| Harness ID | Global Plugin / Skills Path | Optional Global Rules (`--with-global-rules`) | Repo Shim File(s) |
| --- | --- | --- | --- |
| `antigravity` | `~/.gemini/config/plugins/agent-workflow-kit` | — | `AGENTS.md` (or `GEMINI.md`; `24 KB` cap) |
| `claude` | `~/.claude/skills/<skill>` | `~/.claude/CLAUDE.md` | `CLAUDE.md` |
| `codex` | `~/.agents/skills/<skill>` *(+ `~/.codex/skills/<skill>` if `~/.codex` exists)* | `~/.codex/AGENTS.md` | `AGENTS.md` |
| `copilot` | `~/.copilot/skills/<skill>` | — | `.github/copilot-instructions.md` & `.github/instructions/workflow-kit.instructions.md` |
| `junie` | `~/.junie/skills/<skill>` | `~/.junie/AGENTS.md` | `AGENTS.md` *(+ `.junie/guidelines.md` if enabled)* |
| `opencode` | `~/.config/opencode/skills/<skill>` *(`$XDG_CONFIG_HOME` / `%APPDATA%\opencode`)* | `~/.config/opencode/AGENTS.md` *(XDG / `%APPDATA%`)* | `AGENTS.md` |
| `pi` | `~/.pi/agent/skills/<skill>` | `~/.pi/agent/AGENTS.md` | `AGENTS.md` |
| `qwen` | `~/.qwen/skills/<skill>` | `~/.qwen/QWEN.md` | `AGENTS.md` |
| `deepseek` | `~/.dsh/skills/<skill>` | `~/.dsh/AGENTS.md` | `AGENTS.md` |
| `goose` | `~/.config/goose/skills/<skill>` *(`$XDG_CONFIG_HOME` / `%APPDATA%\Block\goose\config`)* | `~/.config/goose/AGENTS.md` *(XDG / `%APPDATA%`)* | `AGENTS.md` |

- **t3code** ([t3.codes](https://t3.codes)): Works automatically through its configured underlying provider (`Codex`, `Claude Code`, `OpenCode`, `Pi`, `Antigravity`).
- **Odysseus** ([github.com/odysseus-dev/odysseus](https://github.com/odysseus-dev/odysseus)): All 4 `skills/*/SKILL.md` files use Odysseus's 4 standard headings (`When to use`, `Procedure`, `Pitfalls`, `Verification`) for direct import; copy `rules/AGENTS.md` as the system prompt.

## Common Recipes

- **New repository:** `workflow-kit init --profile standard --scaffold-docs --update-gitignore`, then ask your agent to run `workflow-init` and verify with `workflow-kit doctor`.
- **Existing repository:** Branch first, run `workflow-kit init --update-gitignore` (existing rules outside markers stay byte-identical; pass `--antigravity-file GEMINI.md` if you already use `GEMINI.md`), then run `workflow-init` to backfill `docs/intent.md` with `(Inferred — confirm)` tags.
- **Company / OSS repo (zero repo files):** Run `workflow-kit user-config init` once; inspect mode with `workflow-kit config` and scan Python tests with `workflow-kit check-tests --doc-readers-only`.
- **JS/TS colocated tests vs. Go/Rust/Java repos:** For colocated `src/**/*.test.ts`, set `tests.roots = ["."]` (build/VCS dirs like `node_modules` are skipped automatically). For Go, Rust, Java, C#, Ruby, PHP, Swift, or Kotlin repos, keep `bar.require_tests_doc_parity = false` (`check-tests` parses Python and JS/TS/TSX and emits an advisory `unsupported_lang` warning otherwise).
- **PR-only teams & large repos (directory docs):** Set `docs.findings = ""` to opt out of `docs/findings.md`, and point `docs.intent`, `docs.how_it_works`, or `docs.tests` to directories (e.g., `docs.tests = "docs/tests"` scans all contained `.md` files recursively, skipping `README.md` and symlinks).
- **Clean uninstall:** `workflow-kit uninstall-repo --remove-config` strips managed blocks from a repo (preserving user content and deleting kit-only files); `workflow-kit install-global --uninstall` removes only `agent-workflow-kit` global assets without touching user skills.

### Pre-Commit & Consumer GitHub Actions CI

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/mitchell-abbott/agent-workflow-kit
    rev: v0.1.0
    hooks:
      - id: workflow-kit-sync-check
      - id: workflow-kit-check-tests
      - id: workflow-kit-doctor
```

```yaml
# .github/workflows/workflow-kit.yml (consumer repository CI)
name: Workflow Kit
on: [push, pull_request]
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v10.4.1
      - run: uvx --from git+https://github.com/mitchell-abbott/agent-workflow-kit.git workflow-kit sync --check --json
      - run: uvx --from git+https://github.com/mitchell-abbott/agent-workflow-kit.git workflow-kit doctor --json
```

*(All 8 CLI subcommands support `--json`; `sync`, `uninstall-repo`, and `check-tests` ignore user and local configs so CI stays strictly isolated.)*

## Security Highlights, Documentation, & License

- **Security boundaries:** Strict component-by-component repository containment and symlink blocking (`assert_contained_path` + `resolve_path_strict_cycles`), foreign Windows drive/UNC rejection before disk probing, CI-isolated shared config reads (`include_local=False`, `include_user=False`), external `disk_check_path` trust limited to local/user config, strict 4-asset Antigravity copy allowlist, and zero code execution during static `check-tests`. See [SECURITY.md](SECURITY.md).
- **Documentation:**
  - [docs/configuration.md](docs/configuration.md) — Complete key-by-key config reference, 4-layer precedence, opt-in gates, and full CLI / `doctor` reference.
  - [docs/how-it-works.md](docs/how-it-works.md) — Architecture, plugin invariants, marker engine, static parsers, and CI design.
  - [docs/intent.md](docs/intent.md) — Owner-confirmed product decisions.
  - [docs/tests.md](docs/tests.md) · [docs/findings.md](docs/findings.md) · [docs/nits/README.md](docs/nits/README.md) — Self-dogfooded test parity, sweep log, and categorized nits.
  - [CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) · [CHANGELOG.md](CHANGELOG.md)
- **License:** Released under the [MIT License](LICENSE).
