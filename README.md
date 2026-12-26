# EVIDARA — semantic document interpreter

**EVIDARA** is a Rust research and product project for turning ambiguous documents into typed,
source-grounded interpretation proposals whose decisions, alternatives and evidence can be
independently inspected. It is a domain-neutral semantic engine, not a SpecForge plugin, a
general constraint solver or an application proof authority.

**Current status:** early design (`SD-G0`) — no extraction, RGX, SpecForge, benchmark or
production capability is implemented or claimed yet. `crates/app` is still the bootstrap
starter binary until `SD-G1` replaces it. The controlling design is `ROADMAP.md` (standalone
product **v1.7**, aligned to consolidated portfolio **v1.9**); every planned requirement row
starts `PLANNED / NOT_RUN` until independently verified evidence closes it.

## Product boundaries

- **EVIDARA** owns immutable source/view mapping, typed interpretation candidates and
  derivations, explicit precision and completeness/coverage status, deterministic local
  validators, bounded read-only effect governance and reproducible evidence proposals.
- **RGX** remains the primary pattern engine for RGX-backed profiles; `PGEN` is optional for
  structural grammars. Public interfaces only, pinned revisions, and independent
  `LIMIT-STATUS` / `EFFECT-STATUS` qualification before affected production claims.
- **SpecForge** is the preferred first industrial research partner and owns canonical
  `EvidenceIR` promotion, proof verification and admission. EVIDARA emits non-authoritative
  proposals or sidecars; S1 shadow, S2 opt-in and S3 deployment qualify separately.
- **CONSILIX** is an optional independent exact reconciler for constrained candidate models.
  EVIDARA works without it; partial candidate envelopes never imply completeness or uniqueness.
- **Two independent validation lanes:** engineering obligations (SpecForge partner) and
  itemized receipts (anti-specialization domain), both through the same neutral core. Broad
  two-domain claims require both lanes to qualify; narrow profiles release independently.
- Deferred portfolio D-series projects (`BRANCHORA`, `ORDIVIA`, `PATRYX`, `MORPHARA`) are
  inactive and non-blocking.

## Six evidence gates

Gates close on reviewed subcriteria for each claimed profile, never on timelines:

1. `SD-G0` — falsifiable research design, machine-readable requirement register, contracts,
   threat/rights plan and bounded non-qualifying feasibility spike.
2. `SD-G1` — deterministic pure core, exact canonical codec, source mapping, pack compiler,
   candidate DAG, local validators, reference oracle and read-only CLI/review surface.
3. `SD-G2` — optional effectful/suspension integration with qualified limit and effect status,
   branch isolation, cancellation and journal replay.
4. `SD-G3` — selective resolution and matched `INT-*` / `APP-*` evaluation on frozen splits,
   plus optional SpecForge S1 shadow and owner-approved S2.
5. `SD-G4` — versioned tuple-preserving producer envelopes and noncircular reconciler
   interoperability; exhaustive claims require proved provider closure.
6. `SD-G5` — profile-scoped production qualification, reproducible public-pin packaging,
   rights/security/operations hardening and rollback evidence.

## Repository layout

- `ROADMAP.md` — controlling product design (design authority); execution status lives in `requirements/register.json`.
- `docs/tasks/` and `docs/TASK_TREE.md` — executable task trees and active frontier.
- `crates/app/` — Rust workspace member (currently the starter binary).
- `docs/book/` — mdBook user guide (`scripts/run docs`).
- `docs/decisions/` — durable architecture and project decisions (layer C memory).
- `requirements/register.json` — single execution/evidence store (derived views in `requirements/`); `conformance/` holds canonical codec and pack-plan vectors.
- `upstream-contract.md`, `architecture.md`, `upstream/pins.json` and `upstream/issues/LEDGER.md` — pinned upstream interfaces, rights/toolchain facts, architecture and issue ledger.
- `AGENTS.md`, `COMMIT.md`, `DOCTRINE_ENFORCEMENT.md` — contribution and discipline spine.

## Build and checks

Prerequisites: Rust toolchain pinned in `rust-toolchain.toml` (`1.90.0` with rustfmt and
clippy) and `mdbook` for the book. Activate git hooks once per clone with
`git config core.hooksPath .githooks` (or `scripts/bootstrap.sh --contributor`).

```bash
scripts/run check   # Rust fmt/clippy/tests + register, pin, ledger and codec vector checks
scripts/run test    # workspace tests
scripts/run docs    # build docs/book
scripts/gate        # repository doctrine gate
scripts/handoff     # session-end background-job, clean-tree and pointer check
```

This landing page follows [`README_POLICY.md`](README_POLICY.md) (line and byte caps).

## Licence

The repository spine is licensed under LGPL-2.1-or-later (`LICENSE`); seed files are 0BSD
where stated in `NOTICE`. Third-party dataset and upstream code redistribution rights are
audited separately before any release or external fixture import.
