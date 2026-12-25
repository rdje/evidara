# Decision & Fact Records — Index (memory layer C)

Durable, cross-cutting facts and decisions live here, one record per file (ADR-style). Every
record must be listed below (the MEMORY-ARCH doctrine check enforces it). New record: copy
`TEMPLATE.md` → `<type>_<short-kebab-slug>.md`, fill it in, and add its row.

| Record | Type | One-line hook |
| --- | --- | --- |
| [Roadmap authority, version naming and gate task trees](decision_roadmap_authority_and_task_trees.md) | `decision` | Product roadmap v1.7 aligned to portfolio v1.9 governs; six SD-G* trees plus PROJECT-SETUP execute it without claiming NOT_RUN evidence. |
| [Upstream pin selection, rights boundaries and MSRV policy](decision_upstream_pins_and_integration_boundaries.md) | `decision` | Public full commits govern pins; PGEN gitlink licence mismatch and SpecForge unlicensed code block reuse/distribution; upstream crates need Rust >= 1.95. |
