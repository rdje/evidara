# MEMORY — resume pointer (layer A; overwrite-only, keep <= ~50 lines)

## How to resume
- Read `AGENTS.md`, `MEMORY_ARCHITECTURE.md` and `README.md`.
- Work is tracked in task-trees under `docs/tasks/`; follow `COMMIT.md`.
- Durable facts/decisions live in `docs/decisions/`; execution status lives in `requirements/register.json`.

## Current state (OVERWRITE this block each update — do not append)
- latest_commit: `EVIDARA-SETUP-0003` — `PROJECT-SETUP.2` README description and ReasonBraid handoff-ignore fix.
- active_work_unit: `SD-G0` (frontier leaf `SD-G0.5`)
- next_action: Execute `SD-G0.5`: write declarative pack, validator and operator plan ADR plus profile prerequisite DAG and budget/correlation rules. Check `rb mailbox inbox` at start of next session.
- in_flight_uncommitted: none (clean after `EVIDARA-SETUP-0003`).
- blockers: none for `SD-G0.5`. PGEN and RGX upstream agents are offline (lack of allowance, maintainer `2026-12-26`); route upstream requests via maintainer, never write upstream repos. Candidate RGX fixes remain unpublished/downstream `NOT_RUN`; F05 and real-data rights remain profile-scoped gates.
