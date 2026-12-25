# Requirement and evidence register (`V19-P-01`, `V17-SD-09`)

`requirements/register.json` is the **single editable execution/evidence metadata store** for
EVIDARA. `ROADMAP.md` remains the normative design authority (standalone product **v1.7**,
aligned to consolidated portfolio **v1.9**). There are never two independent editable status
sources.

## What the validator enforces

`python3 scripts/requirements_register.py check` (also run by `scripts/run check`, which CI
executes in `.github/workflows/rust.yml`) checks:

- `roadmap.sha256` matches current `ROADMAP.md`; each of the 78 requirements and 6 gate IDs
  resolves **exactly once** inside its recorded section heading via a typed locator
  (`table_row` for `SD-01..14`, `bold_paragraph` for `V*` contracts, `heading` for gate headings)
  and hashes the extracted definition block (`text_sha256`). Section scoping avoids matching
  cross-reference rows in section 4.8.1 or Appendix A.
- The set of register requirement IDs equals the 78 IDs in `ROADMAP.md` section 4.8.1, and each
  requirement's `ledger` design fields (`profile_label`, `plan_stage`, `implement_verify_stage`,
  `release_stage`, `oracle`, `accountable_role`) equal columns 1–7 of that table verbatim.
  Column 8 of 4.8.1 is a static design-time label (`PLANNED / NOT_RUN`); live execution status
  is read from the generated traceability view and the register.
- Unique requirement, profile, subcriterion and gate IDs; unique `test_id`; non-empty `phases`
  for exactly `PLAN`, `IMPLEMENT`, `VERIFY`, `RELEASE`; overall `subcriteria` equals the union
  of phase subcriteria; every referenced profile, subcriterion and task-tree leaf exists.
- Acyclic prerequisite graphs over both requirement `requires` edges and subcriterion hard
  `requires` plus conditional/`requires_any_of` edges. Subcriterion edges carry the roadmap's
  gate prerequisite DAG; requirement `requires` is reserved for explicit cross-requirement
  dependencies (none are invented at seed time).
- `lineage` holds the 18 Appendix A source artifacts with 64-hex SHA-256 values (hashes
  transcribed from the roadmap are lineage claims, not fresh verification of unavailable files).

## Outcome, closure and `N/A` rules

`actual.status` is one of `NOT_RUN`, `BLOCKED`, `FAILED`, `PASSED`, `N/A`:

- `NOT_RUN`: `evidence` must be empty and `digest` null. All 78 seeded rows start here.
- `PASSED` (closure): rejected unless `evidence` is non-empty, `digest` is a 64-hex digest,
  `artifact_configuration.status` is `PINNED` with a `pin` identity, `disposition` is an actual
  terminal disposition (not `PLANNED`/`NOT_RUN`), and **both** `concrete_owner_assigned` and
  `independent_reviewer_assigned` are true. At G0 seed, owner/reviewer fields name roadmap
  **roles** and both assignment flags are `false` — no person names are invented. Assigning
  concrete people and independent reviewers is a required G0 governance action before any
  `PASSED` row can be recorded.
- `BLOCKED` / `FAILED`: require non-empty evidence or notes explaining the condition; never
  coerced to rejection or absence.
- `N/A`: requires `na_review` with non-empty `reason`, maintainer/owner `approver` and durable
  `record` path. `N/A` is a reviewed non-claim, never a pass (`V16-P-A`).

## Generated views (never edit by hand)

- `requirements/traceability.md` — two-way requirement/profile/subcriterion/task-leaf/test/oracle/status matrix and status totals.
- `requirements/views/phase-worklists.md` — work items grouped by `PLAN`, `IMPLEMENT`, `VERIFY`, `RELEASE`.
- `requirements/views/profile-dag.md` — profile prerequisite subcriteria, capability prerequisites, subcriterion edges and deterministic hard-edge topological order.
- `requirements/views/release-checklists.md` — per-profile release obligations, current status and nonclaims.

The initial `profiles` arrays on requirements are a **conservative G0 superset** derived from
the 4.8.1 profile labels so no unreviewed exclusion narrows scope. Narrowing an applicability
entry or marking `N/A` is a reviewed change with rationale.

## Commands

```bash
python3 scripts/requirements_register.py check      # validate register + anchors + DAGs + exact views
python3 scripts/requirements_register.py generate   # regenerate views (refuses invalid register)
python3 scripts/requirements_register.py sync       # after an intentional ROADMAP.md text edit: refresh hashes + views
python3 scripts/requirements_register.py self-test  # run negative-control and order-independence tests
```

`sync` refreshes roadmap and anchored-block hashes and rewrites views, but **never copies
4.8.1 ledger columns into `ledger`**: changing columns 1–7 in the roadmap still requires
editing the corresponding register fields explicitly in the same reviewed commit. Reordering
arrays in the JSON produces identical generated views (order-independent).
