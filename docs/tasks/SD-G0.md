# SD-G0: Falsifiable research design, contracts, registers and feasibility spike

## Metadata

- Tree ID: `SD-G0`
- Status: `active`
- Roadmap lane: `SD-G0 — falsifiable research design and domain spec`
- Created: `2026-12-25`
- Owner: repo-local workflow (role assignments and independent approvers tracked in the G0 register; no person names invented)

## Goal

Close SD-G0-CORE, and independently plan or close SD-G0-RECEIPT and SD-G0-SPECFORGE where authorized inputs and evidence permit, with one authoritative requirement/evidence store and explicit nonclaims.

## Non-Goals

- No production matcher, effect runtime or canonical SpecForge admission.
- No SOTA, benchmark, upstream-fix or gate-completion claim without independent evidence.
- No modification of RGX, PGEN, SpecForge or CONSILIX repositories; no duplicate upstream filings.
- All deferred D-series projects remain inactive and non-blocking.

## Acceptance Criteria

- SD-G0-CORE exit artifacts satisfy V17-SD-03, V19-P-01, V19-SD-03 and V15-P-06: reconciled register, profile DAG, wire/source/pack ADRs and independent vectors, dependency/issue ledger, threat/rights plan, and development evaluation plan.
- Feasibility spike is explicitly labelled NON-QUALIFYING and records an advance/narrow/revise/stop decision (V19-P-02).
- Receipt and SpecForge G0 subcriteria close on real audited evidence or record explicit BLOCKED/UNSUPPORTED/owner-decision status without blocking neutral core progression.
- Machine-readable register and generated views pass CI uniqueness, anchor and cycle checks; roadmap, book and task trees stay synchronized.
- Focused validation passes per slice; `scripts/run check` and doctrine gates pass before each commit; broader CI runs before push.

## Task Tree

- ID: `SD-G0`
  Status: `active`
  Goal: Close SD-G0-CORE, and independently plan or close SD-G0-RECEIPT and SD-G0-SPECFORGE where authorized inputs and evidence permit, with one authoritative requirement/evidence store and explicit nonclaims.
  Children: `SD-G0.1`, `SD-G0.2`, `SD-G0.3`, `SD-G0.4`, `SD-G0.5`, `SD-G0.6`, `SD-G0.7`, `SD-G0.8`, `SD-G0.9`, `SD-G0.10`

- ID: `SD-G0.1`
  Status: `done`
  Goal: Machine-readable requirement register and generated phase/DAG views. Audit every stable requirement and gate/subcriterion ID in `ROADMAP.md` (SD-01..14, V15-P/X, V15-SD-R, V16-P/X/SD, V17-P/X/SD, V18-P/SD, V19-P/X/SD) against section 4.8.1 and definition anchors.
  Acceptance: Audit every stable requirement and gate/subcriterion ID in `ROADMAP.md` (SD-01..14, V15-P/X, V15-SD-R, V16-P/X/SD, V17-P/X/SD, V18-P/SD, V19-P/X/SD) against section 4.8.1 and definition anchors.; Create one versioned machine-readable register (JSON or YAML without unreviewed dependencies) with immutable text revision/hash, profile, subcriterion, phase (PLAN/IMPLEMENT/VERIFY/RELEASE), prerequisite edges, expected result, oracle, test ID, task-tree node, owner role, approver role and NOT_RUN result defaults.; Write a deterministic standard-library generator/checker for phase work lists, profile prerequisite DAG and applicability/release views; wire it into a declared project check without weakening spine gates.; Record SHA-256 lineage of `ROADMAP.md` and pinned source artifacts; preserve PLANNED / NOT_RUN semantics and distinguish product v1.7 from portfolio v1.9.
  Verification: `python3 scripts/requirements_register.py check` and `scripts/run check` green; 17 negative/metamorphic unit tests green.
  Commit: `EVIDARA-G0-0001 (leaf SD-G0.1)`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [x] **REPRODUCE / ISSUE** — `V19-P-01`/`V17-SD-09` require one machine-readable register with generated phase/DAG/release views and CI rejection of duplicates, cycles, unresolved anchors and unsupported closure; before this leaf the repository had only the Markdown table (`ls requirements/register.json` -> `No such file or directory`, `rc=2`).
  - [x] **ROOT CAUSE (WHY + WHERE)** — ROADMAP 4.8.1 has 78 rows / 78 unique IDs (`ROADMAP.md:867-950`), but no JSON store or validator existed (`grep -n 'requirements_register' .doctrine/commands` -> no match, `rc=1`); naive `| SD-01 |` search matched 2 lines because both section 4.2 and 4.8.1 use table rows, whereas section-scoped typed locators resolved 78/78 definitions uniquely (`typed_locator_probe` before section scoping showed 14 multi-hit cases; section-scoped extraction then passed all 78 in `validate_register`).
  - [x] **FIX** — added `requirements/register.json` (78 requirements, 20 subcriteria with hard/`any_of` DAG edges, 10 profiles, 6 gates, 18 Appendix A lineage hashes; owner/reviewer fields carry roles with explicit `assigned=false` flags until concrete people are assigned), `scripts/requirements_register.py` (`check`/`generate`/`sync`/`self-test`) and 17 stdlib unit tests; generated the four Markdown views; wired `scripts/run check` and CI's `rust.yml` step; updated README, TOOLBOX, book chapter and Knowledge Map inputs.
  - [x] **ADDRESSED (verified)** — `python3 scripts/requirements_register.py check` -> `requirements-check: OK requirements=78 subcriteria=20 profiles=10 gates=6 views=4` (`rc=0`); before -> 0 register files / 0 register tests, after -> 1 canonical store + 4 generated views + 17 passing unit tests (`Ran 17 tests`, `OK`, `rc=0`). Negative controls verified rejection of tampered views, cycles, bare PASSED and unreviewed N/A.
  - [x] **NO REGRESSION** — `scripts/run check` -> `test result: ok. 1 passed; 0 failed` plus `requirements-check: OK` and `Ran 17 tests` `OK` (`rc=0`); `scripts/run docs` -> mdbook HTML build (`rc=0`); full spine doctrine enforcer runs in pre-commit and commit-msg hooks.
  - [x] **LOCKSTEP** — `docs/tasks/SD-G0.md`, `docs/TASK_TREE.md` (frontier `SD-G0.2`), `MEMORY.md`, `README.md`, `TOOLBOX.md`, `knowledge-map/subsystems.md`, `docs/book/src/requirements-and-gates.md` and `requirements/README.md` updated in this commit. Concrete person reviewer assignment remains visible as an open G0 governance obligation before any PASSED transition.

