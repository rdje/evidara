# Upstream contract and pinned dependency baseline

Status: **`SD-G0` baseline, qualification `NOT_RUN`**. This document records public interface
contracts, exact immutable pins, build/bootstrap constraints and licence boundaries observed
on **2026-12-25**. Machine-checkable pin facts live in `upstream/pins.json` and are checked by
`python3 scripts/check_upstream_pins.py check` (part of `scripts/run check`). Nothing here
claims that an upstream capability or reported fix passes EVIDARA conformance.

## 1. Non-negotiable ownership and pin rules

- **Read-only upstreams:** RGX, PGEN, SpecForge and CONSILIX repositories are never modified,
  checked out, fetched into or committed to by EVIDARA agents. Contract reads use immutable
  objects (`git show <full-commit>:<path>`), never another agent's dirty worktree.
- **Full public pins for release claims:** a release artifact must be reproducible from a
  public full commit/tree and lockfile (`V18-P-01`, `V18-SD-03`). Local unpublished commits,
  moving branch names and dirty worktrees are experimental context only.
- **Public interfaces only:** no dependence on private AST variants, interpreter internals,
  crate-private modules or assumed global state. Documented capability names are hypotheses
  until independently qualified on the exact pin, features, backend, target and build mode.
- **No silent substitution:** reference parsers/matchers verify or compare; they never silently
  replace RGX as the production engine (`V17-P-01`). Reduced-feature builds must advertise only
  their independently verified subset.

## 2. Immutable pins and identity (resolved 2026-12-25)

`refs/heads/main` was read via `git ls-remote` against each GitHub repository (read-only, no
fetch). All four commit objects and trees existed locally and were inspected via `git show`.

| Entry | Full commit SHA | Tree SHA | Public role | Package / version | MSRV / edition | Licence facts |
| --- | --- | --- | --- | --- | --- | --- |
| RGX public `main` observed 2026-12-25 | `5f12a38132a50ec9a78350139759fffb1c46a11d` | `6a8d7b82e2df146519d55e227130f337c7a9eede` | Public branch tip; also equals historical reviewer pin `5f12a381` (commit date `2026-12-06T16:40:12+01:00`) | `rgx-core` `0.1.0` | `1.95` / `2021` | `Apache-2.0` in manifest and root `LICENSE` — consistent |
| PGEN gitlink used by that RGX pin (`subs/pgen`) | `d9d41c28dca86dd9ec4a6f3668c3a8c71cecf97d` | `65ae250428e823972def6e67276d74a853f56da5` | Dependency gitlink; equals historical reviewer PGEN pin `d9d41c28` | `pgen` `1.0.0` (`rust/Cargo.toml`) | `1.95` / `2024` | **Inconsistent:** `rust/Cargo.toml` says `MIT`, root `LICENSE` is `Apache-2.0` (sha256 `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4`) |
| PGEN public `main` observed 2026-12-25 | `69e3942085b09e7dbcd37cf2963dfbbcb2b47a03` | `4dfc86df4b2f26771a06f8c473cd362918231ba4` | Newer public PGEN branch tip; not RGX's gitlink | `pgen` `1.0.0` | `1.95` / `2024` | `Apache-2.0` in `rust/Cargo.toml` and root `LICENSE` — consistent (same LICENSE sha256) |
| SpecForge public `main` observed 2026-12-25 | `d43063d828c111aa2aa90fe90f78bf8566c877d7` | `066156b55a35e0868ae5fedd0e04f44e898eb7fa` | Public branch tip; reference for SpecForge contracts | `specforge` `0.1.0` (all 3 crates `publish = false`) | `1.95` / `2024` | **No licence grant:** no root `LICENSE`/`COPYING`/`NOTICE`, no manifest `license`; README `License` section explicitly forbids assuming permission |

Additional exact gitlinks at RGX `5f12a38132a50ec9a78350139759fffb1c46a11d`:
`subs/pcre2` = `f454e231fe5006dd7ff8f4693fd2b8eb94333429` (third-party dependency closure and
licence review required before any release).

