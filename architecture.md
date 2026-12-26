# EVIDARA architecture (G0 design baseline)

Status: **architecture specification skeleton** (`SD-G0.2`). EVIDARA currently contains only
the bootstrap Rust binary in `crates/app`. Module and type names below are logical design
boundaries from `ROADMAP.md` product v1.7 (sections 4.2, 4.2.1, 4.2.2 and 4.8), not shipped APIs.

## 1. System context and authority flow

```text
Immutable source / approved context
        |
        v
Source provider + typed locators/mapping (precision explicit, original refs retained)
        |
        v
EVIDARA neutral core (domain-neutral, no hardware/receipt/SpecForge types in core)
  - closed declarative pack AST -> typed compiled plan
  - deterministic bounded executor -> candidate / derivation DAG
  - registered pure validators -> checked predicate status
  - optional qualified RGX adapter (pure first; effects separately gated)
  - evidence graph, coverage/completeness attestations, disposition, journal
        |
        +--> typed non-authoritative Candidate Envelope / read-only CLI / review view
        |
        +--> optional CONSILIX exact reconciler (decisions rechecked; never source proof)
        |
        v
Application-owned admission (e.g. SpecForge registered grammar/proof/replay kernel)
```

EVIDARA never mints canonical application facts, SpecForge proof witnesses or solver
certificates. SpecForge owns canonical `EvidenceIR` and downstream stages; CONSILIX owns exact
constrained-model decisions; EVIDARA owns typed interpretation proposals and their evidence.

## 2. Logical components and dependency direction

Per `ROADMAP.md` section 4.2, start with **lean separable modules** and split crates only after
boundaries are validated (`SD-G1.1`). Target logical modules inside the neutral library first:

| Logical module (illustrative path under `crates/`) | Responsibility | Allowed dependencies | Forbidden dependencies |
| --- | --- | --- | --- |
| `value` / `codec` | Exact tagged integer/rational/decimal values, explicit null/missing/unknown, canonical bytes and domain-separated IDs | std + explicitly pinned canonical/JSON primitive deps with exact string codec | Binary-float coercion of exact values; domain types |
| `source` | Immutable Artifact/View identity, UTF-8/BOM/CRLF policy, half-open byte ranges and versioned normalization mappings with precision | `value` | Assumed reversible OCR/normalization; application SourceIR types in core |
| `schema` / `proposal` | V17-SD-02 logical records, outcome x coverage x claims algebra, identity/equivalence and relation tuples | `value`, `source` | Hardware/receipt vocabularies; solver internals |
| `pack` (`EVD-PLAN-1`, ADR `docs/decisions/decision_pack_ast_operator_plan.md`) | PackManifest, closed pack AST, typechecker, validator registry signatures and compile diagnostics | `schema` | Unrestricted scripts/plugins; ambient filesystem/network/clock authority |
| `executor` | Deterministic bounded plan evaluation, branch-local state, candidate/derivation DAG, relation-preserving joins, budgets and cancellation | `pack`, `schema`, `source` | General constraint solving; effectful provider calls in pure executor |
| `validate` | Registered pure Rust validators returning checked true/false/unknown/invalid/fault with version and work charge | `value`, `schema` | Side effects, unrecorded external reads |
| `engine` (adapter trait) | Domain-neutral pattern/capture provider interface and capability negotiation | `schema`, `source` | Public API bypass into RGX private internals |
| `rgx-adapter` (optional, later crate/feature) | Public `rgx-core` calls, pure `LIMIT-STATUS` boundary, later qualified effect/continuation adapter | `engine` + pinned `rgx-core` (>= Rust 1.95 toolchain) | Compiling into core-only builds; hiding limit/fault statuses |
| `runtime` (G2, effect profile) | Session/branch lifecycle, read-only observation mediation, cancellation/drain, observation journal and logical replay | `executor`, `engine` | Unbounded queues/retries; speculative external writes |
| `packs/*` (separate pack modules/crates) | Domain types, rules, validators and policies for neutral synthetic, receipt and (optional) engineering profiles | Neutral public API only | Imports by neutral core; cross-application hard-coded vocabularies |
| `conformance` / CLI | Independent finite reference oracles, fixture runner, schema tests, redacted diagnostic/review output and versioned machine reports | Public API + test/reference oracles | Treating reference matcher as a production engine |

Dependency direction is enforced in `SD-G1.1` by workspace dependency checks, feature-matrix
builds (core with default features off, no packs/RGX/network providers) and vocabulary audits.

## 3. Core semantic invariants

