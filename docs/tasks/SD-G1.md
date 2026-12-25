# SD-G1: Deterministic reproducible extractor, exact core and reference

## Metadata

- Tree ID: `SD-G1`
- Status: `proposed`
- Roadmap lane: `SD-G1 — deterministic reproducible extractor and reference`
- Created: `2026-12-25`
- Owner: repo-local workflow (role assignments and independent approvers tracked in the G0 register; no person names invented)

## Goal

Deliver the neutral deterministic core, canonical codec, declarative pack compiler/executor, local validators, reference oracle and read-only CLI/review surface, with separately qualified actual pure RGX and domain packs where prerequisites pass.

## Non-Goals

- No effectful or suspension profile without SD-G2 and qualified LIMIT-STATUS/EFFECT-STATUS.
- No production substitution of an independent reference matcher for RGX; RGX remains the primary pattern engine.
- No canonical SpecForge EvidenceIR/proof creation and no exhaustive enumeration claim without closure.

## Acceptance Criteria

- Core-only build and tests pass without packs, SpecForge, network/model providers, RGX or receipt dependencies (SD-09, V15-P-07).
- Native model and canonical wire encoding roundtrip with independent golden vectors; status, coverage, identity, correlation and mapping invariants hold on finite exhaustive tests.
- Any shipped RGX-backed pure profile independently passes LIMIT-STATUS (RGX-005/006) on a pinned reproducible public artifact in debug and release configurations.
- Receipt subset and optional SpecForge sidecar satisfy their own V17-SD-03 subcriteria without cross-domain blocking.
- Focused validation passes per slice; `scripts/run check` and doctrine gates pass before each commit; broader CI runs before push.

## Task Tree

- ID: `SD-G1`
  Status: `proposed`
  Goal: Deliver the neutral deterministic core, canonical codec, declarative pack compiler/executor, local validators, reference oracle and read-only CLI/review surface, with separately qualified actual pure RGX and domain packs where prerequisites pass.
  Children: `SD-G1.1`, `SD-G1.2`, `SD-G1.3`, `SD-G1.4`, `SD-G1.5`, `SD-G1.6`, `SD-G1.7`, `SD-G1.8`

