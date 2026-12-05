# Findings & Sweep Log

Tracks active branch progress, review rounds, kept findings, and follow-ups for `stewardkit`. Exempt from reviewer findings (`bar.exempt_review_files`). Never delete dropped findings or follow-ups—mark them `Dropped` with the reason. All timestamps are in US Central Time (`CT`, 12-hour clock).

## Current Branch Overview

| Branch | Started (CT) | Status | Next Gate |
| --- | --- | --- | --- |
| `feat/blocked-staged-globs-negation` | Dec 5, 2026, 12:43 AM CT | Round 1 Fixes | Round 2 fresh re-review |

## Active Branch Steps & Kept Findings

- **Round 1 Checkpoint (`03f8100`, Dec 5, 2026, 12:58 AM CT):** Frozen diff-scoped review and independent triage returned 3 Kept findings (plus 1 non-blocking style nit logged in `docs/nits/style.md`).

| ID | Triage | Bar | Status | Summary |
| --- | --- | --- | --- | --- |
| `F1` | `Keep` | #1, #2, #3 | `Fixed (Round 1)` | `fnmatch.fnmatchcase` allowed `*`/`?`/`[...]` to cross `/` in `matches_blocked_staged_glob`, letting root-anchored and path-scoped single-`*` negations unblock nested secrets and causing false positives on directory names matching `.env.*`. |
| `F2` | `Keep` | #1, #3 | `Fixed (Round 1)` | Asymmetric leading `./` and `/` normalization between paths and patterns in `matches_blocked_staged_glob` caused `./.env`, `!./.env.example`, and `/./.env` to miss matches. |
| `F3` | `Keep` | #1 | `Fixed (Round 1)` | Anchor-only and dot-only empty patterns (`"!/"`, `"!./"`, `"/"`, `"."`, etc.) bypassed `GitConfig.__post_init__` validation and silently no-oped. |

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
