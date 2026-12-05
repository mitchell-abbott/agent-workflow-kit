# Findings & Sweep Log

Tracks active branch progress, review rounds, kept findings, and follow-ups for `stewardkit`. Exempt from reviewer findings (`bar.exempt_review_files`). Never delete dropped findings or follow-ups—mark them `Dropped` with the reason. All timestamps are in US Central Time (`CT`, 12-hour clock).

## Current Branch Overview

| Branch | Started (CT) | Status | Next Gate |
| --- | --- | --- | --- |
| `feat/enforce-specialist-skill-loading` | Dec 5, 2026, 1:45 AM CT | Sweep Clean | Push & PR #8 CI (squash merge to main) |

## Active Branch Steps & Kept Findings

- **Implementation (`Dec 5, 2026, 1:45 AM CT`):** Added profile-governed `[stewardkit].require_specialist_skills` (`strict` default `true`), `stewardkit doctor --allow-missing-specialists`, mandatory specialist `SKILL.md` load-on-entry/citation, inline diff handoff for read-only reviewers, and the PR CI/status-checks merge guard.
- **Round 1 Checkpoint (`41a28d2`, Dec 5, 2026, 2:02 AM CT):** Frozen diff-scoped review (`agency-code-reviewer`) and independent triage (`agency-reality-checker`) confirmed 2 Kept Bar #4 doc findings (`F1`, `F2`, 0 code bugs); both fixed in Round 1 and out-of-bar notes logged to `docs/nits/{wording,ergonomics,style}.md`.
- **Round 2 Fresh Re-Review (`d94104a`, Dec 5, 2026, 2:05 AM CT):** Fresh read-only re-review (`agency-code-reviewer`) verified `F1` and `F2` resolved and cleared with **0 new findings**.
- **Round 3 Drift-Warning Review (`0ce95a1`, Dec 5, 2026, 2:19 AM CT):** Frozen review and independent triage (`agency-reality-checker`) on non-blocking `stewardkit config` drift-warning additions confirmed 1 Kept Bar #4 doc class (`F3`: `sync_drift` documented as printed in table output when it is `--json`-only); fixed across all 6 doc/skill files and out-of-bar notes logged to `docs/nits/{style,wording,coverage}.md`.
- **Round 4 Fresh Re-Review (`a73da46`, Dec 5, 2026, 2:23 AM CT):** Fresh read-only re-review (`agency-code-reviewer`) verified `F3` resolved and cleared with **0 new findings** and **0 nits**.
- **Round 5 Domain-Agnostic Policy Review (`fa3851b`, Dec 5, 2026, 2:45 AM CT):** Frozen diff-scoped review (`agency-code-reviewer`) and independent triage (`agency-reality-checker`) confirmed 3 Kept Bar #4 sibling-doc findings (`F4`, `F5`, `F6`) contradicting refined `docs/intent.md` `1.14`; all 3 fixed in Round 5.
- **Round 6 Fresh Re-Review (`7cfb4e8`, Dec 5, 2026, 2:48 AM CT):** Fresh read-only re-review (`agency-code-reviewer`) verified `F4`, `F5`, and `F6` resolved and cleared with **0 new findings** and **0 nits**.

| ID | Triage | Bar | Status | Summary |
| --- | --- | --- | --- | --- |
| `F1` | `Keep` | #4 | `Verified (Round 2)` | `docs/configuration.md:335` Excluded Mode walkthrough omitted `specialists` from the list of checks skipped cleanly by `stewardkit doctor`. |
| `F2` | `Keep` | #4 | `Verified (Round 2)` | `docs/tests.md:159` description of `test_doctor_specialists_check_warns_with_catalog_or_passes_when_disabled_or_installed` stated "never failing" without qualifying that it applies when `require_specialist_skills = false` (default `standard` profile). |
| `F3` | `Keep` | #4 | `Verified (Round 4)` | `sync_drift` documented as printed in `stewardkit config` table output across 6 docs/skill (`docs/how-it-works.md`, `docs/configuration.md`, `skills/steward-orchestrate/SKILL.md`, `README.md`, `docs/tests.md`, `CHANGELOG.md`) when it is `--json`-only (table output prints drift under `warnings`). |
| `F4` | `Keep` | #4 | `Verified (Round 6)` | `docs/configuration.md:147` `require_specialist_skills` row still stated the narrower pre-refinement rule instead of domain-agnostic binding, no unrelated-skill stretching or silent fallback, and unmatched-domain pause (`true`) vs. explicit warning (`false`). |
| `F5` | `Keep` | #4 | `Verified (Round 6)` | `README.md:98` specialist-skills callout still listed a narrowing role subset ("coding, testing, docs, and git") and omitted the `require_specialist_skills = false` qualifier on `recommended_specialist_catalog = ""` and unmatched-domain warning/pause behavior. |
| `F6` | `Keep` | #4 | `Verified (Round 6)` | `skills/steward-sweep/SKILL.md:36,42` and `docs/how-it-works.md:42` still described reviewer/triager specialist binding as `(mandatory when require_specialist_skills = true)` instead of always binding a matching user-installed specialist `SKILL.md` loaded on entry and cited (warning the owner if unmatched and pausing for approval when `require_specialist_skills = true`). |

## Completed Branches

| Branch | Started (CT) | Merged (CT) | Merge Commit | Summary |
| --- | --- | --- | --- | --- |
| `release/v0.2.0` | Dec 5, 2026, 1:23 AM CT | Dec 5, 2026, 1:37 AM CT | `1baae88` | Prepared and released v0.2.0 to PyPI, GitHub Releases, and Homebrew tap. |
| `feat/blocked-staged-globs-negation` | Dec 5, 2026, 12:43 AM CT | Dec 5, 2026, 1:20 AM CT | `d811ab1` | Added segment-aware gitignore-style `!` negation allowlist support in `git.blocked_staged_globs` and default `"!.env.example"`; cleared 3 review rounds (`F1`–`F5` resolved, 0 findings on Round 3). |

## Follow-Ups

| ID | Status | Started (CT) | Completed (CT) | Summary |
| --- | --- | --- | --- | --- |
| — | — | — | — | None |

## Upcoming Stages

| Stage | Status | Summary |
| --- | --- | --- |
| — | — | None |