- ID: `SD-G0.2`
  Status: `done`
  Goal: Pinned upstream contract and rights baseline. Create `upstream-contract.md` and `architecture.md` skeletons naming exact public seams, supported feature combinations and read-only ownership boundaries for RGX, PGEN, SpecForge and optional CONSILIX interop.
  Acceptance: Create `upstream-contract.md` and `architecture.md` skeletons naming exact public seams, supported feature combinations and read-only ownership boundaries for RGX, PGEN, SpecForge and optional CONSILIX interop.; Resolve full commit/tree hashes and Cargo/package versions from public or authorized local artifacts (historical reviewer pins 5f12a381 and d9d41c28 resolved or explicitly unavailable); never rely on moving branches.; Record licence, packaging, redistribution and dependency-publication facts for V17-SD-08 and V18-SD-03, flagging unverified legal/packaging questions as blockers to affected releases rather than release pass claims.
  Verification: `python3 scripts/check_upstream_pins.py check` (4 pins, max_msrv=1.95, current=1.90.0, msrv_met=false, 2 licence inconsistencies), 8 pin unit tests, `scripts/run check` and `scripts/run docs` all green.
  Commit: `EVIDARA-G0-0002 (leaf SD-G0.2)`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [x] **REPRODUCE / ISSUE** — roadmap `V17-SD-08`/`V18-SD-03` require exact full pins and licence/rights verification, while only abbreviated reviewer hashes (`5f12a381`, `d9d41c28`) and unverified licensing questions existed; at parent HEAD `git cat-file -e HEAD:upstream-contract.md` -> absent (`rc=128`), `HEAD:architecture.md` -> absent (`rc=128`), `HEAD:upstream/pins.json` -> absent (`rc=128`).
  - [x] **ROOT CAUSE (WHY + WHERE)** — read-only `git ls-remote` and `git show <full-sha>:<path>` probes returned `rc=0`: (a) local sibling HEADs are unpublished and dirty (`git rev-list --left-right --count <public>...<HEAD>` gave `0 318` for RGX, `0 16` for PGEN, `0 172` for SpecForge); (b) PGEN gitlink `d9d41c28` in RGX `5f12a381` has `rust/Cargo.toml` `license = "MIT"` vs root Apache-2.0 `LICENSE`, while public PGEN `69e39420` declares `Apache-2.0`; (c) SpecForge `d43063d8` has no root licence file or manifest `license`, sets `publish = false` and its README `License` section disclaims copy/modify/redistribute permission. Also all three declare `rust-version = "1.95"` vs EVIDARA `rust-toolchain.toml` `1.90.0`, and `docs/INTEGRATION.md` section 5 documents PGEN parser bootstrap before cold Cargo build (probe summary `rc=0`).

  - [x] **FIX** — resolved all abbreviated pins to full commit/tree hashes and recorded immutable content SHA-256 digests in `upstream/pins.json`; wrote root `upstream-contract.md` and `architecture.md`, decision record `docs/decisions/decision_upstream_pins_and_integration_boundaries.md`, book chapter `docs/book/src/upstream-boundaries.md`, and offline validator `scripts/check_upstream_pins.py` with 8 negative tests wired into `scripts/run check`. Scheduled PGEN gitlink licence follow-up in `SD-G0.3`, SpecForge owner licence/boundary in `SD-G0.9` and toolchain bump before upstream linking in `SD-G1.1`.
  - [x] **ADDRESSED (verified)** — before: 0 pin files and unverified abbreviations; after: `python3 scripts/check_upstream_pins.py check` -> `upstream-pins-check: OK pins=4 max_msrv=1.95 current_toolchain=1.90.0 msrv_met=false license_inconsistencies=2` (`rc=0`); `python3 scripts/check_upstream_pins.py self-test` -> `Ran 8 tests` `OK` (`rc=0`). Negative controls reject abbreviated commits, licence-consistency tampering, gitlink mismatch, absolute machine paths, unlicensed code-reuse authorization and false qualification claims.
  - [x] **NO REGRESSION** — `scripts/run check` -> Rust `test result: ok. 1 passed; 0 failed`, `requirements-check: OK requirements=78`, register `Ran 17 tests` `OK` and pin `Ran 8 tests` `OK` (`rc=0`); `scripts/run docs` -> mdbook HTML build (`rc=0`); README remains under caps (`81` lines, `4970` bytes <= `300`/`16384`). Full spine enforcer runs in commit hooks.
  - [x] **LOCKSTEP** — `upstream-contract.md`, `architecture.md`, `upstream/pins.json`, `requirements/README` authority references, `README.md`, `TOOLBOX.md`, `docs/decisions/INDEX.md`, `knowledge-map/subsystems.md`, book `SUMMARY.md` and `upstream-boundaries.md`, plus task trees `SD-G0`, `SD-G1` and `docs/TASK_TREE.md` updated together. Upstream local checkouts were never modified.