- ID: `SD-G1.1`
  Status: `pending`
  Goal: Workspace module boundaries, neutral core skeleton and dependency-direction gate. Refactor starter crate layout toward lean separable modules matching SD-G1 responsibilities (core schema/source/executor first; split crates only when boundaries justify it, per section 4.2).
  Acceptance: Refactor starter crate layout toward lean separable modules matching SD-G1 responsibilities (core schema/source/executor first; split crates only when boundaries justify it, per section 4.2).; Replace scaffold starter binary message and trivial test with real crate API/version surface and machine-output version/profile/counter fields.; Add automated dependency-direction and vocabulary-neutrality checks (core imports no packs, application IR, SpecForge/CONSILIX types or hardware/receipt vocabulary).; Set explicit workspace licence metadata consistent with the repository licence decision and update README, mdBook and `upstream-contract.md` compatibility matrix. Bump `rust-toolchain.toml` to `>= 1.95` before linking any upstream crate (all upstream pins require 1.95 vs current 1.90.0) and run `python3 scripts/check_upstream_pins.py sync-toolchain`.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G1.2`
  Status: `pending`
  Goal: Exact canonical codec, typed values and immutable source mapping. Implement exact tagged integers/rationals/decimals, explicit missing/null/unknown, canonical ordering, duplicate/unknown-required-key rejection, bounded decode depth/bytes/number size and domain-separated content IDs.
  Acceptance: Implement exact tagged integers/rationals/decimals, explicit missing/null/unknown, canonical ordering, duplicate/unknown-required-key rejection, bounded decode depth/bytes/number size and domain-separated content IDs.; Implement immutable artifact/view identity, UTF-8 validation policy, BOM/CRLF handling, half-open byte locators and versioned normalization mappings retaining original refs and non-invertibility precision.; Pass all G0 independent codec/mapping vectors plus metamorphic reordering, Unicode boundary, stale revision and lossy-map negative tests.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G1.3`
  Status: `pending`
  Goal: Declarative pack compiler, schema registry and pure validator interface. Implement PackManifest, typed payload schemas and closed declarative pack AST parser/typechecker with source-to-rule map and structured compile diagnostics (rule/operator/span).
  Acceptance: Implement PackManifest, typed payload schemas and closed declarative pack AST parser/typechecker with source-to-rule map and structured compile diagnostics (rule/operator/span).; Implement registered pure Rust validator interface returning checked true/false/unknown/invalid/fault independently of execution status, bound to validator ID/version/config and work charge.; Reject unknown mandatory operators, incompatible versions, type errors, unbounded recursion and unsupported engine capabilities at compile time (never as no-match).
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G1.4`
  Status: `pending`
  Goal: Deterministic bounded plan executor, candidate DAG and coverage/claim algebra. Implement Region, Map, Union, Join, Filter, Emit and Distinct operators first (Match via adapter seam; Parse and Observe only behind explicit capability gates), with branch-local scope and deterministic ordering.
  Acceptance: Implement Region, Map, Union, Join, Filter, Emit and Distinct operators first (Match via adapter seam; Parse and Observe only behind explicit capability gates), with branch-local scope and deterministic ordering.; Preserve allowed tuples/correlations and separate observation, candidate, derivation, equivalence and run identities; deduplicate only under declared equivalence without erasing occurrences/derivations.; Implement logical work/bytes/candidate/evidence budgets, cancellation and truthful disposition x coverage x claims outcomes, preserving independently checked scoped witnesses on partial/limited runs.; Differentially test executor against independent finite reference on exhaustive small universes and metamorphic/property suites.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G1.5`
  Status: `pending`
  Goal: Read-only CLI, pack fixture harness and G1 development review view. Provide versioned JSON machine output and schema tests plus human review view showing original span, view map precision, rule/branch/derivation, competing tuples, predicate states, coverage/disposition and residuals (V19-SD-04, V17-SD-07).
  Acceptance: Provide versioned JSON machine output and schema tests plus human review view showing original span, view map precision, rule/branch/derivation, competing tuples, predicate states, coverage/disposition and residuals (V19-SD-04, V17-SD-07).; Provide pack-author fixture harness asserting typed values, evidence refs and statuses, deterministic why-matched/why-not (or unknown where trace unqualified), and pack-version identity/coverage diff.; Verify redaction of synthetic private markers from unauthorized diagnostics/exports and actionable errors without leaking raw content.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G1.6`
  Status: `pending`
  Goal: Actual pure RGX adapter and LIMIT-STATUS qualification (PURE-RGX profile). Pin an authorized reproducible public RGX revision and PGEN/lock configuration; expose only public API features and record exact feature/backend/target configuration.
  Acceptance: Pin an authorized reproducible public RGX revision and PGEN/lock configuration; expose only public API features and record exact feature/backend/target configuration.; Run independent pure conformance for RGX-005/006 covering internal and caller limits, recursion termination, selected span/order/capture fidelity and collection completeness in debug and release builds.; Qualify used operations individually in a capability manifest; reject or mark unqualified operations unsupported/limited without coercing limit/error to semantic rejection.; Compare RGX-backed execution with plain reference on matched profiles (INT-PROC-PLAIN vs INT-PROC-RGX development check) and report missing upstream fixes through the dependency ledger.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G1.7`
  Status: `pending`
  Goal: Narrow deterministic receipt pack on the neutral core. Implement pack-owned exact decimal/date parsing, currency and rounding policy, line-row grouping, observations and deterministic arithmetic validators without receipt fields in core (SD-13, V17-SD-06).
  Acceptance: Implement pack-owned exact decimal/date parsing, currency and rounding policy, line-row grouping, observations and deterministic arithmetic validators without receipt fields in core (SD-13, V17-SD-06).; Cover missing/contradictory amounts, multiple currencies, locale mismatch, repeated item names, ambiguous spacing, zero amounts and rounding boundaries with exact source spans.; Verify row/amount coverage, useful dev recall and anti-specialization invariants without SpecForge or hardware dependencies.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G1.8`
  Status: `pending`
  Goal: Optional SpecForge read-only sidecar producer (SD-G1-SPECFORGE). Proceed only if SD-G0-SPECFORGE selected an authorized family/seam and public SpecForge capture format can be consumed without proof minting; otherwise record BLOCKED/N/A with rationale in the register.
  Acceptance: Proceed only if SD-G0-SPECFORGE selected an authorized family/seam and public SpecForge capture format can be consumed without proof minting; otherwise record BLOCKED/N/A with rationale in the register.; Translate verified SourceIR-derived input and read-only context into sidecar proposals with exact locator/mapping checks and bounded family semantics; never write EvidenceIR or mutate canonical/proof state.; Implement condition-vs-obligation, subject/pronoun scope, negation/permission and temporal ambiguity fixtures plus alpha-renaming and stale-context rejection.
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
| 1 | `SD-G1.1` | `pending` | Refactor starter crate layout toward lean separable modules matching SD-G1 responsibilities (core schema/source/executor first; split crates only when boundaries justify it, per section 4.2). |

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