### Local checkout divergence — observation only, never pins

At observation time the local sibling checkouts were being actively worked on. Git
`rev-list --left-right --count <public>...<local-HEAD>` showed local-only commits (and local
`git status --porcelain --untracked-files=no` showed modified tracked paths):

- `rgx`: local `HEAD` `439b37f8a2bf2a65554d6837b191329660f0c366`, `318` local-only commits over
  public `5f12a381…`, `11` modified tracked paths in worktree.
- `pgen`: local `HEAD` `182d40a3bbd6c08d2ba82eab70575a297bbc5a43`, `16` local-only commits over
  public `69e39420…`, `73` modified tracked paths in worktree.
- `specforge`: local `HEAD` `a7fbe7f6d07cad44aa1f5e0720f10c774154105e`, `172` local-only commits
  over public `d43063d8…`, `31` modified tracked paths in worktree.

These numbers are a bounded observation on 2026-12-25, not live tracking. None of those local
HEADs is a public reproducible release pin.

### Confirmed rights findings and scheduled ownership

1. **RGX's pinned PGEN gitlink (`d9d41c28`) has `MIT` manifest vs `Apache-2.0` root `LICENSE`.**
   PGEN public `69e39420` aligns the manifest to `Apache-2.0` (verified by reading both
   `rust/Cargo.toml` blobs and `git log d9d41c28..69e39420 -- rust/Cargo.toml`). This historical
   mismatch still travels with RGX's pinned submodule and blocks distribution/release claims
   for an artifact shipping that exact PGEN metadata until a **public** RGX pin carries an aligned PGEN gitlink or explicit owner rights clarification. (Follow-up in `SD-G0.3` found that unpublished local candidate commit `439b37f8a2bf2a65554d6837b191329660f0c366` already bumped `subs/pgen` to `69e39420` in commit `bb99d6aefedd9dd3b7007ba273639feaf40004d0`.) Tracked in `upstream/issues/ledger.json` (`PGEN-GITLINK-LIC`); release rights gate `SD-G5.2`.