- ID: `SD-G0.3`
  Status: `done`
  Goal: Upstream issue/evidence dependency ledger and missing tracking follow-ups. Create a task-tree-owned upstream issue/evidence ledger covering RGX-001..010, RGX-REQ-START and F05 with per-item evidence level (REPORTED/ACKNOWLEDGED/TRACKED/REPORTED_FIXED/CANDIDATE_VERIFIED/DOWNSTREAM_VERIFIED/OPEN/BLOCKED), original report/archive provenance, tracking ID, pinned candidate, profile impact and sunset rule.
  Acceptance: Create a task-tree-owned upstream issue/evidence ledger covering RGX-001..010, RGX-REQ-START and F05 with per-item evidence level (REPORTED/ACKNOWLEDGED/TRACKED/REPORTED_FIXED/CANDIDATE_VERIFIED/DOWNSTREAM_VERIFIED/OPEN/BLOCKED), original report/archive provenance, tracking ID, pinned candidate, profile impact and sunset rule.; Adopt or reference existing reports without refiling duplicates; never reconstruct the unavailable `rgx-bug-reports.zip` reproduction files.; Use authorized maintainer channels (REASONBRAID when reachable/enrolled, otherwise record channel blocker) to request existing tracking IDs for acknowledged items 004 and 010 and confirm/file the offset-aware start-position request per V18-P-02; do not claim delivery without evidence.; Publish the operation/placement applicability matrix mapping each issue to pure, effectful, suspension and offset profiles and identifying surviving neutral work.
