# MEMORY — resume pointer (layer A; overwrite-only, keep <= ~50 lines)

## How to resume
- Read `AGENTS.md`, `MEMORY_ARCHITECTURE.md` and `README.md`.
- Work is tracked in task-trees under `docs/tasks/`; follow `COMMIT.md`.
- Durable facts/decisions live in `docs/decisions/`; execution status lives in `requirements/register.json` (`scripts/requirements_register.py check`).

## Current state (OVERWRITE this block each update — do not append)
- latest_commit: `EVIDARA-G0-0001` — `SD-G0.1` machine-readable requirement register and generated views.
- active_work_unit: `SD-G0` (frontier leaf `SD-G0.2`)
- next_action: Execute `SD-G0.2`: create `upstream-contract.md` and `architecture.md` skeletons with pinned full upstream hashes, public interfaces and licence/rights baseline.
- in_flight_uncommitted: none (clean after `EVIDARA-G0-0001`).
- blockers: none for `SD-G0.2` (sibling upstream checkouts and public git metadata are read-only); concrete named person owner/reviewer assignment and external maintainer responses remain open G0 obligations for later leaves.
