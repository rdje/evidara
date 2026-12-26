# Decision & Fact Records — Index (memory layer C)

Durable, cross-cutting facts and decisions live here, one record per file (ADR-style). Every
record must be listed below (the MEMORY-ARCH doctrine check enforces it). New record: copy
`TEMPLATE.md` → `<type>_<short-kebab-slug>.md`, fill it in, and add its row.

| Record | Type | One-line hook |
| --- | --- | --- |
| [Roadmap authority, version naming and gate task trees](decision_roadmap_authority_and_task_trees.md) | `decision` | Product roadmap v1.7 aligned to portfolio v1.9 governs; six SD-G* trees plus PROJECT-SETUP execute it without claiming NOT_RUN evidence. |
| [Upstream pin selection, rights boundaries and MSRV policy](decision_upstream_pins_and_integration_boundaries.md) | `decision` | Public full commits govern pins; PGEN gitlink licence mismatch and SpecForge unlicensed code block reuse/distribution; upstream crates need Rust >= 1.95. |
| [ADR — Canonical exact codec EVD-CJ1 and V17-SD-02 proposal contract](decision_canonical_codec_and_proposal_contract.md) | `decision` | Strict tagged UTF-8 JSON with exact string numbers, domain IDs, source precision and outcome×coverage×claims rules; pinned vectors. |
| [ReasonBraid peer enrollment for EVIDARA](fact_reasonbraid_peer_enrollment.md) | `reference` | Peer name `evidara` enrolled on maintainer local server; ignored `.reasonbraid-cli/` state; never re-join old links. |
| [Filed report — bedrock bootstrap/template defects](report_bedrock_template_bootstrap_defects.md) | `reference` | Accepted by bedrock-ttys018 as planned leaves .4.8.1/.4.8.2/.4.4.6; fixes paused pending maintainer resume and not yet pushed. |
| [Upstream PGEN and RGX agent availability](fact_upstream_agents_offline_allowance.md) | `reference` | Offline due to lack of allowance (maintainer statement 2026-12-26); read-only stays absolute, route via maintainer, pure EVIDARA G0 work continues. |
| [SpecForge public seams, licence boundary and headroom provenance](reference_specforge_public_seams_and_headroom.md) | `reference` | Pinned d43063d8 schema 3 docs, --dry-run JSON markers, 40/0/0 gold-subset verified vs 2,793 historical and local-only census figures; owner intake licence pending. |
| [ADR — Declarative pack AST, operator plan EVD-PLAN-1 and profile DAG](decision_pack_ast_operator_plan.md) | `decision` | Closed 10-operator AST, pure validator registry, capability/profile gating and charge-before-append budgets; subcriterion DAG single-sourced in register. |
