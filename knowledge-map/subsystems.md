<!-- knowledge-map/subsystems.md — the ONE hand-curated input to the derived Knowledge Map.
     Edit this to give a fast orientation to the project's key subsystems / entry points.
     gen_knowledge_map.sh embeds this section verbatim; the task-tree and decision sections
     are generated automatically. -->

- `crates/app/` — Rust workspace member (`evidara` binary); currently the bootstrap starter placeholder until `SD-G1.1` replaces it.
- `ROADMAP.md` — controlling product v1.7 design and planned requirement ledger (portfolio v1.9 alignment); `PLANNED / NOT_RUN` baseline.
- `docs/tasks/` — gate task trees (`PROJECT-SETUP`, `SD-G0`..`SD-G5`) owning governed slices and evidence.
- `docs/book/src/` — mdBook user guide describing mission, boundaries, profile DAG and implemented-vs-planned status.
- `docs/decisions/` — durable layer-C decisions, indexed in `docs/decisions/INDEX.md`.
- `requirements/register.json` + `scripts/requirements_register.py` — single execution/evidence metadata store and deterministic generator/validator for traceability, phase work lists, profile DAG and release checklists.
- `upstream-contract.md` + `upstream/pins.json` — read-only upstream public pin, bootstrap, licence and toolchain contract; validated by `scripts/check_upstream_pins.py`.
- `upstream/issues/ledger.json` + `upstream-reports/` — upstream dependency evidence ledger and verbatim 36-file adopted RGX report bundle (`scripts/check_issue_ledger.py` verifies hashes and statuses).
- `conformance/codec/` — G0 independent reference codec (`EVD-CJ1`), record schemas and pinned golden/negative vectors verified by `reference_codec.py`.
- `conformance/pack/` — G0 `EVD-PLAN-1` declarative pack AST/profile matrix, reference compiler/typechecker and plan vectors verified by `reference_pack.py`.