- Add and triage the confirmed PGEN `d9d41c28` manifest `MIT` vs root Apache-2.0 gitlink metadata inconsistency (PGEN public `69e39420` already aligns manifest to Apache-2.0): report/track upstream pin-alignment or owner rights clarification without duplicate filing, and link release closure to `SD-G5.2`.
  Verification: `python3 scripts/check_issue_ledger.py check` (13 items, 36 archive files verified byte/mode, all downstream NOT_RUN), 12 ledger unit tests, read-only PGEN gitlink licence probe in both directions, `scripts/run check` and `scripts/run docs` green.
  Commit: `EVIDARA-G0-0003 (leaf SD-G0.3)`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [x] **REPRODUCE / ISSUE** — roadmap `V18-P-02`/`V19-SD-05` listed 004 and 010 tracking as unidentified, `RGX-REQ-START` tracking unconfirmed and `rgx-bug-reports.zip` unavailable to the reviewer, while duplicate filings were forbidden. GitHub issue tracker check `gh issue list --repo rdje/rgx --state all --limit 30 --json number,title,state,labels` -> `[]` (`rc=0`); public `5f12a381` lacked in-repo trackers (`git cat-file -e 5f12...:docs/tasks/EVD-REPORTS.md` -> `rc=128`).
  - [x] **ROOT CAUSE (WHY + WHERE)** — read-only `git show`/`git grep` on immutable upstream commit `439b37f8a2bf2a65554d6837b191329660f0c366` (318 local-only commits over public `5f12a381`, `rev-list` `rc=0`) located official IDs `RGX-EVD-001..010` in `docs/tasks/EVD-REPORTS.md` and decisions 0016/0018/0019 (`git grep` `rc=0`), resolving 004 (`EVD-REPORTS.2`, commit `b7a07189…`), 010 (`EVD-REPORTS.3`, commit `2a73dd4…`), offset request (`EVD-REPORTS.4`, commits `914a2a6…`/`69c23fa…`/`e7aa1b6…`) and 006/008 (`EFFECT-CONTRACT` checked searches, commits `ce9400ac…` etc.). Original bundle copy existed in ignored `tmp/inbox-bugreports/rgx-bug-reports` (36 files). Candidate `subs/pgen` gitlink already bumped to `69e39420` in commit `bb99d6ae…` (`git ls-tree` `rc=0`), and case-sensitive `git grep -n F05` on candidate docs/ROADMAP returned `rc=1` (0 hits).
  - [x] **FIX** — adopted all 36 original files byte-identically with modes preserved at `upstream-reports/rgx/` (plus `.gitignore` scoped negation so 12 `.log` evidence files are tracked and an execution-safety README); wrote `upstream/issues/ledger.json`, `archive-manifest.json`, generated `LEDGER.md`, feature/capability specs in `upstream/requests/`, read-only `scripts/reproduce_pgen_gitlink_license.py`, and validator `scripts/check_issue_ledger.py` with 12 tests wired into `scripts/run check`. Updated `upstream-contract.md`, `pins.json` blocker detail and book. No duplicate bugs/features filed; REASONBRAID message not sent because `.reasonbraid-cli` enrollment is absent (`ls` `rc=2`) and reachable instance held only two `bedrock-*` peers (`rb instance list` `rc=0`), with fresh-link-only rule respected; unnecessary tracking requests skipped with explicit rationale.
  - [x] **ADDRESSED (verified)** — before: 0 adopted original files, 0 ledger entries, 3 'unidentified tracking' claims and 1 unverified archive claim; after: `python3 scripts/check_issue_ledger.py check` -> `issue-ledger-check: OK items=13 archive_files=36 downstream={"NOT_RUN": 13}` (`rc=0`). `reproduce_pgen_gitlink_license.py` initially refused cross-repo gitlink object lookup (`rc=2`); after reading PGEN blobs via `--pgen-repo`, public pin `--expect mismatch` and candidate `--expect consistent` both returned `rc=0` (and `merge-base --is-ancestor d9d41 69e394` `rc=0` proves public PGEN clones contain the baseline object). 12 negative tests pass (`Ran 12 tests`, `OK`, `rc=0`), rejecting tampered/missing/extra archive bytes, false DOWNSTREAM_VERIFIED, duplicate filings and F05 overreach.
  - [x] **NO REGRESSION** — `scripts/run check` -> Rust `1 passed; 0 failed`, register check + `Ran 17 tests` `OK`, pins check + `Ran 8 tests` `OK`, ledger check + `Ran 12 tests` `OK` (37 Python tests total, `rc=0`); `scripts/run docs` (`rc=0`); DOCPATH, LIVE-DOC-CURRENCY and TABLE-ARITY-RATCHET on adopted files all `rc=0`. Upstream repositories received zero writes (all git commands read-only on immutable objects).
  - [x] **LOCKSTEP** — `upstream-contract.md`, `upstream/pins.json`, `README.md`, `TOOLBOX.md`, `knowledge-map/subsystems.md`, book `upstream-boundaries.md` and `SUMMARY`, `upstream-reports/README.md`, `upstream/requests/*`, `upstream/issues/*`, task trees and `MEMORY.md` updated in one commit. Ledger live status remains downstream `NOT_RUN`; public release pin and F05 scoping questions surfaced for maintainer decision.

