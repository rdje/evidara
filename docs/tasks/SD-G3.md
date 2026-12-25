# SD-G3: Selective semantic resolution, named comparative evaluation and shadow lanes

## Metadata

- Tree ID: `SD-G3`
- Status: `proposed`
- Roadmap lane: `SD-G3 — selective semantic resolution and evaluation`
- Created: `2026-12-25`
- Owner: repo-local workflow (role assignments and independent approvers tracked in the G0 register; no person names invented)

## Goal

Evaluate deterministic local resolution and, separately, qualified selective observation/suspension under pre-registered matched budgets, with optional SpecForge S1 shadow and separately authorized S2 opt-in.

## Non-Goals

- No SOTA claim without substantive matched external comparison (V15-P-10, V19-P-04).
- No abstain-all win, success-only denominator or threshold edits after holdout access.
- No S2 adoption from S1 shadow, route C discovery or solver/model confidence alone.

## Acceptance Criteria

- SD-G3-D passes on SD-G1-CORE (plus LIMIT-STATUS when RGX-backed) independently of SD-G2.
- SD-G3-E runs only with SD-G2 and applicable qualified LIMIT-STATUS/EFFECT-STATUS; unavailable arms are reported BLOCKED, never as wins.
- Frozen splits, named V17-X-02 arms, paired uncertainty, coverage/risk curves, cost/review metrics and complete failure denominators are published.
- Any SpecForge S1/S2 work is noninterfering at S1 and gated by registered proof/conservation and owner sign-off at S2.
- Focused validation passes per slice; `scripts/run check` and doctrine gates pass before each commit; broader CI runs before push.

## Task Tree

- ID: `SD-G3`
  Status: `proposed`
  Goal: Evaluate deterministic local resolution and, separately, qualified selective observation/suspension under pre-registered matched budgets, with optional SpecForge S1 shadow and separately authorized S2 opt-in.
  Children: `SD-G3.1`, `SD-G3.2`, `SD-G3.3`, `SD-G3.4`, `SD-G3.5`, `SD-G3.6`

- ID: `SD-G3.1`
  Status: `pending`
  Goal: Deterministic local resolver SD-G3-D and risk/ambiguity policy. Implement policy-driven candidate resolution using verified local predicates, explicit ambiguity and abstention states rather than model confidence alone.
  Acceptance: Implement policy-driven candidate resolution using verified local predicates, explicit ambiguity and abstention states rather than model confidence alone.; Preserve competing candidates, rejection reasons, unknown predicates and conditional status when coverage or support is incomplete.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G3.2`
  Status: `pending`
  Goal: Pre-registered named comparison harness and G1/G3 review workflow. Implement named arms (INT-INCUMBENT where applicable, INT-PROC-PLAIN, INT-PROC-RGX, INT-MODEL-VALIDATED, diagnostic INT-MODEL/INT-REGEX-MODEL, INT-EVIDARA-PURE, INT-EVIDARA-BATCH, conditional INT-EVIDARA, and comparable INT-EXTERNAL or documented N/A).
  Acceptance: Implement named arms (INT-INCUMBENT where applicable, INT-PROC-PLAIN, INT-PROC-RGX, INT-MODEL-VALIDATED, diagnostic INT-MODEL/INT-REGEX-MODEL, INT-EVIDARA-PURE, INT-EVIDARA-BATCH, conditional INT-EVIDARA, and comparable INT-EXTERNAL or documented N/A).; Freeze splits, information exposure, model/provider/token budgets and arm digests; log changed information access explicitly rather than attributing it to algorithmic gain.; Build adjudication/review tooling for set-valued/partial/unknown gold, two independent annotators and adjudication records with holdout access log.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G3.3`
  Status: `pending`
  Goal: Selective provider routing and qualified suspension comparison (SD-G3-E). Implement policy-based escalation to read-only providers/models with minimal authorized context, schema-constrained untrusted replies and independent post-validation.
  Acceptance: Implement policy-based escalation to read-only providers/models with minimal authorized context, schema-constrained untrusted replies and independent post-validation.; Run matched INT-EVIDARA-BATCH vs qualified INT-EVIDARA suspension comparisons; narrow or drop effect profile if batch/plain control wins on value/cost.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G3.4`
  Status: `pending`
  Goal: Receipt lane dev/holdout evaluation and anti-specialization audit. Evaluate receipt profile on frozen document-disjoint splits with exact field, row association, arithmetic, coverage/abstention and cost metrics.
  Acceptance: Evaluate receipt profile on frozen document-disjoint splits with exact field, row association, arithmetic, coverage/abstention and cost metrics.; Verify hardware-free core, locale/currency mismatch handling and honest scope limits; record whether receipt lane supports broad two-domain qualification.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G3.5`
  Status: `pending`
  Goal: SpecForge S1 read-only shadow and disposition ledger (conditional SD-SHADOW-ONLY). Run sidecar proposals alongside pinned incumbent APP-INCUMBENT on identical SourceIR captures without canonical mutation.
  Acceptance: Run sidecar proposals alongside pinned incumbent APP-INCUMBENT on identical SourceIR captures without canonical mutation.; Adjudicate discrepancies into missed/wrong evidence, unsupported semantics, domain ambiguity, adapter mismatch or useful proposal; track stage conservation and residual actionability.; Record owner decision on whether measured benefit justifies requesting an S2 seam; S1 completion never implies S2 approval.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G3.6`
  Status: `pending`
  Goal: SpecForge S2 verified opt-in integration (conditional SD-ADOPT-ONLY). Require owner-approved registered SpecForge intake/proof/replay seam, route ADR approval and unchanged canonical authority before implementation.
  Acceptance: Require owner-approved registered SpecForge intake/proof/replay seam, route ADR approval and unchanged canonical authority before implementation.; Implement independently switchable adapter with incumbent fallback, source-to-IntentIR conservation checks, proof/replay compatibility and rollback tests; otherwise remain shadow-only.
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
| 1 | `SD-G3.1` | `pending` | Implement policy-driven candidate resolution using verified local predicates, explicit ambiguity and abstention states rather than model confidence alone. |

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
