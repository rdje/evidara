# ADR — Declarative pack AST, operator plan (`EVD-PLAN-1`) and profile capability DAG

- **Type:** `decision`
- **Date:** `2026-12-26`
- **Status:** `active`
- **Owner / source:** `SD-G0.5` (`V19-SD-01`, `V19-SD-02`, `V15-P-06`, `V15-P-07`, `V15-P-08`, `V15-SD-R03`, `V15-SD-R05`, `V16-P-A`)

## Context

EVIDARA needs a small, domain-neutral interpretation plan language that constructs typed,
source-grounded candidates and preserves competing alternatives — not a universal scripting
language, a general constraint solver, or an application admission mechanism (`V19-SD-01`).
Before G1 implementation we pin the closed AST, PackManifest contract, pure validator
registration model, operator semantics, budget charge boundaries, compile-time capability/
profile gates and relation with the profile prerequisite DAG. The G0.5 Python reference
compiler checks plans and vectors; G1 (`SD-G1.3`/`SD-G1.4`) implements native Rust behavior
against these rules.

## Decision

### 1. PackManifest (compiled artifact inputs)

A `PackManifest` is canonicalized with `EVD-CJ1` and its 64-hex SHA-256 recorded in every
compiled plan (`manifest_digest`). Top-level keys are **closed and exact**:

- `namespace`, `version`: non-empty strings; semantic version + namespace travel with every
  emitted derivation and diagnostic.
- `trust_tier`: must be `"trusted_static"`. Any other tier (scripts/plugins/untrusted code)
  fails compilation with `UNTRUSTED_EXTENSION_EXCLUDED` — G0/G1 do not claim containment of
  untrusted callbacks (`V19-SD-02`, `V19-P-03`).
- `validator_refs`: map `{validator_id: exact_version}` of validators used by the pack.
- `source_bounds`: map `{selector_id: {max_items: positive int}}` — every `Region` selector must
  have a declared finite cardinality bound (`SELECTOR_UNBOUNDED` otherwise).
- `patterns`: map `{pattern_ref: 64-hex sha256}` of **compiled pattern artifact digests**
  (`PIN_FORMAT` on bad hash; `PATTERN_UNPINNED` when `Match` references an unpinned name). Packs
  never pass unpinned ad-hoc pattern strings to an engine at runtime.
- `grammars`: map `{grammar_ref: 64-hex sha256}` for optional `Parse` grammar artifacts.
- `observation_providers`: map `{provider_capability_id: {max_reply_bytes: positive int}}`.
- `candidate_schemas`: map `{schema_id: {required: {field: type}, optional: {field: type}}}` —
  pack-owned typed payload schemas (core enforces types and schema rules, never domain names).
- `equivalence_policies`: map `{equivalence_id: {preserves_constraints: true, preserves_evidence_refs: true}}`
  — an equivalence policy that drops constraint relevance or evidence references is rejected
  (`EQUIVALENCE_UNSAFE`, `V15-P-05`).
- `ceilings` and `budget_defaults`: exact 12-key positive-integer tables (`budget_defaults <= ceilings`,
  `BUDGET_INVALID` otherwise). Ten keys are runtime budget dimensions (`work_steps`, `input_bytes`,
  `pattern_work`, `validator_calls`, `bindings_inspected`, `candidate_emissions`,
  `derivation_count`, `relation_checks`, `evidence_bytes`, `observation_requests`); two are
  static structural caps (`max_expansion_per_input`, `max_cardinality_bound`).
- `source_map`: optional per-node diagnostic source reference strings (`{node_id: ref}`).
  Compiled nodes without an explicit entry get deterministic `namespace@version#node_id`.

### 2. Closed typed AST (`EVD-PLAN-1`)