- ID: `SD-G0.4`
  Status: `done`
  Goal: Canonical exact codec and logical proposal contract ADR with independent vectors. Pin canonical byte encoding, domain-separated IDs, exact tagged integer/rational/decimal strings (no binary-float coercion), decimal scale/rounding metadata, explicit null/missing/unknown, duplicate-key rejection and canonical map/set order.
  Acceptance: Pin canonical byte encoding, domain-separated IDs, exact tagged integer/rational/decimal strings (no binary-float coercion), decimal scale/rounding metadata, explicit null/missing/unknown, duplicate-key rejection and canonical map/set order.; Specify V17-SD-02 records (Artifact/View, Locator/Mapping, Observation, Candidate/Derivation, relation group, Run/Coverage, Verification claim, Review/Decision) and the outcome x coverage x claims status table (V15-P-01, V17-SD-02).; Define immutable UTF-8 source profile: BOM, CRLF, half-open byte ranges, invalid UTF-8 handling, Unicode version/normalization boundary, mapping precision and non-invertibility of lossy transforms (V19-SD-02, V15-P-04).; Provide an independently written small reference codec/vector script and golden vectors for reorderings, huge integers, reduced rationals, scale, supplementary Unicode, null vs missing vs unknown, duplicate keys, stale identity and schema mismatch.
  Verification: `python3 conformance/codec/reference_codec.py check` (28 positive, 279 negative/property), 13 codec unit tests with RED-on-tamper controls, external `shasum -a 256` cross-check and `scripts/run check` green.
  Commit: `EVIDARA-G0-0004 (leaf SD-G0.4)`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [x] **REPRODUCE / ISSUE** — `V15-P-03`, `V15-P-04`, `V17-SD-02` and `V19-SD-02` require one pinned canonical exact encoding, domain-separated IDs and explicit source/mapping semantics before exchanging digests or checking certificates; at parent HEAD `git cat-file -e HEAD:conformance/codec/profile.json` returned `rc=128` (no codec profile, schema or golden vectors existed).
  - [x] **ROOT CAUSE (WHY + WHERE)** — ordinary JSON canonicalization (RFC 8785 number model) cannot carry arbitrary exact integers/rationals/decimal scale without float coercion, default JSON parsers overwrite duplicate keys and accept non-canonical whitespace/escapes, and untagged objects collide with user map keys. Tool-first probes while building the reference also caught a real implementation defect in `canonical_int_str` in `conformance/codec/reference_codec.py`: a Python ternary-precedence bug (`("-" + digits) if (neg and digits != "0") else "0"`) mapped `canonical_int_str("8")` to `'0'` and `RATIONAL_ZERO_DENOM` fired on `-6/8` (probe output `8 -> '0'`, `rc=0` on inspection). Hand-written canonical string assertions and negative vectors localized the defect to that one line before commit.
  - [x] **FIX** — wrote ADR `docs/decisions/decision_canonical_codec_and_proposal_contract.md` pinning `EVD-CJ1` (closed tagged grammar, sorted UTF-8 keys, explicit escapes with raw UTF-8 for non-controls, no bare JSON numbers, canonical int/rat reduction and dec scale preservation with `null`/`missing`/`unknown` distinct, duplicate raw and canonical keys rejected, byte-identical re-encode check and explicit limits), `schema.json` for all 8 V17-SD-02 record families (schema version + ID domain checks) and domain-separated string IDs. Fixed `canonical_int_str` (`'8' -> '8'`, `'007' -> '7'`, `'-0' -> '0'`), provided `conformance/codec/reference_codec.py`, `profile.json` and pinned `vectors.json`, plus 13 unit tests (RED-on-tamper, source mappings, domain separation, property checks), wired into `scripts/run check` and CI. Recorded ReasonBraid enrollment in layer C (`fact_reasonbraid_peer_enrollment.md`).
  - [x] **ADDRESSED (verified)** — before: 0 canonical vectors / 0 reference checks; after: `python3 conformance/codec/reference_codec.py check` -> `codec-reference: OK positive=28 negative_and_property=279 unicode=16.0.0` (`rc=0`), and `self-test` -> `Ran 13 tests` `OK` (`rc=0`). External oracle cross-check: `shasum -a 256` on vector `map_reorder_input_1` expected bytes produced `11a070b253a24e12568752440edbcd33b74b9274866c57084d0f1cb66825ed1d`, identical to pinned `expected_canonical_sha256` (`shasum` `rc=0`). Property loop verified 7×4×2×2×2 = 224 combinations × 4 universal claims (896 assertions) with zero unsafe universal claims.
  - [x] **NO REGRESSION** — `scripts/run check` -> Rust fmt/clippy/`test result: ok. 1 passed; 0 failed` plus register (17 tests), pins (8 tests), ledger (12 tests) and codec (13 tests) suites all `OK` (`rc=0`); `scripts/run docs` -> mdbook HTML build (`rc=0`). Post-push GitHub CI on previous HEAD `2a227e2` completed `success` for both `rust` and `doctrines` workflows (`gh run watch` exit 0). No ROADMAP.md text changed (`requirements_register.py check` green).
  - [x] **LOCKSTEP** — ADR indexed in `docs/decisions/INDEX.md`, ReasonBraid fact record and `docs/decisions/INDEX.md` added, `docs/book/src/codec-and-status.md` + `SUMMARY.md`, `architecture.md` §4 link, `README`/`TOOLBOX.md`/`knowledge-map/subsystems.md` updated together. Rust native codec parity with `vectors.json` is scheduled in `SD-G1.2` (no Rust qualification claimed in G0).

