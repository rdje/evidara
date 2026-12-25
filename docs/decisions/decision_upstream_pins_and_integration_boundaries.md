# Upstream pin selection, rights boundaries and MSRV policy

- **Type:** `decision`
- **Date:** `2026-12-25`
- **Status:** `active`
- **Owner / source:** `SD-G0.2` measured read-only audit of public git objects and manifests (V17-P-01, V17-SD-08, V18-P-01, V18-SD-03)

## The fact / decision

EVIDARA pins contracts to immutable public full commits (`upstream/pins.json`), treats local upstream worktrees only as non-authoritative observations, keeps neutral core builds free of upstream crates on Rust 1.90.0 until an owned adapter leaf bumps the toolchain to `>= 1.95`, and forbids linking or copying SpecForge source at public `d43063d8` (which explicitly grants no licence) without an owner grant.

## Why

Measured on 2026-12-25:
- Public `refs/heads/main` tips were RGX `5f12a38132a50ec9a78350139759fffb1c46a11d` (matching the historical reviewer pin and `subs/pgen` gitlink `d9d41c28dca86dd9ec4a6f3668c3a8c71cecf97d`), PGEN `69e3942085b09e7dbcd37cf2963dfbbcb2b47a03` and SpecForge `d43063d828c111aa2aa90fe90f78bf8566c877d7`. Local sibling checkouts sat at unpublished commits with hundreds of local-only commits (RGX 318, SpecForge 172, PGEN 16 over respective public tips) and dirty tracked worktrees.
- RGX's pinned PGEN gitlink declares `license = "MIT"` while carrying an Apache-2.0 root `LICENSE`; PGEN public main `69e39420` already aligns the manifest to `Apache-2.0`.
- SpecForge's pinned `README.md` License section states there is no project-level license file and not to assume copy/modify/redistribute permission; crates declare `publish = false` and no `license`.
- RGX, PGEN and SpecForge all declare `rust-version = "1.95"` versus EVIDARA's `1.90.0` toolchain (a `1.95.0` toolchain is installed on the host).
- PGEN generated parsers are untracked; RGX's pinned `docs/INTEGRATION.md` requires `make bootstrap` before Cargo build for default `pgen-parser` builds, and describes `--no-default-features` as a reduced-syntax reference parser.

## How to apply

- Validate pin/licence/MSRV metadata offline with `python3 scripts/check_upstream_pins.py check` (run in `scripts/run check`); refresh computed MSRV fields only via `sync-toolchain` after changing `rust-toolchain.toml` in an owned leaf.
- Bump `rust-toolchain.toml` to `>= 1.95` in the first leaf linking `rgx-core` or `pgen`, using documented bootstrap without tracked submodule edits; never silently substitute `--no-default-features` reduced syntax or a reference engine under a full RGX claim.
- Block production rights claims for PGEN `d9d41c28` metadata until upstream PGEN gitlink alignment or documented owner rights clarification (tracked in `SD-G0.3` and `SD-G5.2`).
- Use external serialized SpecForge artifacts or a SpecForge-owned bridge for SpecForge work unless the owner grants an explicit licence (tracked in `SD-G0.9`).
