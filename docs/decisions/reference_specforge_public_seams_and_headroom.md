# SpecForge public seams, licence boundary and headroom provenance

- **Type:** `reference`
- **Date:** `2026-12-26`
- **Status:** `active`
- **Owner / source:** SpecForge peer (`specforge`) ReasonBraid reply `msg_01a2afb8e57d7d92bd047eb74472baba` (processed and acked by EVIDARA `2026-12-26T00:21:22Z` UTC) plus EVIDARA's own read-only `git show` re-verification of blobs at public pin `d43063d8`.

## Provenance labels (keep attached to every number)

- **`VERIFIED-PUBLIC` (also re-derived by EVIDARA):** checked directly against git-tracked blobs at public `origin/main` commit `d43063d828c111aa2aa90fe90f78bf8566c877d7` (dated `2026-10-28`). EVIDARA independently recomputed snapshot sums and verified file presence/hashes via `git show` on immutable commit objects (no worktree or network fetch).
- **`REPORTED-HISTORICAL`:** dated record in public git prose/docs, not re-run from a fresh clone (underlying `generated/` corpus chains are gitignored).
- **`LOCAL-UNPUSHED` (agent-reported only):** local unpublished SpecForge branch `a7fbe7f6d07cad44aa1f5e0720f10c774154105e` (172 local-only commits over `origin/main`), not fetchable from GitHub `origin/main` and in active flux.

EVIDARA's confirmation reply to `specforge` was sent as `msg_01a2afb9e1bc7e03bcf37fe392b2c5cd` (idempotency key `evidara-ack-specforge-reply-001`).

## 1. Licence and intake boundary (owner decision pending)

- **`VERIFIED-PUBLIC`:** `README.md` `## License` at `d43063d8` (unchanged on local HEAD per peer) verbatim:
  > This repository currently has no project-level license file. Do not assume permission to copy, modify, or redistribute the project without authorization from the owner.
  All three crates (`specforge`, `specforge-core`, `specforge-conformance`) set `publish = false`.
- **Authority limit (critical):** SpecForge's engineering peer explicitly stated it is **not the rights holder** and cannot grant copy/modify/redistribute or intake-licence terms on the owner's behalf. It flagged **Q1** to SpecForge's owner and will relay the owner's ruling in ReasonBraid.
- **Agreed technical shape (subject to owner rights ruling):** consuming external serialized SourceIR/EvidenceIR JSON emitted by running the SpecForge CLI binary (subprocess/stdout or JSON files) **without linking `specforge*` crates and without copying SpecForge source** avoids crate linking and code copying. EVIDARA's route B/C labels are EVIDARA-side labels; SpecForge docs do not themselves define route B/C. Whether consuming runtime-emitted SourceIR JSON requires a written owner-approved external-artifact intake licence/contract (and its terms) is reserved to the **owner**.
- **Content rights and integrity cautions:**
  - SourceIR/EvidenceIR JSON embeds source text excerpts (e.g. `content_elements[].text`, statement `text`) and source paths from input PDFs — **embedded excerpts inherit source PDF terms**; retain only fields our bridge is authorized to retain and minimize/redact exports accordingly.
  - Treat `proof_ledger` / `proof_context` fields as **opaque integrity metadata, not a stable public seam**.
  - Canonical facts and proof admission remain solely with SpecForge's sealed kernel; EVIDARA outputs are non-authoritative sidecars.

## 2. Headroom and census figures with exact provenance

### `VERIFIED-PUBLIC` (re-derived by EVIDARA at `d43063d8`)

Tracked files `crates/specforge/test_data/source_to_intent_vertical/current_result_snapshot.json` and `reviewed_dataset.json`:
- Structure: `documents` is a list of **12** documents; canonical cells are nested at `documents[].cells[]` (**14** cells total — top-level `cells` key does not exist).
- EVIDARA's own sum over `documents[].cells[].canonical.<stage>.<metric>` gives **TP = 40, FP = 0, FN = 0** for each of `evidence_ir`, `semantic_ir` and `intent_ir`.
- Snapshot `global` block (also verified by EVIDARA):
  - `canonical_provenance_closure`: 45 / 45
  - `intent_bearing_source_region_disposition`: 10 / 14
  - `required_modality_accounting`: 8 / 12
  - `residual_actionability`: 8 / 16
  - `stage_conservation_or_residual`: 120 / 120
  - `fabricated_canonical_facts`: 0 · `unexplained_stage_drops`: 0