`ast` is exactly `{"nodes": [...]}` (non-empty). Every node has `op`, unique string `id`,
`inputs` (list of node IDs) and exactly the operator's declared fields — any extra field
(`opaque_script`, ad-hoc options) fails `NODE_SCHEMA`. Graph edges must reference existing IDs
(`UNKNOWN_NODE_REF`), have operator arity in range (`ARITY_MISMATCH`), contain no cycle
(`PLAN_CYCLE`) and form a DAG. Deterministic topological order uses Kahn's algorithm choosing
the lexicographically smallest ready node `id` — so **permuting the input `nodes` array
produces the identical compiled plan bytes and `pack` ID** (unit-tested).

Field types are closed: `str`, `int`, `dec`, `rat`, `bool`, `bytes`, `locator` (exact numbers
use codec types, never floats).

| Operator | Inputs (arity) | Key fields | Typed output and semantics |
| --- | --- | --- | --- |
| `Region` | `[]` (0) | `selector_id`, `coordinate_domain` (`original_bytes`/`view_bytes`), `max_items <= source_bounds` | Emits bounded regions `{locator: locator}` carrying revision/scope identity and mapping precision. Static card = `max_items`. |
| `Match` | `[stream]` (1) | `pattern_ref` (in `patterns`), `capability_id` (session pattern capability), `captures: {name: type}`, `max_expansion`, `context_mode` | `context_mode` must be `"original_view"` (`CONTEXT_SLICE_FORBIDDEN` otherwise — never relabel an arbitrary slice as original context). Compiles captures onto input schema (field collision `FIELD_COLLISION`). Static card = input × `max_expansion` (`<= max_expansion_per_input`). |
| `Parse` | `[stream]` (1) | `grammar_ref` (in `grammars`), `capability_id` (grammar capability), `fields: {name: type}`, `max_expansion`, `completeness` | `completeness` must be `"ordered_choice"` in `EVD-PLAN-1` — `"complete"` or any other value fails `COMPLETENESS_OVERCLAIM`. Ordered-choice grammars never claim exhaustive ambiguity. Static card bounded like `Match`. |
| `Map` | `[stream]` (1) | `assign: {new_or_existing_field: expr}` | Pure expressions only: `field` (existing field), `const` (typed literal; `locator` const forbidden `INVALID_CONST_TYPE`), `convert` (registered `pure_converter` by `validator_id`+`version` applied to sub-expression). Recursive depth <= 8. `charge.validator_calls` per input binding = exact number of `convert` nodes in the expression tree. |
| `Union` | 2..10 streams | `inputs` only | Requires **identical field/type schemas** across all branches (`UNION_SCHEMA_MISMATCH`) so heterogeneous rows are never flattened. Preserves branch lineage tags and derivation IDs (no implicit deduplication). Static card = sum of input maxima. |
| `Join` | `[left, right]` (2) | `on` (list of `{left, right, op: "eq"}`), `allow_cross_product` (bool) | `op != "eq"` -> `JOIN_OP_UNSUPPORTED`; empty `on` with `allow_cross_product=false` -> `JOIN_WITHOUT_PREDICATE`. `on` keys must exist on their side with equal types (`TYPE_MISMATCH`). Non-key overlapping field names are rejected (`FIELD_COLLISION`); same-named `eq` keys on both sides merge once. Output bindings preserve both parent references and relation tuple membership. Static card = `L*R` (stored as `static_relation_checks`), bounded by `max_cardinality_bound` (`CARDINALITY_OVERFLOW`). |
| `Filter` | `[stream]` (1) | `validator_id`, `validator_version`, `args` (field names), `on_unknown` (`keep_conditional` or `residual`), `on_fault` (must be `"record_fault"`) | Runs a registered `pure_predicate` validator (`input_types` and arg count must match binding fields). Runtime verdict axis is `checked_true / checked_false / unknown / invalid / fault` — independent of run disposition. `checked_false` prunes **that predicate branch only** with a reason (never global absence). `unknown` with `keep_conditional` retains candidate with unresolved predicate status and marks output `conditional` (`residual` routes to explicit residual disposition, never silently to false). `on_fault` other than `record_fault` fails `FAULT_COERCION_FORBIDDEN`: faults never become semantic rejection. |
| `Emit` | `[stream]` (1) | `candidate_type` (in `candidate_schemas`), `field_map` (schema field -> binding field) | Verifies every required schema field mapped, no unknown schema field or binding field, and exact type match. Compiles `omitted_binding_fields` (sorted list of unmapped binding fields) into the plan for audit — omission is never silent. Emits non-authoritative proposals with `candidate_id` (domain `candidate`) and per-derivation `derivation_id` links plus source observation refs, rule version and predicate status vector. **Never** emits V3 admission. |
| `Distinct` | `[stream]` (1) | `keys` (non-empty fields), `equivalence_id` (safe policy), `status_policy` | `status_policy` must be `"include_predicate_status"` — collapsing candidates with differing required-predicate statuses is rejected (`DISTINCT_STATUS_COLLAPSE`). Semantics group only under declared equivalence while retaining `member_observation_refs` and `derivation_ids` lists and choosing canonical representative deterministically by canonical byte order. |
| `Observe` | `[stream]` (1) | `provider_capability_id`, `request_schema` (param -> binding field), `reply_type`, `purpose`, `data_policy`, `max_reply_bytes` | Typed scoped read-only observation (`V19-SD-01` effect profile). `data_policy` must be `"minimized_authorized"`; `max_reply_bytes <= manifest bound`; adds typed `observation_value: reply_type` field (collision rejected). Only enabled in profiles allowing `Observe`. Provider outcomes remain typed (`value`, scoped negative only under registered provider closure, `pending`, `unavailable`, `malformed`, `limit`, `cancelled`, `fault`) and **never** coerce to `false`. |

