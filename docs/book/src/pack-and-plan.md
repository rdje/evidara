# Declarative packs and typed operator plans (`EVD-PLAN-1`)

EVIDARA packs declare **what to extract and check**, using a small closed AST of ten typed
operators — not scripts, general constraint solvers or application proof shortcuts. The G0
contract is in `docs/decisions/decision_pack_ast_operator_plan.md` and
`conformance/pack/plan_profile.json`, with a reference typechecker and vectors in
`conformance/pack/`.

## Ten operators, closed types

`Region` (bounded source regions with locators) → `Match` (pinned pattern artifact via a
capability adapter on the **original full view**, never a sliced string relabelled as original)
→ `Parse` (optional grammar; `ordered_choice` only — never exhaustive by implication) → `Map`
(pure typed field/const/registered-converter expressions) → `Union` (identical schemas only,
branch lineage kept) → `Join` (explicit equi-join relations preserving tuples, never
cross-product flattening or non-key field collisions) → `Filter` (pure predicate validator
with typed status) → `Emit` (typed candidate + derivation records and explicit list of omitted
binding fields) → `Distinct` (declared safe equivalence only, predicate-status preserved,
occurrences/derivations retained) → `Observe` (read-only policy-governed provider query, effect
profiles only).

There is deliberately **no `Solve`, `Optimize` or `Admit` operator**: choosing across linked
candidate combinations under global constraints is CONSILIX's job, and canonical admission is
always the consuming application's (SpecForge's) job. Adding them fails `UNKNOWN_OPERATOR`.

## Predicate verdicts are not run statuses

Pure validators are statically registered, versioned and `pure: true`. `Filter` predicates
yield checked `true`, checked `false`, `unknown`, `invalid` or `fault` independently of whether
the overall run completed or hit a limit:

- `checked_false` rejects that local predicate branch with a reason — never whole-document
  absence.
- `unknown` either keeps a conditional candidate (`keep_conditional`) or routes to an explicit
  residual — it never becomes `false`.
- `fault` must be recorded as fault (`on_fault = record_fault`); configuring a filter to turn
  faults into branch rejection fails compilation (`FAULT_COERCION_FORBIDDEN`).

## Capabilities and profile gating at compile time

Packs pin pattern and grammar artifacts by 64-hex SHA-256 and reference capabilities
(`reference`, `experimental`, `qualified`, `unsupported`, `absent`). Profile rules gate
operators and capability statuses at compile time:

- `Observe` is forbidden in `REF`, `PURE-RGX`, `RECEIPT` and baseline sidecar profiles
  (`PROFILE_OPERATOR_DISABLED`).
- `PURE-RGX` and `EFFECT-RGX` require `qualified` pattern/grammar capabilities. Because
  public RGX `5f12a381` lacks qualified checked `LIMIT-STATUS` for its legacy `find` calls
  (candidate checked `try_*` APIs are still unpublished and downstream `NOT_RUN`), a `PURE-RGX`
  plan **cannot** be compiled today against unqualified RGX calls — neutral/reference work
  compiles as `REF`.
- Every compiled plan carries `engine_binding` (`reference` if any adapter used a
  `reference`/`experimental` capability, else `qualified`) and canonical domain-separated
  `pack` ID over EVD-CJ1 bytes. Permuting the order of nodes in the AST array leaves the
  compiled `pack` ID unchanged.

## Budgets and the single profile DAG

Manifest `ceilings` bound all ten budget dimensions (`work_steps`, `input_bytes`,
`pattern_work`, `validator_calls`, `bindings_inspected`, `candidate_emissions`,
`derivation_count`, `relation_checks`, `evidence_bytes`, `observation_requests`) plus static
expansion/cardinality caps; `budget_defaults` are per-run budgets `<= ceilings`. Executors
charge **before** appending tuples or emissions, so a budget hit produces disposition `limited`
with an explicit dimension reason and incomplete/unverified coverage while keeping valid
independently checked witnesses — never partial corrupted tuples or false uniqueness.

The gate/subcriterion prerequisite DAG is **not** duplicated in pack files: it lives only in
`requirements/register.json`. Pack matrix validation checks that its ten profiles match that
register on every `scripts/run check` run.