- ID: `SD-G0.5`
  Status: `done`
  Goal: Declarative pack, validator and operator plan ADR plus profile DAG. Define PackManifest, closed typed pack AST, compiler type/scope checks, registered pure validator interface and initial operator semantics (Region, Match, Parse, Map, Union, Join, Filter, Emit, Distinct, Observe) per V19-SD-01.
  Acceptance: Define PackManifest, closed typed pack AST, compiler type/scope checks, registered pure validator interface and initial operator semantics (Region, Match, Parse, Map, Union, Join, Filter, Emit, Distinct, Observe) per V19-SD-01.; Specify budget charge units per operator, deterministic scheduling, correlated tuple preservation, anti-flattening rules and equivalence boundary with CONSILIX (no general solver in core).; Define trusted statically registered validator policy and excluded untrusted extension tier (V19-SD-02), and map operator capabilities to exact RGX public operations with compile-time rejection of unknown/unsupported modes.; Publish subcriterion-level prerequisite DAG for REF, PURE-RGX, EFFECT-RGX, PARTIAL/COMPLETE producer, Receipt, SpecForge S1/S2/S3 and Broad two-domain profiles (V15-P-06, V16-P-A).
  Verification: `python3 conformance/pack/reference_pack.py check` (3 positive cases, 28 negative cases, 10 profiles and 10 operators), 9 unit/permutation/RED-control tests, `scripts/run check` and `scripts/run docs` green.
  Commit: `EVIDARA-G0-0005 (leaf SD-G0.5)`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [x] **REPRODUCE / ISSUE** — `V19-SD-01`/`V19-SD-02` require a closed typed declarative pack AST, PackManifest, pure validator policy and operator semantics before G1 code; at parent HEAD `git cat-file -e HEAD:conformance/pack/plan_profile.json` returned `rc=128` (no pack plan contract or reference typechecker existed).
  - [x] **ROOT CAUSE (WHY + WHERE)** — without a closed operator AST and static type/capability gates, packs would degrade to opaque parsers, flatten correlated tuples or silently weaken pure profiles with unqualified effect/legacy matcher calls. Implementation probes in `conformance/pack/reference_pack.py` and `plan_vectors.json` pinpointed three concrete ordering/design edge cases with tool failures: (a) two `Region` streams both carry `locator`, so natural same-name equi-join keys must merge once while non-key overlaps stay `FIELD_COLLISION` (caught before vector generation by type-schema trace); (b) initial cycle vector put an input on `Region` and failed `ARITY_MISMATCH` before `PLAN_CYCLE` (`pack-plan-reference: FAIL negative plan_cycle_rejected: got ARITY_MISMATCH ... expected PLAN_CYCLE`, `rc=1`); (c) `Join` overlap check ran before predicate-less check, masking `JOIN_WITHOUT_PREDICATE` (`got FIELD_COLLISION ... expected JOIN_WITHOUT_PREDICATE`, `rc=1`). All three were localized to validation order/vector construction in `reference_pack.py` and `plan_vectors.json` and fixed.
  - [x] **FIX** — wrote ADR `docs/decisions/decision_pack_ast_operator_plan.md` and `plan_profile.json` pinning `EVD-PLAN-1` (10 closed operators with exact keys/arities and field types, no Solve/Admit/Script operators, bounded finite source/expansion/cardinality bounds, closed 12-key ceilings and budget defaults); pure validator registry with manifest/session version and purity checks; capability/profile status gating with `engine_binding` flag and `context_mode=original_view` (slice forbidden), `Parse` `ordered_choice` only, `on_fault=record_fault` enforced, `Distinct` status preservation enforced, `Observe` typed/policy-gated. Wrote `reference_pack.py` (deterministic Kahn topo order -> permutation-invariant canonical EVD-CJ1 `pack` ID, explicit `omitted_binding_fields`, static charge upper bounds including Map convert counts and Join L*R checks) and cross-checked the 10 profile keys against `requirements/register.json` so subcriterion DAG edges remain single-sourced. Added 28 negative vectors and 9 unit tests; wired into `scripts/run check`, refreshed CI `rust.yml` check label and added book chapter/TOOLBOX/README updates. Also folded in SpecForge's latest confirmation reply in `reference_specforge_public_seams_and_headroom.md`.
  - [x] **ADDRESSED (verified)** — before: 0 pack plan operators/types or vectors; after: `python3 conformance/pack/reference_pack.py check` -> `pack-plan-reference: OK positive_cases=3 negative_cases=28 profiles=10 operators=10` (`rc=0`); `self-test` -> `Ran 9 tests` `OK` (`rc=0`). Permutation tests verify reversed and rotated `nodes` arrays yield identical `pack` IDs and topo order for all 3 positive cases; RED controls verify tampered expected `pack_id` and tampered negative error codes fail `run_suite`.
  - [x] **NO REGRESSION** — `scripts/run check` -> Rust fmt/clippy/tests green plus Python suites: register (17), pins (8), issue ledger (12), codec (13) and pack plan (9) = **59 unit tests OK**, and all reference `check` modes pass (`rc=0`); `scripts/run docs` mdbook build (`rc=0`); README within caps (`81` lines, `5090` bytes <= `300`/`16384`); `requirements_register.py check` green (register files/ROADMAP unmodified). Post-push CI will be monitored on this commit.
  - [x] **LOCKSTEP** — ADR and `docs/decisions/INDEX.md`, book `pack-and-plan.md` + `SUMMARY.md`, `architecture.md` module row link, `README.md`, `TOOLBOX.md`, `.doctrine/commands`, `.github/workflows/rust.yml` label, `knowledge-map/subsystems.md`, `reference_specforge_public_seams_and_headroom.md` and task trees/`MEMORY.md` updated together. Native Rust compiler/executor parity remains explicitly scheduled in `SD-G1.3`/`SD-G1.4`.