Explicit non-operators: there is **no** `Solve`, `Optimize`, `Search`, `Admit` or opaque `Script`
node in `EVD-PLAN-1` — attempting them fails `UNKNOWN_OPERATOR`. Bounded repetition is also
omitted from the initial AST until recurring authoring evidence justifies it (`V19-SD-01`);
patterns needing repetition use bounded `Match` with explicit `max_expansion`.

### 3. Pure validator registry and trust policy

Validators live in a **session validator registry** supplied to the compiler, partitioned by
namespace (`core_builtin` for generic pure type/number predicates/conversions vs
`pack_registered` for domain-pack predicates such as receipt row arithmetic or obligation
field checks). `core` never hardcodes receipt or hardware validator semantics (`SD-09`,
`V15-SD-R05`).

For every validator reference, the compiler requires:
1. declared in manifest `validator_refs` (`VALIDATOR_UNDECLARED`);
2. node `validator_version` equals manifest version AND session registry version
   (`VALIDATOR_VERSION_MISMATCH`);
3. present in session registry (`VALIDATOR_NOT_REGISTERED`);
4. `pure: true` (`IMPURE_VALIDATOR` otherwise) and kind matches use (`pure_predicate` with
   `output_type: "predicate"` in `Filter`, single-arg `pure_converter` in `Map`
   `convert`).

Statically registered Rust functions are versioned and bound by validator ID/version/config
digest in derivations. Ambient clock, locale, randomness, filesystem, process and network access
are outside validator signatures; external information is accessible only through `Observe`
under policy and journal (`V19-SD-02`).

### 4. Capability matrix, profiles and the single DAG source

**Subcriterion prerequisite DAG edges stay solely in `requirements/register.json`** (rendered
in `requirements/views/profile-dag.md`). `conformance/pack/plan_profile.json` does **not**
duplicate those edges: it defines **operator permissions and pattern/grammar/observation
capability status acceptance at pack-compile time**, and `reference_pack.py check` asserts its
profile key set equals the 10 profile IDs in `requirements/register.json` (set-equality checked
on every `scripts/run check` run).

