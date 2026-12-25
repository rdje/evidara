# MEMORY — resume pointer (layer A; overwrite-only)

> Answers ONE question: **what is next?** Nothing else belongs in it — see
> `MEMORY_ARCHITECTURE.md` §6. If this file grows, something is being written into it
> that belongs in another layer.

## Current state (OVERWRITE this block each update — do not append)

- next_action: replace `ROADMAP.md`; create your first task-tree (`cp docs/tasks/TEMPLATE.md docs/tasks/<TREE-ID>.md`) and register it in `docs/TASK_TREE.md`.
- active_work_unit: `BOOTSTRAP` (its only leaf is done) — seed your first real tree from `ROADMAP.md`.
- latest_commit: `EVIDARA-BOOTSTRAP-0001` — the bootstrap commit (make it with the command bootstrap printed).
- in_flight_uncommitted: none.
- blockers: none.
