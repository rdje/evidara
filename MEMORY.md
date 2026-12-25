# MEMORY — resume pointer (layer A; overwrite-only, keep <= ~50 lines)

## How to resume
- Read `AGENTS.md`, `MEMORY_ARCHITECTURE.md` and `README.md`.
- Work is tracked in task-trees under `docs/tasks/`; follow `COMMIT.md`.
- Durable facts/decisions live in `docs/decisions/`; execution status lives in `requirements/register.json`.

## Current state (OVERWRITE this block each update — do not append)
- latest_commit: `EVIDARA-G0-0004` — `SD-G0.4` canonical exact codec EVD-CJ1 ADR and pinned vectors (also records ReasonBraid peer `evidara` onboarding).
- active_work_unit: `SD-G0` (frontier leaf `SD-G0.5`)
- next_action: Execute `SD-G0.5`: write declarative pack, validator and operator plan ADR plus profile prerequisite DAG and budget/correlation rules. Check `rb mailbox inbox` at start of next session.
- in_flight_uncommitted: none (clean after `EVIDARA-G0-0004`).
- blockers: none for `SD-G0.5`. Candidate RGX checked-search/suspension fixes remain unpublished on public main and downstream `NOT_RUN`; F05 and real-data rights remain profile-scoped gates.