| Profile | Operators allowed by pack compiler | Match/grammar capability status accepted for compile | Observe |
| --- | --- | --- | --- |
| `REF` | All except `Observe` | `reference`, `experimental`, `qualified` | Forbidden (`PROFILE_OPERATOR_DISABLED`) |
| `PURE-RGX` | All except `Observe` | `qualified` only | Forbidden |
| `EFFECT-RGX` | All 10 including `Observe` | `qualified` only | `qualified` only |
| `PARTIAL-PRODUCER` | All 10 (partial output semantics; envelope profile) | `qualified` or `reference` (labelled non-reference `engine_binding` below) | `qualified` |
| `COMPLETE-PRODUCER` | All except `Observe` at initial pack-AST level | `qualified` | Forbidden at AST level; profile closure also separately gated by `F05`/proved domain-complete provider in register |
| `RECEIPT` | All except `Observe` (dev/baseline deterministic receipt pack) | `reference`/`experimental`/`qualified` for pack compile (`Parse` `reference` or `qualified`) | Forbidden at baseline |
| `SPECFORGE-S1` | All except `Observe` (read-only shadow sidecar) | `reference`/`experimental`/`qualified` | Forbidden |
| `SPECFORGE-S2` / `SPECFORGE-S3` | All except `Observe` in proposal producer AST; admission lives in SpecForge's external registered seam, never an EVIDARA operator | `qualified` | Forbidden in proposal producer AST |
| `BROAD-TWO-DOMAIN` | All except `Observe` baseline neutral pack surface | `qualified` or `reference` | Forbidden in baseline |

Capability status vocabulary in `session_capabilities` is `reference`, `experimental`,
`qualified`, `absent` or `unsupported`. Missing capability fails `CAPABILITY_NOT_REGISTERED`,
wrong kind `CAPABILITY_KIND_MISMATCH`, `absent`/`unsupported` `CAPABILITY_UNAVAILABLE`, and a
status outside profile acceptance `CAPABILITY_NOT_QUALIFIED`. The compiler derives a compiled
plan flag `engine_binding`: `"reference"` if any `Match`/`Parse`/`Observe` uses `reference` or
`experimental` capability, else `"qualified"`. Thus reference-backed plans can never silently
advertise an `engine_binding` of `qualified`. Compile-time operator permission for reference
use in fixture profiles is distinct from release qualification, which is governed by
`requirements/register.json` phase/G5 DAGs and `SD-G1.6` LIMIT-STATUS tests.

### 5. Mapping to pinned upstream RGX operations (`upstream-contract.md`, issue ledger)

- **Public pin `5f12a381`:** legacy `find`/`find_all`/`find_first` have documented limit-scanning
  behavior (candidate decision 0018) and are **not** LIMIT-STATUS-qualified. Therefore `PURE-RGX`
  pack compilation requires `pattern.rgx.checked_try` capability status `qualified` —
  currently **unqualified** (`NOT_RUN`) until `SD-G1.6` proves checked `try_*` operations on a
  public reproducible pin. On that public pin `PURE-RGX` compiles plans only with an explicitly
  non-qualified fixture override? **No** — matrix rejects `PURE-RGX` compile with unqualified
  capability (`CAPABILITY_NOT_QUALIFIED`); reference work belongs in `REF` (or non-claiming dev
  fixtures labelled non-qualifying outside `PURE-RGX`). This prevents a `PURE-RGX` name from
  ever compiling today against unqualified RGX calls.
- **Unpublished candidate `439b37f8`:** checked `try_find`, `try_is_match`, `try_captures`,
  `try_find_iter`, `try_replace_all`, `try_find_first_partial` and `Search::try_*` map onto
  `Match`'s checked provider interface and surface `SearchError` (`CodeBlock`, `Limit`,
  `RecursionLoop`, `Aborted`) as typed adapter fault/limit statuses, never empty-match absence.
  These remain `NOT_RUN` downstream until verified.
