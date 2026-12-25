# MEMORY — resume pointer (layer A; overwrite-only, keep <= ~50 lines)

## How to resume
- Read `AGENTS.md`, `MEMORY_ARCHITECTURE.md` and `README.md`.
- Work is tracked in task-trees under `docs/tasks/`; follow `COMMIT.md`.
- Durable facts/decisions live in `docs/decisions/`; execution status lives in `requirements/register.json`.

## Current state (OVERWRITE this block each update — do not append)
- latest_commit: `EVIDARA-G0-0003` — `SD-G0.3` upstream issue/capability evidence ledger and original archive adoption.
- active_work_unit: `SD-G0` (frontier leaf `SD-G0.4`)
- next_action: Execute `SD-G0.4`: write canonical exact codec and V17-SD-02 logical proposal contract ADR plus an independent small reference codec script and golden vectors.
- in_flight_uncommitted: none (clean after `EVIDARA-G0-0003`).
- blockers: none for `SD-G0.4`. Public release of candidate RGX fixes awaits maintainer's public push cadence/choice; F05 and effect/limit production claims remain gated and downstream `NOT_RUN`.
