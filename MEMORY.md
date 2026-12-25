# MEMORY — resume pointer (layer A; overwrite-only, keep <= ~50 lines)

## How to resume
- Read `AGENTS.md`, `MEMORY_ARCHITECTURE.md` and `README.md`.
- Work is tracked in task-trees under `docs/tasks/`; follow `COMMIT.md`.
- Durable facts/decisions live in `docs/decisions/`; execution status lives in `requirements/register.json`.

## Current state (OVERWRITE this block each update — do not append)
- latest_commit: `EVIDARA-G0-0002` — `SD-G0.2` pinned upstream contract, rights and MSRV baseline.
- active_work_unit: `SD-G0` (frontier leaf `SD-G0.3`)
- next_action: Execute `SD-G0.3`: build the upstream issue/evidence ledger for RGX-001..010, RGX-REQ-START, F05 and the PGEN gitlink licence mismatch; send authorized tracking follow-ups without duplicate filings.
- in_flight_uncommitted: none (clean after `EVIDARA-G0-0002`).
- blockers: external upstream maintainer replies cannot be fabricated (missing replies recorded explicitly as pending/unverified); PGEN gitlink licence mismatch, SpecForge no-licence code reuse and Rust 1.95 MSRV block only their affected profiles.
