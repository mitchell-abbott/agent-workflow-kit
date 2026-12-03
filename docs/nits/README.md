# Categorized Nits

Items outside **The Bar** are **not** findings and are never fixed or built for by default.
This folder (`[workflow_kit.docs].nits_dir` in `.workflow-kit.toml`) is exempt from review sweeps via `[workflow_kit.bar].exempt_review_files`, never blocks merges, and is cleaned up strictly on the owner's schedule.

## Categories

Keep one Markdown file per category in this folder (never one giant `nits.md`), for example:

- `style.md` — formatting, naming, and stylistic nits
- `wording.md` — prose, comments, and phrasing polish
- `coverage.md` — non-bug edge-case test ideas
- `refactor.md` — optional structural cleanups
- `dx.md` — developer ergonomics and local workflow conveniences

## Entry Format

| Status | Location | Note |
| --- | --- | --- |
| `Open` | `path/to/file` | Concise description (respect `[workflow_kit.bar].no_test_figures_in_docs`) |

Allowed statuses: `Open`, `Done`, `Wontfix`.
