# SD-G4: General alternatives, candidate envelopes and noncircular reconciler interface

## Metadata

- Tree ID: `SD-G4`
- Status: `proposed`
- Roadmap lane: `SD-G4 — general alternatives and reconciler interface`
- Created: `2026-12-25`
- Owner: repo-local workflow (role assignments and independent approvers tracked in the G0 register; no person names invented)

## Goal

Deliver versioned tuple-preserving CandidateEnvelope producer interchange with explicit completeness/closure status and independent conformance, plus conditional J-PAIR interop when CONSILIX consumer conformance exists.

## Non-Goals

- No complete enumeration claim from repeated find-first, PGEN ordered choice or uncertified producers.
- No general constraint solver inside EVIDARA core.
- No reciprocal whole-G4 dependency between EVIDARA and CONSILIX.

## Acceptance Criteria

- SD-G4-PRODUCER passes independently against pinned J-DRAFT schemas and reference fixtures without CONSILIX runtime.
- Partial envelopes carry explicit incomplete coverage and never imply uniqueness, universal absence or source entailment.
- Actual J-PAIR runs only after independent producer and consumer adapter conformance, preserving identities, exact values, tuples and statuses.
- Focused validation passes per slice; `scripts/run check` and doctrine gates pass before each commit; broader CI runs before push.

## Task Tree

- ID: `SD-G4`
  Status: `proposed`
  Goal: Deliver versioned tuple-preserving CandidateEnvelope producer interchange with explicit completeness/closure status and independent conformance, plus conditional J-PAIR interop when CONSILIX consumer conformance exists.
  Children: `SD-G4.1`, `SD-G4.2`, `SD-G4.3`, `SD-G4.4`

- ID: `SD-G4.1`
  Status: `pending`
  Goal: Candidate closure, finite provider proofs and F05 capability tracking. Define machine-checkable closure attestations for named finite scopes, domain-complete providers and requested equivalence classes (V15-SD-R03).
  Acceptance: Define machine-checkable closure attestations for named finite scopes, domain-complete providers and requested equivalence classes (V15-SD-R03).; Integrate F05 only when upstream public semantics are delivered and independently qualified; otherwise keep exhaustive profiles blocked while partial producers proceed.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G4.2`
  Status: `pending`
  Goal: Canonical CandidateEnvelope producer codec and crosswalk checker. Implement explicit versioned mapping between native V17-SD-02 records and joint V15-X-02 envelopes (field preservation, documented omissions, joint-only fields, unsupported failure policy).
  Acceptance: Implement explicit versioned mapping between native V17-SD-02 records and joint V15-X-02 envelopes (field preservation, documented omissions, joint-only fields, unsupported failure policy).; Pass independent encode/decode, canonical byte/digest and negative vectors: lost linked tuple, dropped predicate, unverified closure, unknown required field, stale source/model swap and exact-value overflow.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G4.3`
  Status: `pending`
  Goal: Noncircular J-PAIR conformance against CONSILIX consumer adapter. Verify AR-G4-CONSUMER conformance independently before claiming paired interoperability.
  Acceptance: Verify AR-G4-CONSUMER conformance independently before claiming paired interoperability.; Run end-to-end immutable artifact -> envelope -> model digest -> checked decision -> independently rechecked witness/correspondence tests while keeping source semantic support and app admission separate.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G4.4`
  Status: `pending`
  Goal: Alternative-explosion controls, solver-free multirow review and decision intake. Bound candidate/derivation/depth/relation growth and stratify cheap deterministic checks before expensive observations without dropping required evidence.
  Acceptance: Bound candidate/derivation/depth/relation growth and stratify cheap deterministic checks before expensive observations without dropping required evidence.; Implement solver-free review of correlated multirow ambiguities and optional intake/recheck of external solver decisions (V1/V2 evidence) without promoting them to V3 application truth.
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
| 1 | `SD-G4.1` | `pending` | Define machine-checkable closure attestations for named finite scopes, domain-complete providers and requested equivalence classes (V15-SD-R03). |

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
