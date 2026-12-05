# Findings & Sweep Log

Tracks active branch progress, review rounds, kept findings, and follow-ups for `stewardkit`. Exempt from reviewer findings (`bar.exempt_review_files`). Never delete dropped findings or follow-ups—mark them `Dropped` with the reason. All timestamps are in US Central Time (`CT`, 12-hour clock).

## Current Branch Overview

| Branch | Started (CT) | Status | Next Gate |
| --- | --- | --- | --- |
| `feat/blocked-staged-globs-negation` | Dec 5, 2026, 12:43 AM CT | Sweep Clean | Push & PR (squash merge to main) |

## Active Branch Steps & Kept Findings

- **Round 1 Checkpoint (`03f8100`, Dec 5, 2026, 12:58 AM CT):** Frozen diff-scoped review and independent triage returned 3 Kept findings (plus 1 non-blocking style nit logged in `docs/nits/style.md`).
- **Round 2 Fresh Re-Review (`5098ad5`, Dec 5, 2026, 1:08 AM CT):** Independent triage verified `F1`, `F2` (leading `./`/`/./` normalization), and `F3` resolved, and returned 2 new Kept findings (`F4`, `F5`, plus 1 non-blocking wording nit logged in `docs/nits/wording.md`).
- **Round 3 Fresh Re-Review (`060f719`, Dec 5, 2026, 1:13 AM CT):** Fresh read-only re-review verified `F4` and `F5` resolved and cleared with **0 new findings** (plus 1 optional wording nit logged in `docs/nits/wording.md`).

| ID | Triage | Bar | Status | Summary |
| --- | --- | --- | --- | --- |
| `F1` | `Keep` | #1, #2, #3 | `Verified (Round 2)` | `fnmatch.fnmatchcase` allowed `*`/`?`/`[...]` to cross `/` in `matches_blocked_staged_glob`, letting root-anchored and path-scoped single-`*` negations unblock nested secrets and causing false positives on directory names matching `.env.*`. |
| `F2` | `Keep` | #1, #3 | `Verified (Round 2)` | Asymmetric leading `./` and `/` normalization between paths and patterns in `matches_blocked_staged_glob` caused `./.env`, `!./.env.example`, and `/./.env` to miss matches (leading `./`/`/./` verified resolved; non-leading `.` tracked in `F5`). |
| `F3` | `Keep` | #1 | `Verified (Round 2)` | Anchor-only and dot-only empty patterns (`"!/"`, `"!./"`, `"/"`, `"."`, etc.) bypassed `GitConfig.__post_init__` validation and silently no-oped. |
| `F4` | `Keep` | #1, #2, #3 | `Verified (Round 3)` | Directory-only `**/` and `/**/` patterns collapsed to single `**` and erroneously matched root-level files (`len(rel_segments) < 2`). |
| `F5` | `Keep` | #1, #3 | `Verified (Round 3)` | Dropping non-leading `.` segments before anchoring caused `a/./` and `a/.` to lose root anchoring (and `a/.` to lose `dir_only`). |

## Completed Branches

| Branch | Started (CT) | Merged (CT) | Merge Commit | Summary |
| --- | --- | --- | --- | --- |
| — | — | — | — | None |

## Follow-Ups

| ID | Status | Started (CT) | Completed (CT) | Summary |
| --- | --- | --- | --- | --- |
| — | — | — | — | None |

## Upcoming Stages

| Stage | Status | Summary |
| --- | --- | --- |
| — | — | None |
