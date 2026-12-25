# SD-G5: Profile-scoped production qualification, packaging and release evidence

## Metadata

- Tree ID: `SD-G5`
- Status: `proposed`
- Roadmap lane: `SD-G5 — production-grade domain release`
- Created: `2026-12-25`
- Owner: repo-local workflow (role assignments and independent approvers tracked in the G0 register; no person names invented)

## Goal

Qualify and release only explicitly named EVIDARA profiles with closed subcriterion DAGs, reproducible artifacts, rights/security/operational hardening, human review and rollback evidence.

## Non-Goals

- No universal document accuracy, general SOTA or production adoption claim by implication.
- No release depending on unpublished/unreproducible upstream branches (V18-SD-03).
- No unresolved applicable Q0/Q1 defect or unapproved N/A criterion in a claimed profile.

## Acceptance Criteria

- Release manifest lists exact supported features/targets/pins, claims and nonclaims, blocked/disabled capabilities and prerequisite DAG closure (V15-P-06, V16-P-A).
- Applicable G5 subcriteria pass independently for each released profile; SD-G5-RECEIPT and SD-G5-SPECFORGE close only on their own evidence and owner approvals.
- Reproducible public-pin build, SBOM/notices/checksums, rollback, incident/fallback and security/privacy checks pass with independent review signoff.
- Focused validation passes per slice; `scripts/run check` and doctrine gates pass before each commit; broader CI runs before push.

## Task Tree

- ID: `SD-G5`
  Status: `proposed`
  Goal: Qualify and release only explicitly named EVIDARA profiles with closed subcriterion DAGs, reproducible artifacts, rights/security/operational hardening, human review and rollback evidence.
  Children: `SD-G5.1`, `SD-G5.2`, `SD-G5.3`, `SD-G5.4`, `SD-G5.5`

- ID: `SD-G5.1`
  Status: `pending`
  Goal: Release-profile manifests, severity audit and prerequisite DAG closure gate. Generate per-profile release manifests from the authoritative requirement register and verify DAG closure, N/A maintainer review, disabled feature honesty and no silent downgrade.
  Acceptance: Generate per-profile release manifests from the authoritative requirement register and verify DAG closure, N/A maintainer review, disabled feature honesty and no silent downgrade.; Audit open defects and classify Q0/Q1/Q2 with independent verification; block release on any applicable unresolved Q0/Q1.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G5.2`
  Status: `pending`
  Goal: Reproducible packaging, SBOM, licensing/rights and artifact provenance. Pin full public upstream revisions and dependency lock; verify clean independent builds across advertised targets/features and pure core builds without adapters.
  Acceptance: Pin full public upstream revisions and dependency lock; verify clean independent builds across advertised targets/features and pure core builds without adapters.; Produce SBOM, third-party notices, checksums and documented install/upgrade/rollback procedure; clear dataset/model/code redistribution rights.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G5.3`
  Status: `pending`
  Goal: Operational limits, containment, recovery and compatibility matrix. Enforce and measure input/queue/evidence/memory/time budgets across worst supported envelopes including serialization and concurrent sessions (V15-P-08, V16-P-C).
  Acceptance: Enforce and measure input/queue/evidence/memory/time budgets across worst supported envelopes including serialization and concurrent sessions (V15-P-08, V16-P-C).; Test idempotent restart/recovery, malformed provider storms, crash consistency, stale artifact rejection, mixed compatible version matrices and explicit incompatible rejection/migration lineage.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G5.4`
  Status: `pending`
  Goal: Production review queue, audit export, privacy and rollback drills. Harden human review with authorization, keyboard-accessible/inspectable evidence views where applicable, immutable versioned decisions, stale-review invalidation and clarification loops with no-progress termination.
  Acceptance: Harden human review with authorization, keyboard-accessible/inspectable evidence views where applicable, immutable versioned decisions, stale-review invalidation and clarification loops with no-progress termination.; Verify redacted telemetry separates content from operational metrics and test rollback to incumbent/reference paths without rewriting decision history.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G5.5`
  Status: `pending`
  Goal: Independent release evidence package and comparative claim signoff. Assemble replayable benchmark/qualification outputs, raw metrics, hardware/compiler/dataset pins, failure/censored denominators and external comparator scope (or measured local differentiation without SOTA wording).
  Acceptance: Assemble replayable benchmark/qualification outputs, raw metrics, hardware/compiler/dataset pins, failure/censored denominators and external comparator scope (or measured local differentiation without SOTA wording).; Obtain independent reviewer and owner release approval per profile; for SpecForge S3 obtain separate SpecForge owner signoff per adopted path.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

## Current Frontier

| Order | Leaf | Status | Why next |
| --- | --- | --- | --- |
| 1 | `SD-G5.1` | `pending` | Generate per-profile release manifests from the authoritative requirement register and verify DAG closure, N/A maintainer review, disabled feature honesty and no silent downgrade. |

## Decisions

- `2026-12-25`: Tree seeded from roadmap product v1.7 (aligned to portfolio v1.9). Subcriteria close independently; `N/A` requires a recorded reason and owner review, never an implied pass.

## Open Questions

- Concrete person/team reviewers, external dataset authorization and upstream maintainer responses are assigned or obtained during SD-G0; none are invented here.

## Blockers

- See `ROADMAP.md` section 4.9 and the G0 dependency ledger for upstream LIMIT-STATUS, EFFECT-STATUS, continuation and F05 prerequisites. Unaffected neutral work proceeds.

## Verification Log

| Date | Leaf | Checks | Result |
| --- | --- | --- | --- |
| `2026-12-25` | tree setup | seeded from roadmap | PLANNED / NOT_RUN |

## Commit Log

| Leaf | Commit subject or reference | Notes |
| --- | --- | --- |
| — | tree seeded in roadmap adoption commit | documentation-only |

## Changelog

- `2026-12-25`: Created task tree from `ROADMAP.md` (product v1.7, portfolio alignment v1.9).