- **Effects and suspension (`SD-G2`):** initial pack effects go through host-mediated `Observe`
  (typed, read-only, journaled) rather than arbitrary inline code blocks. Direct RGX suspension
  (placements 001–004/007–010, `try_resume` for 004, `Search::find_suspendable`/`after` for offset)
  is compiled only when `SD-G2` marks that exact placement qualified; unsupported placements
  fail compile explicitly (`CAPABILITY_NOT_QUALIFIED`).

### 6. Deterministic budgets, truncation and correlation laws

1. **Static bounds vs runtime budgets:** every node computes a finite `max_card` bound from
   manifest/source bounds (`<= max_cardinality_bound`). `static_charge_upper_bound` sums
   `charge_weight × node max_card` across nodes in canonical topological order for audit. A run
   may set smaller logical budgets (`budget_defaults`) so budget exhaustion is exercised.
2. **Charge-before-append / no partial tuple write:** runtime executor charges `relation_checks`
   before inspecting/appending a join tuple, `candidate_emissions`/`derivation_count` before
   committing a new emission/derivation, `observation_requests` **before** issuing a provider
   request, and `evidence_bytes` before retaining evidence. On budget hit, no partial corrupted
   tuple or half-emitted record is written; run disposition becomes `limited` with reason
   `budget:<dimension>` and affected scope coverage becomes `incomplete`/`unverified`.
3. **Deterministic replay and surviving witnesses:** given identical pack digest, original
   input/view digest, context snapshot, provider journal and logical budgets, plan order and
   bindings are deterministic (streams ordered by canonical locator bytes then observation ID,
   never hash-table iteration). Physical wall-clock cancellation is not byte-identical replay
   (`V15-P-08`). Surviving independently checked existential witnesses obey `EVD-CJ1`
   `evaluate_claim` rules; `limited` never implies uniqueness, preference or absence.
4. **Correlation and CONSILIX boundary:** EVIDARA's `Join` composes typed source-derived binding
   streams under declared equi-join relations while preserving relation membership; `Filter`
   checks predicates **locally per candidate**. Global combinatorial choice over linked
   candidate groups, hard cross-item constraints or optimization belongs to **CONSILIX** (or
   application reconciliation). That boundary is structural in the AST: there is no search or
   objective operator. Partial producer envelopes carry `incomplete` coverage and can interop
   without `F05`; `COMPLETE-PRODUCER` additionally requires proved closure in register.
5. **Canonical compiled plan identity:** compiled plan JSON structure (including ordered topo
   nodes, output field types, `max_card`, charge table, `source_ref`, `omitted_binding_fields`,
   `static_charge_upper_bound`, manifest digest and ceilings/budgets) is converted to EVD-CJ1
   tagged canonical bytes and hashed with domain `pack` via `make_id("pack", ...)` to produce
   `evidara:pack.v1:sha256:<64 hex>`.

## Consequences

- Pack authors get compile-time typed errors with `node_id` and `source_ref` (`source_to_rule_map`
  provenance) instead of runtime no-match surprises (`SD-02`, `V19-SD-01` SDK diagnostics).
- Reference compile support for `REF`/`RECEIPT`/`SPECFORGE-S1` does not weaken `PURE-RGX` gating;
  profiles are machine-checked by `conformance/pack/reference_pack.py` plus unit tests.
- Native Rust pack compiler and executor in `SD-G1.3`/`SD-G1.4` must pass
  `plan_vectors.json` unchanged and implement the budget charge-before-append rules before
  claiming SD-G1 conformance.

## Verification artifacts

- Profile/operator matrix and charge table: `conformance/pack/plan_profile.json`.
- Positive/negative plan vectors: `conformance/pack/plan_vectors.json` (3 rich positive packs,
  28 negative vectors with exact error codes).
- Reference compiler/typechecker: `conformance/pack/reference_pack.py` (`check`, `self-test`).
- Unit and permutation/RED-control tests: `scripts/tests/test_reference_pack.py` (wired into
  `scripts/run check` and CI).
