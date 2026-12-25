# Upstream pins, rights and integration boundaries

EVIDARA consumes upstream engines and application contracts through **public interfaces,
immutable full commit pins and independent conformance tests**. Upstream repositories are
read-only. Exact pins, tree hashes, content SHA-256 digests and machine-checked licence/MSRV
facts live in `upstream/pins.json` (root `upstream-contract.md` explains them in prose).

## Verified baseline on 2026-12-25

- **RGX:** public `main` observed at `5f12a38132a50ec9a78350139759fffb1c46a11d` (the same full
  commit abbreviated as `5f12a381` in the roadmap). Its `subs/pgen` gitlink is
  `d9d41c28dca86dd9ec4a6f3668c3a8c71cecf97d`. Default `rgx-core` features are `std`,
  `pgen-parser` and `jit`; `rgx-core` declares version `0.1.0` and `Apache-2.0`.
- **PGEN:** public `main` is newer at `69e3942085b09e7dbcd37cf2963dfbbcb2b47a03` and declares
  `Apache-2.0`. The older `d9d41c28` gitlink pinned by RGX declares `MIT` in `rust/Cargo.toml`
  while shipping an Apache-2.0 root `LICENSE` — an unresolved licence-metadata inconsistency
  on that exact gitlink, tracked as a release-rights blocker and upstream follow-up item.
- **SpecForge:** public `main` observed at `d43063d828c111aa2aa90fe90f78bf8566c877d7`. Its
  crates are `publish = false` with no `license` field and there is no root licence file; its
  README explicitly says not to assume permission to copy, modify or redistribute. EVIDARA
  therefore does not link or copy SpecForge code without an explicit owner licence, and prefers
  external serialized public artifacts plus an application-owner bridge.
- **Toolchain:** all three upstream pins declare Rust `1.95`; EVIDARA currently pins `1.90.0`.
  Neutral core work continues without upstream crates; the first adapter leaf linking them
  bumps `rust-toolchain.toml` to `>= 1.95` (`1.95.0` is installed locally) and re-runs checks.

## Why local checkouts are not pins

At observation time, sibling checkouts for RGX, PGEN and SpecForge were ahead of their public
branches by unpublished commits and contained modified tracked files from other ongoing work.
EVIDARA reads pinned interfaces with `git show <commit>:<path>` at immutable commits, never by
assuming a local dirty worktree represents public upstream.

## Cold build and reduced-feature honesty

PGEN's generated parser sources are not tracked. RGX's pinned `docs/INTEGRATION.md` documents
`make bootstrap` before Cargo build (writing generated build artifacts), and warns that a
plain cold `cargo build` fails without it. The `--no-default-features` build uses a reduced
recursive-descent parser supporting less syntax; it is a comparator or explicitly reduced
profile, never a silent substitute for the full default RGX engine.

Capabilities documented in public books (step/backtrack limits, callbacks, typed values and
suspend/resume types) remain **unqualified** until EVIDARA runs its own independent
`LIMIT-STATUS`, `EFFECT-STATUS` and continuation/coverage tests on an exact pinned build.