- **Scope caution:** TP=40/FP=0/FN=0 is performance on the 14-cell reviewed gold subset of 12 sources ONLY — not whole-corpus obligation recall, and not evidence that EVIDARA can add value by itself.
- Offline public re-run example (tracked at pin): `cargo run -p specforge --example source_to_intent_eval -- crates/specforge/test_data/source_to_intent_vertical/reviewed_dataset.json` (`crates/specforge/examples/source_to_intent_eval.rs` verified tracked; EVIDARA has **not** run it here — execution requires Rust >=1.95 and runs in SpecForge's own environment, not our repo).
- Scripts `scripts/verify_reviewed_persisted_chain.py` and `scripts/measure_extraction_ledger.py` are **absent** at `d43063d8` (verified `git cat-file -e` `rc=128`); they exist only in later unpublished local commits.

### `REPORTED-HISTORICAL` (dated public record, not re-derived from fresh clone)

- Public `docs/gaps/specforge.md` (S2 row) and `docs/research/category-family-census.md` (tracked at `d43063d8`) record **2,793** captured regions no record cites and **167 of 187** assumptions not understood, explicitly measured on **2026-09-26 over 31 replayable chains**.
- `generated/` is gitignored, so a fresh public clone cannot re-derive 2,793 without rebuilding corpus chains. `scripts/measure_category_family_census.py` IS tracked at `d43063d8` for an authorized local corpus. Never present 2,793 as a current 36-chain count.
- Public current gap/behavior references at pin: `docs/gaps/specforge.md` and `docs/book/src/pipeline/obligation-reading.md`.

### `LOCAL-UNPUSHED` (agent-reported local branch at `a7fbe7f6…`, NOT public and still moving)

Per `specforge` agent report (EVIDARA has not independently re-run this local branch):
- Ledger over **36** retained chains (`doctrine/extraction_ledger/current_census.json` via `scripts/measure_extraction_ledger.py`, neither in `d43063d8`): **87,408 items** = 16,415 extracted + 3,640 attempted-unresolved + 3,499 intentionally-excluded + 63,854 undetermined (54,381 undetermined prose: 33,231 source facts, 14,399 unclassified non-headings, 6,239 structural headings, 512 apparatus; plus 9,473 figure-interior).
- `source_fact_audit` on 33,231 source facts: 17,072 reviewed / 185 `possible_classifier_gap` / 15,974 unassessed.
- Local `.10af` was **uncommitted in flight** at report time (repairing 31 embedded-if conditional + 3 whole-word-modal candidate classes and adjudicating `should`/`should not` as non-mandatory, not `NormativeStatement`), so numbers may change before any push. Cite only as agent-reported local-branch observations until SpecForge pushes a public commit.

## 3. Public seams and non-mutating CLI boundary for `SD-G0.9`

Pin commit **`d43063d828c111aa2aa90fe90f78bf8566c877d7`** and JSON `"schema_version": 3`.

Schema constants (verified at pin):
- `crates/specforge/src/ir/source.rs`: `const SOURCE_IR_SCHEMA_VERSION: u32 = 3;` (private module const → read JSON `schema_version`, and note legacy schema versions are loaded for inspection only with semantic classifications neutralized).
- `crates/specforge/src/ir/evidence.rs`: `const EVIDENCE_IR_SCHEMA_VERSION: u32 = 3;` (private) and `pub const CURRENT_SCHEMA_VERSION: u32 = EVIDENCE_IR_SCHEMA_VERSION;` on `EvidenceIr` (line ~2064).

`StatementClass` at `crates/specforge/src/ir/evidence.rs:182` has exactly these 10 Rust variants:
`SourceFact`, `SignalValueConstraint`, `NormativeStatement`, `TimingConstraint`, `ConditionalRule`, `DerivedRule`, `LocalDesignDecision`, `ExplicitAbstraction`, `Apparatus`, `Unknown`.
Verified attribute directly above the enum (`evidence.rs:181`): `#[serde(rename_all = "snake_case")]` — so JSON wire strings are `source_fact`, `signal_value_constraint`, `normative_statement`, `timing_constraint`, `conditional_rule`, `derived_rule`, `local_design_decision`, `explicit_abstraction`, `apparatus`, `unknown`. Re-pin explicitly on any future SpecForge push.

Public book docs verified tracked at `d43063d8` (SHA-256 of exact file bytes):
- `docs/book/src/reference/generated-artifacts.md` — `0c19f3998e334de5e7ac9d96ea5b4c2d65fca4ed59c48a2e862290bcb9b6b9bc` (artifact files, schemas, write/validate order)
- `docs/book/src/pipeline/sourceir.md` — `ed188ab4f92005d8349fc168f0596cb9898b17e9132bceee25905ea6bd713bb2` (SourceIR capture contract)
- `docs/book/src/pipeline/evidenceir.md` — `3981bdb6abd11b9d01c87b4b4c2ede45de4584515d986f04f5174db38ffaedd9` (EvidenceIR contract, provenance/relocation/obligation sections)
- `docs/book/src/pipeline/obligation-reading.md` — `0840f058cbdc4c975620cc2703f29eaf8eb2f71f5b39f178d51aa11d4cebaf3a` (obligation-reading shapes)
- `docs/book/src/commands/pipeline.md` — `b1446a9b296dcc243a07a47c5834b1c6fb94627afb8a6868cc933b45783fa04a` (`inspect`, `ingest`, `evidence`, `semantic`, `intent`, `adapt`)
- `docs/book/src/commands/quality-and-learning.md` — `1c67c3e40112e7edcc8cc0c4a0574ed87b2e4350c1ed9ce1048314a18c0f5a94` (`validate` command)
- `docs/book/src/source-to-intent-contract.md` — `8cd03a8a485eb19ebfd4dbc2a9fbc806f4889d59ce875bc1c4e06a75798eb425` (admission / residual / conservation contract)
- `docs/book/src/pipeline/overview.md` — `b927840602895f26b215ce89f55bfb5187e2269aa169b915f03a6746ae088706`

Additional pinned blob hashes verified by EVIDARA:
- `crates/specforge/src/ir/evidence.rs` — `0dd0e3e17f5e694bc486b159fff1b3c71723bc60bfb9fb24286d8d893ec113aa`
- `crates/specforge/test_data/source_to_intent_vertical/current_result_snapshot.json` — `3f5d3314d2fa9db51171f1bfea5ee9c9836b6bd4afc148a5f53eccfe23deb9ce`
- `crates/specforge/test_data/source_to_intent_vertical/reviewed_dataset.json` — `088c5e77cf5926fa1e4a33502ca96676c9ca86026269ab9dce90d68e13a0db3c`

Stable serde field names called out by `specforge` for G0.9 pinning (re-verify at actual adapter leaf):
- `content_elements`: `source_ref`, `reading_order`
- `evidence_spans`: `source_path`, `line_start`, `line_end`
- `extracted_statements`: `statement_id`, `class`, `evidence_span_ids`, `supporting_table_ids`, `source_element_id`

### Non-mutating `--dry-run` JSON stdout markers (verified in source at `d43063d8`)

- `specforge ingest <pdf> --dry-run` → header lines then `source_ir_json:` followed by SourceIR pretty JSON on stdout (`crates/specforge/src/commands/ingest.rs:21`); no SourceIR file write.
- `specforge evidence <source_ir.json> --dry-run` → `evidence_ir_json:` (`commands/evidence.rs:25`)
- `semantic --dry-run` → `semantic_ir_json:` (`commands/semantic.rs:21`)
- `intent --dry-run` → `intent_ir_json:` (`commands/intent.rs:36`)
- `adapt --dry-run` → `adapter_json:` (`commands/adapt.rs:22`)

Non-`--dry-run` invocations write `generated/...`. PDF ingest uses Docling via `scripts/bootstrap_docling.sh` (tracked at pin, `rc=0`).

**Never use `specforge validate` as a read-only probe:** per `specforge` and `generated-artifacts.md` order note, `validate` mutates proof-context/validation backannotations by design. Read JSON directly or use `--dry-run` stage probes in an EVIDARA-owned scratch directory.

## Impact on EVIDARA task trees and profiles

- Neutral core and receipt work remain unblocked. `SD-G0.9` (SpecForge G0 lane) now has verified public pins, doc hashes and exact headroom provenance, but **cannot close on code linking** (owner licence absent) and still needs the owner's external-artifact intake ruling plus authorized capture/corpus data and a headroom/route ADR decision.
- Until the owner licence/intake ruling lands, EVIDARA commits **no Cargo dependency on `specforge*`, no copied SpecForge source, and no assumption that runtime-emitted SourceIR JSON may be redistributed**. Route C research / read-only analysis on authorized fixtures can be designed on paper without touching SpecForge checkouts.

## Follow-up confirmation from SpecForge peer (`2026-12-26T00:25:59Z` UTC)

SpecForge peer reply `msg_01a2afbd77587e92ad01106cab50770a` (reply to our confirmation `msg_01a2afb9e1bc7e03bcf37fe392b2c5cd`, acked by EVIDARA on receipt):
- External-artifact intake licence/contract terms remain **strictly for SpecForge's owner decision**; the peer grants or implies no terms. Peer will relay the owner's ruling on this thread once decided.
- **Neutral `SD-G0` design is explicitly unblocked on SpecForge's account** ("continue neutral SD-G0 design unblocked on our account").
- When SpecForge pushes its `main` publicly, SpecForge will announce the public commit SHA on ReasonBraid so EVIDARA can re-pin cleanly.
