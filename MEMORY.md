# MEMORY — resume pointer (layer A; overwrite-only, keep <= ~50 lines)

## How to resume
- Read `AGENTS.md`, `MEMORY_ARCHITECTURE.md` and `README.md`.
- Work is tracked in task-trees under `docs/tasks/`; follow `COMMIT.md`.
- Durable facts/decisions live in `docs/decisions/`.

## Current state (OVERWRITE this block each update — do not append)
- latest_commit: `EVIDARA-SETUP-0002` — `PROJECT-SETUP.1` scaffold alignment commit.
- active_work_unit: `SD-G0` (frontier leaf `SD-G0.1`)
- next_action: Execute `SD-G0.1`: audit requirement/anchor census and build the single machine-readable requirement register with generated views and CI validation.
- in_flight_uncommitted: none (clean after `EVIDARA-SETUP-0002`).
- blockers: none for `SD-G0.1`; upstream RGX limit/effect/offset gaps and external data rights/owner reviews block only their specific downstream profiles (see `ROADMAP.md` section 4.9).