- ID: `SD-G0.6`
  Status: `pending`
  Goal: Threat, privacy, data-rights and pre-registered evaluation design. Document benign threat model: document data vs instruction boundary (V17-SD-07), prompt-injection resistance limits, provider least privilege/no ambient authority, bounded decoding/depth/queue/output sizes, cancellation containment and retention/redaction rules (V15-P-09, V19-P-03).
  Acceptance: Document benign threat model: document data vs instruction boundary (V17-SD-07), prompt-injection resistance limits, provider least privilege/no ambient authority, bounded decoding/depth/queue/output sizes, cancellation containment and retention/redaction rules (V15-P-09, V19-P-03).; Define data minimization, synthetic-fixture marker redaction tests, replay classifications (full pinned rerun, recorded-observation logical replay, trace navigation, unavailable) and privacy-preserving diagnostics without raw sensitive text.; Draft G0 development evaluation protocol and holdout governance plan: unit/denominator, named INT/REC/APP arm applicability, useful coverage/recall floors and noninferiority margins to be set on dev before holdout, document-cluster sample sizing, two-annotator/adjudication design and independent holdout owner (V17-SD-05, V19-P-04).
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G0.7`
  Status: `pending`
  Goal: NON-QUALIFYING minimum feasibility spike on synthetic Unicode text. Label and isolate the spike as NON-QUALIFYING research (V19-P-02, V19-SD-03): tiny synthetic Unicode input, a minimal neutral non-receipt/non-engineering pack, closed plan lowering and deterministic bounded execution.
  Acceptance: Label and isolate the spike as NON-QUALIFYING research (V19-P-02, V19-SD-03): tiny synthetic Unicode input, a minimal neutral non-receipt/non-engineering pack, closed plan lowering and deterministic bounded execution.; Produce a candidate/derivation DAG with locators, local pure validation, explicit disposition/coverage (including capped partial search retaining one scoped witness without uniqueness), exact canonical roundtrip and inspectable read-only CLI output.; Compare against an independent finite reference oracle on exhaustive small cases and negative/lossy/stale/limit vectors; probe actual public RGX on an explicitly labelled pin only if accessible, without treating reference behavior as RGX qualification.; Record measured ergonomics/diagnostics findings, test IDs, artifact hashes and an explicit advance/narrow/revise/stop decision; update pack/codec ADRs before G1 implementation and mark reusable code for G1 re-review.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G0.8`
  Status: `pending`
  Goal: Independent receipt G0 lane (SD-G0-RECEIPT). Audit exact CORD and SROIE releases, licences/redistribution terms, available labels and modality; separate SROIE key-field comparison from full item-row claims (V17-SD-06).
  Acceptance: Audit exact CORD and SROIE releases, licences/redistribution terms, available labels and modality; separate SROIE key-field comparison from full item-row claims (V17-SD-06).; Specify the first supported receipt subset (item rows plus amount/subtotal/tax/total only where labels support them), one locale/currency/decimal scale and rounding policy, and distinct absent/unknown/contradictory semantics.; Create controlled synthetic receipt fixtures with known alternatives, row association, conflicting totals, currency/locale mismatch, whitespace/column loss and exact arithmetic oracle; label synthetic evidence explicitly.; Write label-audit protocol, document-cluster train/dev/holdout split and independent holdout owner/approval record; mark unavailable dataset/label prerequisites BLOCKED with owner and next action rather than blocking SD-G0-CORE.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G0.9`
  Status: `pending`
  Goal: SpecForge discovery, headroom census and adoption route ADR (SD-G0-SPECFORGE). Pin and inspect authorized public SpecForge SourceIR/EvidenceIR, sealed proof/promotion, residual, obligation-reading, failure-mode, evaluation and corpus contracts through public interfaces only; record exact commit and doc hashes.
  Acceptance: Pin and inspect authorized public SpecForge SourceIR/EvidenceIR, sealed proof/promotion, residual, obligation-reading, failure-mode, evaluation and corpus contracts through public interfaces only; record exact commit and doc hashes.; Run or verify the headroom census on document-identity-disjoint authorized sources (separating misreading, missing source capture, missing target vocabulary, unresolved ground truth and adapter loss), or record explicit evidence of why census data/access is unavailable.; Select candidate obligation families and representative controls (condition vs obligation, subject/declaration scope, pronoun, conjunction/disjunction, negation, permission, temporal endpoint, table association) only if census and ground-truth eligibility support them.; Write route C/B/A ADR (default candidate priority C then B, A only with separate trust/TCB/replay ADR and owner approval), J-DRAFT conditional scope note, and owner decision record; keep S1/S2/S3 distinct and never modify SpecForge.
- Resolve SpecForge code-reuse rights with the owner: public `d43063d8` has no licence file/grant and `publish=false` crates, so do not link/copy SpecForge code without explicit licence; prefer external serialized public artifacts or a SpecForge-owned bridge.
  Verification: `pending`
  Commit: `pending`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [ ] **REPRODUCE / ISSUE** — record the scoped gap or roadmap requirement and reproduction input before implementation.
  - [ ] **ROOT CAUSE (WHY + WHERE)** — record tool-backed cause and location as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **FIX** — implement only this leaf's scope at the lowest-risk seam.
  - [ ] **ADDRESSED (verified)** — record measured before/after tool evidence as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **NO REGRESSION** — record focused checks and `scripts/run check` as `` `<command>` -> `<output>` (`rc=0`) ``.
  - [ ] **LOCKSTEP** — update this tree, `docs/TASK_TREE.md` when frontier changes, `MEMORY.md`, the register/views and mdBook/README where behavior or contracts changed.

- ID: `SD-G0.10`
  Status: `pending`
  Goal: G0 profile closure and cross-contract consistency review. Verify SD-G0-CORE closure checklist and confirm SD-G0-RECEIPT / SD-G0-SPECFORGE statuses (qualified or explicitly blocked/narrowed with owner decision and surviving neutral scope) from the machine register.
  Acceptance: Verify SD-G0-CORE closure checklist and confirm SD-G0-RECEIPT / SD-G0-SPECFORGE statuses (qualified or explicitly blocked/narrowed with owner decision and surviving neutral scope) from the machine register.; Audit cross-references between native V17-SD-02 schema and joint V15-X-02 families (field mapping, omissions, joint-only fields, failure policy, identity and coverage crosswalk per V19-X-01) without creating a shared runtime.; Confirm formal metric/noninferiority protocol is frozen before any holdout access and that every register row still reads NOT_RUN unless independently verified phase evidence exists.; Publish SD-G0 exit report in docs and mdBook, update roadmap status/traceability and advance to SD-G1 only for profiles with closed prerequisites.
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
| 1 | `SD-G0.6` | `pending` | Threat, privacy, data-rights and pre-registered evaluation design |

## Decisions

- `2026-12-25`: Tree seeded from roadmap product v1.7 (aligned to portfolio v1.9). Subcriteria close independently; `N/A` requires a recorded reason and owner review, never an implied pass.

## Open Questions

- Concrete person/team reviewers, external dataset authorization and upstream maintainer responses are assigned or obtained during SD-G0; none are invented here.
- Maintainer call: publish an earlier public RGX candidate pin outside (or at) the 500-commit cadence for downstream candidate/release qualification, supply a fresh REASONBRAID onboarding link for cross-project peer coordination, and confirm whether F05 should be scoped as an upstream feature proposal now or later. Non-blocking for `SD-G0.4`.

## Blockers

- See `ROADMAP.md` section 4.9 and the G0 dependency ledger for upstream LIMIT-STATUS, EFFECT-STATUS, continuation and F05 prerequisites. Unaffected neutral work proceeds.

## Verification Log

| Date | Leaf | Checks | Result |
| --- | --- | --- | --- |
| `2026-12-25` | tree setup | seeded from roadmap | PLANNED / NOT_RUN |
| `2026-12-25` | `SD-G0.1` | `scripts/run check` (incl. register check + 17 tests), `scripts/run docs` | green (`rc=0`) |
| `2026-12-25` | `SD-G0.2` | `scripts/run check` (incl. pin check + 8 tests), `scripts/run docs` | green (`rc=0`) |
| `2026-12-26` | `SD-G0.3` | `scripts/run check` (incl. ledger check + 12 tests), read-only licence repro, `scripts/run docs` | green (`rc=0`) |
| `2026-12-26` | `SD-G0.4` | codec vector check + 13 tests, external shasum cross-check, `scripts/run check`, `scripts/run docs` | green (`rc=0`) |
| `2026-12-26` | `SD-G0.5` | pack reference check (3+28 vectors) + 9 tests, `scripts/run check` (59 Python tests), `scripts/run docs` | green (`rc=0`) |

## Commit Log

| Leaf | Commit subject or reference | Notes |
| --- | --- | --- |
| — | tree seeded in roadmap adoption commit | documentation-only |
| `SD-G0.1` | `EVIDARA-G0-0001 (leaf SD-G0.1): add machine-readable requirement register and generated views` | register, validator, 17 tests, generated views and CI wiring |
| `SD-G0.2` | `EVIDARA-G0-0002 (leaf SD-G0.2): record pinned upstream contract, rights and MSRV baseline` | pins, upstream contract, architecture, pin validator and scheduled rights/toolchain follow-ups |
| `SD-G0.3` | `EVIDARA-G0-0003 (leaf SD-G0.3): adopt original reports and build upstream evidence ledger` | 36 original files byte-identical, 13-item ledger, candidate checked-search and tracking facts, 12 tests |
| `SD-G0.4` | `EVIDARA-G0-0004 (leaf SD-G0.4): add EVD-CJ1 canonical codec ADR and pinned vectors` | EVD-CJ1 ADR, schema/profile/vectors, reference codec and 13 tests |
| `SD-G0.5` | `EVIDARA-G0-0005 (leaf SD-G0.5): add EVD-PLAN-1 pack AST ADR and reference compiler` | pack plan ADR, profile matrix, reference typechecker, 3+28 vectors and 9 tests |

## Changelog

- `2026-12-25`: Created task tree from `ROADMAP.md` (product v1.7, portfolio alignment v1.9).
- `2026-12-25`: `SD-G0.1` closed: single execution/evidence store established; `ROADMAP.md` 4.8.1 columns 1–7 parity-guarded; frontier moves to `SD-G0.2`.
- `2026-12-25`: `SD-G0.2` closed: public pins and rights/MSRV gaps verified from immutable git blobs; frontier moves to `SD-G0.3`.
- `2026-12-26`: `SD-G0.3` closed: tracking identifiers and candidate fix commits verified in local immutable git objects; no duplicate filings; frontier moves to `SD-G0.4`.
- `2026-12-26`: `SD-G0.4` closed: `EVD-CJ1` canonical codec and logical proposal contract pinned with independent vectors; maintainer also enrolled ReasonBraid peer `evidara`. Frontier moves to `SD-G0.5`.
- `2026-12-26`: `SD-G0.5` closed: `EVD-PLAN-1` closed pack AST/operator ADR and typechecked reference plan compiler pinned; ReasonBraid mail wait kept armed in background for peer updates. Frontier moves to `SD-G0.6`.