1. **Orthogonal status and claims (`V15-P-01`, `V17-SD-02`):** execution disposition
   (`completed`, `pending`, `limited`, `cancelled`, `unsupported`, `invalid`, `fault`) is
   independent of per-scope `coverage` (`complete`, `incomplete`, `unverified`, `unavailable`)
   and independently representable `claims`. Unknown never becomes false.
2. **Source precision (`V15-P-04`, `V19-SD-02`):** immutable original artifact/view and mapping
   recipe/version; exact, discontinuous, approximate or uncertain mapping. Non-injective
   transforms (case fold, whitespace collapse, normalization, OCR) never claim inverse exactness.
3. **Identity and correlation (`V15-P-05`):** separate artifact, view, observation, candidate,
   derivation, relation-group, run and review identities. Allowed tuples/relations are stored
   before deduplication; joins never flatten correlated fields into Cartesian products.
4. **Closure before completeness (`V15-P-02`, `V15-SD-R03`):** field completeness is not tuple
   completeness. Complete/exhaustive claims require an attested finite closure method (`F05`
   or a proved domain-complete provider for that exact scope). Partial envelopes are explicit.
5. **Budgets and surviving witnesses (`V15-P-08`):** logical work units (operator work, bytes,
   candidates/derivations/relations, retained evidence) are distinct from physical wall/memory
   caps. Limits preserve only independently checked scoped witnesses, never preferred or unique
   status inferred from partial exploration.
6. **Effects and data boundary (`V15-SD-R02`, `V17-SD-07`, `V19-P-03`):** external observations
   are read-only, policy-governed and journaled; provider faults/limits/malformed or stale
   replies never become semantic rejection. Document text and provider replies are untrusted
   data, never instructions. Untrusted callbacks without safe interruption containment are
   excluded from bounded-cancellation profiles or isolated.

## 4. Canonical codec and serialization boundary

Normative G0 codec decision and vectors: `docs/decisions/decision_canonical_codec_and_proposal_contract.md` (`EVD-CJ1`) and `conformance/codec/`.

- One canonical exact wire codec chosen at G0 (`SD-G0.4` ADR + independent reference vectors):
  canonical UTF-8 byte output, domain-separated versioned digest identities, deterministic
  map/set ordering, duplicate-key rejection, exact tagged decimal/rational/integer strings
  with explicit scale/rounding metadata and bounded size/depth on decode.
- Human-readable JSON diagnostics are a separate presentation format and never the canonical
  identity byte stream if they reorder, round or coerce values.
- Native V17-SD-02 records are EVIDARA's internal proposal contract. Joint V15-X-02 envelopes
  (`SourceManifest`, `CandidateEnvelope`, `ModelManifest`, `DecisionEnvelope`,
  `ApplicationDecision`) map at real seams with explicit field crosswalk (`V19-X-01`) and
  versioned compatibility (`V15-P-12`).

## 5. Profiles and verification axes

- Profiles (`REF`, `PURE-RGX`, `EFFECT-RGX`, `PARTIAL-PRODUCER`, `COMPLETE-PRODUCER`, `RECEIPT`,
  `SPECFORGE-S1`, `SPECFORGE-S2`, `SPECFORGE-S3`, `BROAD-TWO-DOMAIN`) and their subcriteria are
  enumerated in `requirements/register.json` and rendered in `requirements/views/profile-dag.md`.
- Verification kinds stay separate (`V15-X-01`):
  - **V1** — independent model witness / exact local-constraint checks (scoped model feasibility).
  - **V2** — independent supported refutation, bound/optimality or uniqueness certificate over
    the explicitly pinned model and stated closure assumptions.
  - **V3** — application-owned semantic support and approved proof/admission (SpecForge alone
    decides SpecForge canonical facts).
  Neither V1 nor V2 implies V3; a conditional candidate with an unresolved required predicate
  is never a grounded V1 source witness.

## 6. Build and dependency constraints

See `upstream-contract.md` and `upstream/pins.json` for exact pins and rights state:

- Neutral core builds without `rgx-core`, `pgen`, SpecForge crates, network/model SDKs or domain
  packs (`SD-09`, `V15-P-07`).
- Linking `rgx-core` or `pgen` requires Rust `>= 1.95` (EVIDARA currently pins `1.90.0`) and the
  documented PGEN parser bootstrap for default `pgen-parser` builds (`upstream-contract.md` §3).
- SpecForge crates are `publish = false` and carry no project licence at public `d43063d8`;
  integration therefore avoids linking them absent an explicit owner licence, preferring
  external public artifacts and SpecForge-owner bridge code.
- Cross-project interop uses versioned serialized contracts and independent codecs at real
  seams, never a shared mega-runtime or cyclic Cargo dependency (`V15-P-07`, `V15-X-03`).
