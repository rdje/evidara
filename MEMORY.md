# MEMORY — resume pointer (layer A; overwrite-only, keep <= ~50 lines)

## How to resume
- Read `AGENTS.md`, `MEMORY_ARCHITECTURE.md` and `README.md`.
- Work is tracked in task-trees under `docs/tasks/`; follow `COMMIT.md`.
- Durable facts/decisions live in `docs/decisions/`; execution status lives in `requirements/register.json`.

## Current state (OVERWRITE this block each update — do not append)
- latest_commit: `EVIDARA-G0-0005` — `SD-G0.5` EVD-PLAN-1 pack AST ADR and reference typechecker.
- active_work_unit: `SD-G0` (frontier leaf `SD-G0.6`)
- next_action: Execute `SD-G0.6`: write benign threat model, privacy/retention/redaction rules and pre-registered development evaluation protocol, including SpecForge route B/C owner-decision notes from `docs/decisions/reference_specforge_public_seams_and_headroom.md`. Check `rb mailbox inbox` first if mail wait has not delivered.
- in_flight_uncommitted: none (clean after `EVIDARA-G0-0005`).
- blockers: none for `SD-G0.6`. PGEN and RGX agents remain offline (allowance); SpecForge external-artifact intake licence ruling pending with SpecForge owner; candidate RGX fixes remain unpublished and downstream `NOT_RUN`.