2. **SpecForge public pin carries no copyright licence and `publish = false` crates.** Exact
   `README.md` `License` text at `d43063d8` (content sha256
   `a780ee131aeef0a3b98ed757de20348c5db050820db9a63e00f6a80657ed813d`):
   > This repository currently has no project-level license file. Do not assume permission to copy,
   > modify, or redistribute the project without authorization from the owner.

   Consequences:
   - EVIDARA must **not** add `specforge`, `specforge-core` or `specforge-conformance` as linked
     Cargo dependencies, vendor their code, or assume modification rights without an explicit
     SpecForge owner licence/grant.
   - Reading public documentation to understand contracts is fine. Prefer **external serialized
     public artifacts** (SourceIR/EvidenceIR JSON produced by SpecForge's own tools) or an
     **application-owner bridge** owned by SpecForge (consistent with `V17-X-01` route B/C and
     avoiding code-level licence contamination). Any corpus/source data reuse has its own
     rights/authorization audit (`SD-G0.9`, `V17-SD-08`).
   - Owner licence clarification (or confirmed external-artifact-only route) is scheduled in
     `SD-G0.9`; release rights closure in `SD-G5.2`.

## 3. Build, toolchain and cold-checkout contract

### Toolchain MSRV gap (measured)

- EVIDARA `rust-toolchain.toml` pins `channel = "1.90.0"`.
- All three upstream public pins (and PGEN's gitlink) declare `rust-version = "1.95"`.
- `python3 scripts/check_upstream_pins.py check` verifies
  `max_msrv=1.95 current_toolchain=1.90.0 msrv_met=false`.
- A `1.95.0` toolchain is already installed on this host (`rustup run 1.95.0 rustc --version`
  -> `rustc 1.95.0 (59807616e 2026-04-14)`).

**Rule:** neutral EVIDARA core development continues without upstream crates on the current
1.90.0 pin. The first owned leaf that links `rgx-core`/`pgen` (or an explicitly authorized
SpecForge crate) bumps `rust-toolchain.toml` to `>= 1.95` and runs
`python3 scripts/check_upstream_pins.py sync-toolchain`, `scripts/run check` and full tests.
Scheduled in `SD-G1.1` (and checked at `SD-G1.6`).

### RGX cold-checkout and PGEN parser bootstrap (from pinned `docs/INTEGRATION.md`)

Content sha256 of `docs/INTEGRATION.md` at `5f12a381`:
`c424e873b6f9e976c5b2954fc618c45eb2d667798f32060dc867df0898ef38c6`.

- Since PGEN commit `0ed2b2ad`, generated parser artifacts are not tracked (`docs/INTEGRATION.md`
  section 5). Upstream's documented flow is:
  - fresh clone with submodules, then `make` / `make bootstrap` (runs PGEN's regex parser
    generation target before Cargo compiles `pgen`);
  - as a consumer submodule: `git submodule update --init --recursive <path>`, then
    `make -C <path> bootstrap` before `cargo build` (`make` is documented idempotent).
- Upstream explicitly states bare cold `cargo build` cannot work without that pre-generation
  step unless PGEN's own `build.rs` self-generates (a PGEN-side change). If EVIDARA later adds
  RGX as a git submodule, the documented `make bootstrap` writes generated build artifacts;
  EVIDARA must never edit tracked submodule files (`AGENTS` submodule black-box rule) and must
  verify the worktree has no tracked modifications after bootstrap.
- Default `rgx-core` features are `["std", "pgen-parser", "jit"]` (Cranelift JIT default-on).
  Embedded scripting/wasm features (`lua`, `javascript`, `rhai`, `wasm`) are optional and off
  unless explicitly enabled and qualified.
- `--no-default-features` builds a **pgen-free recursive-descent reference parser** with less
  syntax (`docs/INTEGRATION.md` section 7). It is a CI-guarded reduced subset, **not** the full
  default engine. EVIDARA may use it only as a separately named/qualified reduced profile or
  test comparator, never as a silent fallback under an unreduced `PURE-RGX` claim.

## 4. Public interfaces under evaluation (contracts, not qualified capabilities)

### RGX (`rgx-core`, Rust path `use rgx_core::...`)

Verified public surface from `rgx-core/src/lib.rs` and the public book at `5f12a381`
(`rgx-core/Cargo.toml` sha256 `c074e254fefd8d1d732834641c5f8cff87a3bad52ad19254cc242e0cc0037cd8`):

- Compilation and matching: `Regex`, `RegexBuilder`, `Regex::compile`, `find`/find-first style
  operations, `CompiledPattern`, `Pattern`, `Engine`, `ExecutionMode`, `MatchResult`,
  `MatchSemantics`, `PartialMatchResult`, `RgxError`, `Match`, `Captures`, `RegexSet`.
- Limits (`book/src/core-api/safety-limits.md`, content sha256
  `d2e140f93155486a1c96f27ea7ca633495d89591bc36758f1d5e009e621e35c3`):
  `set_max_steps` (opcode step budget) and `set_max_backtrack_frames` (backtrack stack depth).
  **Qualification gate:** existence of budget setters does not prove truthful limit reporting
  (`RGX-006` / `LIMIT-STATUS`); `SD-G1.6` tests whether a limit changes returned spans, chosen
  positive matches or collection completeness and how the terminal reason is exposed.
- Typed values (`book/src/host-integration/data-exchange.md`, content sha256
  `148cb6bb4af7667a3c4e196d6dd569acca8ad9da85d1b7b1b3e841924683d927`): `Value`, `ExecContext`,
  `ExecResult`, `VarsBuilder`, `vars!`/`value!` macros.
- Predicate callbacks (`book/src/host-integration/predicate-callbacks.md`, content sha256
  `2fa93e77cbcf0bebd5a472391be7df3d472761aa8e90e01f0d7720283d3f0713`): native callbacks and
  `ExecutionMode`, plus embedded Lua/JS/Rhai/WASM callback mechanisms. EVIDARA's untrusted or
  effectful profile uses native bounded registered callbacks only unless embedded runtimes are
  separately authorized and isolated (`V19-SD-02`). Fault vs rejection (`RGX-008` /
  `EFFECT-STATUS`) is unqualified (`NOT_RUN`).
- Async / suspension (`book/src/host-integration/async-io.md`, content sha256
  `c14beb0daa5e236e9d0fd03a82be9d301640ca1a41e9442ab5f1eba00f14e780`): documented symbols
  `find_first_suspendable`, `MatchOutcome`, `MatchContinuation`, `find_first_async`,
  `ExecContextSnapshot`. All effect/suspension placements are **unqualified** until `SD-G2`
  independently verifies `RGX-001..004`, `007..010` and `RGX-REQ-START` applicability.

### PGEN (`pgen`, package `1.0.0`)

- Role per public README: EBNF-driven parser generation with AST shaping and stimuli/proof
  tooling; integration target for RGX's regex grammar parsing.
- Direct EVIDARA dependency on `pgen` is **optional** (`evidara-pgen` is optional in roadmap
  section 4.2). Ordered-choice parser semantics never prove exhaustive ambiguity alternatives
  (`V15-SD-R03`, `F05` boundary).
- Any direct PGEN integration inherits the untracked `generated/` cold-build prerequisite and
  requires its own licence-consistent pin and build procedure.

### SpecForge (external consumer, not a linked dependency)

Updated G0.9 evidence and peer coordination record: `docs/decisions/reference_specforge_public_seams_and_headroom.md` (owner external-artifact intake licence ruling still pending; use `specforge ... --dry-run` JSON markers and never `validate` as a read-only probe; JSON `schema_version` is `3` at pin `d43063d8`).

- Pipeline from public README: `SourceIR -> EvidenceIR -> SemanticIR -> IntentIR -> .isf`
  adapter; `IntentIR` is product boundary, FSMGen consumes `.isf`.
- Public design documents verified by exact content SHA-256 at `d43063d8` (full map in
  `upstream/pins.json`):
  - `docs/book/src/pipeline/obligation-reading.md`
  - `docs/book/src/pipeline/evidence-failure-modes.md`
  - `docs/book/src/pipeline/evidenceir.md`
  - `docs/book/src/source-to-intent-contract.md`
  - `docs/book/src/reference/extraction-architecture.md`
- Detailed public interface and seam audit is `SD-G0.9` (specifying census, route C/B/A ADR and
  headroom eligibility). Canonical promotion and sealed proof remain SpecForge-owned.

## 5. Dependency update and qualification procedure

Any proposed upstream bump follows this sequence inside an owning task-tree leaf:

1. Record the full commit and tree hash, public reachability evidence, Cargo `Cargo.lock`
   resolution, feature/backend/target matrix, compiler version and licence file hashes in
   `upstream/pins.json`; run `scripts/check_upstream_pins.py` checks.
2. Use the upstream's documented bootstrap/build instructions without modifying tracked
   upstream files; confirm submodule/worktree cleanliness for tracked paths.
3. Run capability probes and independent expected/actual fixtures for the specific profile:
   pure limit/status tests before any `PURE-RGX` claim (`SD-G1.6`); callback/continuation/
   budget/replay tests before any `EFFECT-RGX` claim (`SD-G2`); adapter/schema vectors before
   interop (`SD-G4`).
4. Track confirmed defects and missing capabilities in self-contained directories under
   `upstream-reports/<upstream>/<issue-id>/` (task-tree-owned, benign synthetic minimal repro,
   exact pin/config, expected vs actual) plus the `SD-G0.3` evidence ledger. Notify upstream via
   the established channel (REASONBRAID when reachable/appropriate, else approved issue
   process), record acknowledgement/tracking IDs and never file duplicates for acknowledged
   reports.
5. On maintainer delivery of a candidate fix, pin the exact candidate artifact and verify the
   original case plus regression/status/target matrix before promoting from `REPORTED_FIXED`
   to `CANDIDATE_VERIFIED` or `DOWNSTREAM_VERIFIED` (`V18-P-01`).

### Candidate checked-search contract and tracking updates (`SD-G0.3`)

Read-only inspection of immutable local commit object `439b37f8a2bf2a65554d6837b191329660f0c366`
(318 local-only commits over public `5f12a381`; `docs/tasks/EVD-REPORTS.md` and
`docs/tasks/EFFECT-CONTRACT.md` absent on public `5f12a381`, `git cat-file -e` `rc=128`) found
that the roadmap's three open tracking questions are **already tracked and implemented on that
unpublished candidate**, so EVIDARA sent no duplicate bug/feature filings:

- The ten outside reports carry official upstream IDs `RGX-EVD-001`..`RGX-EVD-010` and are owned
  by upstream tree `EVD-REPORTS` plus `EFFECT-CONTRACT` (content sha256s in
  `upstream/issues/ledger.json`). Original extracted files were found in the local ignored
  `tmp/inbox-bugreports/rgx-bug-reports` directory and adopted **byte-identically** (36 files)
  at `upstream-reports/rgx/`.
- 004 is `EVD-REPORTS.2` (commit `b7a07189f905969094dfa28d355ba1006a9d5eed`, `try_resume`,
  decision 0016). 010 is `EVD-REPORTS.3` (commit `2a73dd4b9938ff7b827a28029cb9ad7fa64a42a1`).
  The offset/all-match suspendable gap is `EVD-REPORTS.4` (decision 0019, commits `914a2a6…`,
  `69c23fa…`, `e7aa1b6…`) adding `Search::find_suspendable` under search start/options,
  `Search::after(found)`, `Search::find_async` and `find_all_async`. These exact signatures are
  absent on public `5f12a381` (`git grep` for `pub fn try_resume` / `pub fn find_suspendable`
  returned `rc=1`).
- `SearchError` and `SearchLimit` live at `rgx-core/src/error.rs:44` and are re-exported from
  `rgx-core/src/lib.rs:161` on candidate `439b37f8`. Decision 0018
  (`docs/decisions/0018-checked-searches-report-how-a-search-ended.md`, content sha256
  `ac0d822a9dc99c9837fa50ee1ccdd951b41f4ba390eca2860062903837ca94e5`) defines non-exhaustive
  `SearchError` variants `CodeBlock { message, at }`, `Limit { limit, start }` (with `SearchLimit`
  `Steps`, `BacktrackFrames`, `TrailEntries`, `RecursionDepth`), `RecursionLoop { at }` and
  `Aborted { at }`.
- **Critical adapter rule (`LIMIT-STATUS` / `EFFECT-STATUS`):** on candidate `439b37f8`, checked
  `try_find`, `try_is_match`, `try_captures`, `try_find_iter`, `try_replace_all` and
  `try_find_first_partial` return `Result<…, SearchError>` and stop at the first limit/error/
  loop/abort. Legacy non-`try_*` searches **keep** their documented limit/recursion scanning
  behavior (decision 0018 changed code-block `Error` on present searches to end the search with
  no match, not to a returned error). EVIDARA's RGX adapter must therefore use and qualify the
  checked APIs for any limit/error-sensitive claim and never treat legacy `None` as proof of
  limit-free absence. Every downstream row in the ledger is `NOT_RUN` until EVIDARA runs its
  own oracle tests.
- **Publication cadence:** upstream `docs/tasks/RGX-PUBLICATION.md` records a maintainer-controlled
  **500-commit push cadence** (currently 318 local-only commits since public tip). GitHub Issues
  on `rdje/rgx` returned `[]` (`gh issue list --repo rdje/rgx --state all`, `rc=0`). Candidate
  fixes and licence/gitlink alignment are experimental candidate evidence only; public release
  profiles still require a public reproducible pin.

Machine-checked ledger and generated human view: `upstream/issues/ledger.json` and
`upstream/issues/LEDGER.md`, verified by `python3 scripts/check_issue_ledger.py check` (part of
`scripts/run check`). Original bundle runner scripts are **not** run against shared sibling
checkouts (see `upstream-reports/README.md` for containment rules).
