# Ergonomics Nits

Optional developer-ergonomics and local workflow conveniences outside **The Bar** (sweep-exempt; addressed strictly on the owner's schedule).

| Status | Location | Note |
| --- | --- | --- |
| `Open` | `src/workflow_kit/config.py` | Global Mode `external_state_dir` hashes the resolved invocation directory rather than the enclosing git repository root when run from a nested uninitialized subdirectory (currently pinned by design in `find_repo_root` so non-initialized subdirs stay at `start_dir`); revisit if monorepo Global Mode users prefer one shared external state directory per git repo (logged Dec 2, 2026, 6:22 PM CT). |
