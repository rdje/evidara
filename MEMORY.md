# MEMORY — resume pointer (layer A; overwrite-only, keep <= ~50 lines)

## How to resume
- Read `AGENTS.md`, `MEMORY_ARCHITECTURE.md` and `README.md`.
- Work is tracked in task-trees under `docs/tasks/`; follow `COMMIT.md`.
- Durable facts/decisions live in `docs/decisions/`.

## Current state (OVERWRITE this block each update — do not append)
- latest_commit: `EVIDARA-BOOTSTRAP-0001` — latest governed bootstrap commit (this roadmap/tree adoption is documentation-only).
- active_work_unit: `PROJECT-SETUP` (frontier leaf `PROJECT-SETUP.1`)
- next_action: Execute `PROJECT-SETUP.1` to align Cargo.lock, README, mdBook intro, swap ignores and artifact cleanup record, then switch cleanly to `SD-G0.1`.
- in_flight_uncommitted: none after the roadmap/task-tree adoption commit.
- blockers: none for `PROJECT-SETUP.1` or `SD-G0.1`; upstream RGX limit/effect/offset gaps and unverified external data rights block only their specific downstream profiles (see `ROADMAP.md` section 4.9).
