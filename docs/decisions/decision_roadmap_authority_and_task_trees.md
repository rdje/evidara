# Roadmap authority, version naming and gate task trees

- **Type:** `decision`
- **Date:** `2026-12-25`
- **Status:** `active`
- **Owner / source:** Maintainer drop-in `ROADMAP.md` and project bootstrap continuation

## The fact / decision

`ROADMAP.md` is the controlling product roadmap: standalone EVIDARA product **v1.7**, aligned to consolidated portfolio roadmap **v1.9**. Its `V15`–`V19` prefixes name originating portfolio contract versions, not product release versions. Execution is decomposed into six dependency/evidence-gated trees (`SD-G0` through `SD-G5`) plus `PROJECT-SETUP`, indexed in `docs/TASK_TREE.md`, while `ROADMAP.md` remains the design authority.

## Why

The bootstrap pointer told the next session to replace placeholder `ROADMAP.md` and seed real task trees. The supplied document combines the current project chapter with retained historical lineage in Appendix A; section 4.8.1 and sections 0.1–0.3 control current acceptance, and all planned rows are `PLANNED / NOT_RUN` until independently evidenced.

## How to apply

- Plan work in the matching `SD-G*` tree leaf and cite stable requirement/subcriterion IDs; never create a second mutable status authority beside the G0 machine-readable register once `SD-G0.1` lands (`V19-P-01`).
- Close narrow profiles on their own subcriterion DAGs; keep optional effect, complete-enumeration, interop and SpecForge adoption gates separate (`V16-P-A`, `V17-SD-03`).
- Treat SpecForge, CONSILIX, RGX and PGEN repositories as strictly read-only, and never activate deferred D-series projects.
- Distinguish product v1.7, portfolio v1.9 and `V15`–`V19` contract IDs in docs and machine output.
