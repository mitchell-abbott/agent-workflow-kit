# Findings & Sweep Log

Tracks active branch progress, review rounds, kept findings, and follow-ups for `stewardkit`. Exempt from reviewer findings (`bar.exempt_review_files`). Never delete dropped findings or follow-ups—mark them `Dropped` with the reason. All timestamps are in US Central Time (`CT`, 12-hour clock).

## Current Branch Overview

| Branch | Started (CT) | Status | Next Gate |
| --- | --- | --- | --- |
| `release/v0.2.0` | Dec 5, 2026, 1:23 AM CT | Sweep Clean | Push, PR, CI, & v0.2.0 tag |

## Active Branch Steps & Kept Findings

- **Round 1 Checkpoint (`0bbb6c3`, Dec 5, 2026, 1:29 AM CT):** Frozen release review and independent triage returned 2 Kept Bar #4 findings in `SECURITY.md`.
- **Round 2 Fresh Re-Review (`51823c9`, Dec 5, 2026, 1:32 AM CT):** Fresh read-only re-review verified `F1` and `F2` resolved and cleared with **0 new findings** and **0 nits**.

| ID | Triage | Bar | Status | Summary |
| --- | --- | --- | --- | --- |
| `F1` | `Keep` | #4 | `Verified (Round 2)` | `SECURITY.md:5-7` Supported Versions table still listed only `0.1.x` instead of `0.2.x` / `< 0.2.0`. |
| `F2` | `Keep` | #4 | `Verified (Round 2)` | `SECURITY.md:23` still referenced the removed hardcoded `.env.example`/`.env.sample`/`.env.template` exemption instead of ordered `!` negation `"!.env.example"` in `DEFAULT_BLOCKED_STAGED_GLOBS`. |

## Completed Branches

| Branch | Started (CT) | Merged (CT) | Merge Commit | Summary |
| --- | --- | --- | --- | --- |
| `feat/blocked-staged-globs-negation` | Dec 5, 2026, 12:43 AM CT | Dec 5, 2026, 1:20 AM CT | `d811ab1` | Added segment-aware gitignore-style `!` negation allowlist support in `git.blocked_staged_globs` and default `"!.env.example"`; cleared 3 review rounds (`F1`–`F5` resolved, 0 findings on Round 3). |

## Follow-Ups

| ID | Status | Started (CT) | Completed (CT) | Summary |
| --- | --- | --- | --- | --- |
| — | — | — | — | None |

## Upcoming Stages

| Stage | Status | Summary |
| --- | --- | --- |
| — | — | None |
