# SD-G2: Engine integration, typed effects, continuation lifecycle and effect safety

## Metadata

- Tree ID: `SD-G2`
- Status: `proposed`
- Roadmap lane: `SD-G2 — engine integration and effect safety`
- Created: `2026-12-25`
- Owner: repo-local workflow (role assignments and independent approvers tracked in the G0 register; no person names invented)

## Goal

Qualify typed read-only observation and continuation behavior for explicitly selected placements on pinned RGX public interfaces, with branch isolation, truthful status, bounded cancellation and logical journal replay.

## Non-Goals

- No speculative external writes or irreversible branch side effects.
- No arbitrary-position suspension by slicing input or relabelling offsets.
- No blanket enablement of lookaround, subroutine or quantified-group callbacks on unqualified pins.

## Acceptance Criteria

- Applicable LIMIT-STATUS and EFFECT-STATUS subcontracts independently verified on pinned reproducible artifacts (V17-P-02).
- Compile-time placement matrix rejects unsupported/unqualified suspension and callback placements.
- Stale, duplicate, out-of-order, wrong-session and wrong-pattern continuations/replies are rejected without authority transfer; cumulative budgets survive resume.
- Replay reproduces logical outcomes from recorded authorized observations without re-invoking external providers.
- Focused validation passes per slice; `scripts/run check` and doctrine gates pass before each commit; broader CI runs before push.

## Task Tree

- ID: `SD-G2`
  Status: `proposed`
  Goal: Qualify typed read-only observation and continuation behavior for explicitly selected placements on pinned RGX public interfaces, with branch isolation, truthful status, bounded cancellation and logical journal replay.
  Children: `SD-G2.1`, `SD-G2.2`, `SD-G2.3`, `SD-G2.4`, `SD-G2.5`

- ID: `SD-G2.1`
  Status: `pending`
  Goal: Effect placement and public RGX capability matrix. Audit public RGX effect/suspension/callback APIs and pin exact revisions, features and backends; map RGX-001..004, 007..010 applicability per placement and target.
  Acceptance: Audit public RGX effect/suspension/callback APIs and pin exact revisions, features and backends; map RGX-001..004, 007..010 applicability per placement and target.; Implement pack-compile capability negotiation and explicit unsupported errors for unqualified placements (including lookaround/subroutine/quantified group restrictions where unqualified).
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G2.2`
  Status: `pending`
  Goal: Typed observation protocol, branch-local values and provider outcome algebra. Implement host request envelope (request/session/branch IDs, typed input, capability, rule, budget, purpose, context policy digest) and typed reply statuses (value, genuine domain reject, pending, unavailable, malformed, limit, cancelled, fault).
  Acceptance: Implement host request envelope (request/session/branch IDs, typed input, capability, rule, budget, purpose, context policy digest) and typed reply statuses (value, genuine domain reject, pending, unavailable, malformed, limit, cancelled, fault).; Ensure provider faults, malformed replies, limits and cancellation never become semantic rejection or branch success (RGX-008, V15-SD-R02); test branch rollback and repeated callback isolation.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G2.3`
  Status: `pending`
  Goal: Continuation identity, context binding and offset-preserving suspend/resume. Bind continuation tokens to compiled pattern digest, original full input/view identity, started offset/context, profile/session/branch/context/policy revisions and expiry without VM serialization assumptions.
  Acceptance: Bind continuation tokens to compiled pattern digest, original full input/view identity, started offset/context, profile/session/branch/context/policy revisions and expiry without VM serialization assumptions.; Enforce adapter-level continuation ownership checks (RGX-004) and cumulative budget accounting across resume (RGX-009); reject consumed/stale/cancelled tokens and clean up deterministically.; Qualify RGX-REQ-START or restrict supported operations to whole-input/qualified-position semantics with explicit nonclaims; never treat a sliced string as original document context.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G2.4`
  Status: `pending`
  Goal: Bounded provider runtime, cancellation drain and recorded-observation journal. Implement bounded concurrency/outstanding-observation queues, coalescing only for identical authorized pure read keys, explicit consent/policy and redaction.
  Acceptance: Implement bounded concurrency/outstanding-observation queues, coalescing only for identical authorized pure read keys, explicit consent/policy and redaction.; Implement cooperative cancellation request/acknowledgement/drain/finalization and physical containment for non-cooperative providers (disable or isolate untrusted callbacks per V19-P-03).; Implement versioned observation journal and logical replay distinguishing full rerun, recorded replay, trace navigation and unavailable replay (SD-06, V15-SD-R04, V15-P-09).
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G2.5`
  Status: `pending`
  Goal: Conservative prefilter proof checks and SD-G2 profile integration audit. Test structural-only prefilter candidate preservation against direct reference on exhaustive toy domains and documented contexts; disable prefilter automatically on any mismatch.
  Acceptance: Test structural-only prefilter candidate preservation against direct reference on exhaustive toy domains and documented contexts; disable prefilter automatically on any mismatch.; Run fault-injection and lifecycle matrix across supported debug/release/target configurations and close applicable SD-G2 subcriteria in the requirement register.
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
| 1 | `SD-G2.1` | `pending` | Audit public RGX effect/suspension/callback APIs and pin exact revisions, features and backends; map RGX-001..004, 007..010 applicability per placement and target. |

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
