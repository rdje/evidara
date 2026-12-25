# Packaging metadata tracking: PGEN gitlink licence mismatch on public RGX pin

Status: **confirmed by EVIDARA on public baseline; already fixed on unpublished local candidate
commit `439b37f8a2bf2a65554d6837b191329660f0c366` via PGEN gitlink bump to `69e39420…`; public
release-rights blocker remains until a public RGX pin carries the fixed gitlink.**

## Observed fact and minimal read-only reproduction

- Public RGX `main` `5f12a38132a50ec9a78350139759fffb1c46a11d` has `subs/pgen` gitlink
  `d9d41c28dca86dd9ec4a6f3668c3a8c71cecf97d`.
- At that exact PGEN commit, `rust/Cargo.toml` declares `license = "MIT"` while root `LICENSE`
  is Apache License 2.0 text (sha256
  `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4`).
- Read-only reproduction (writes nothing to any repository; exits 0 when `--expect` matches):
  `python3 scripts/reproduce_pgen_gitlink_license.py <public-rgx-clone> --pgen-repo <public-pgen-clone> --commit 5f12a38132a50ec9a78350139759fffb1c46a11d --expect mismatch`
  (Two clones are needed because a gitlink SHA names an object in the submodule repository's object store, not the superproject's. `d9d41c28` is verified as an ancestor of public PGEN `69e39420`, so ordinary public clones of both repositories contain every baseline object without any submodule fetch.).
- Candidate commit `439b37f8a2bf2a65554d6837b191329660f0c366` has `subs/pgen` gitlink
  `69e3942085b09e7dbcd37cf2963dfbbcb2b47a03` (bump commit `bb99d6aefedd9dd3b7007ba273639feaf40004d0`),
  whose `rust/Cargo.toml` declares `Apache-2.0` matching the same root `LICENSE` sha256.
  Run with `--commit 439b37f8a2bf2a65554d6837b191329660f0c366 --pgen-repo <pgen-clone> --expect consistent`
  -> exit 0 (candidate commit is local-only today, so requires a checkout holding that commit; baseline needs only public clones).

## Why no new PGEN bug filing and no redundant bump request

PGEN already corrected its manifest on public `main` and RGX's local main already bumped its
`subs/pgen` gitlink. Filing a new PGEN licence bug or asking RGX to perform the already-made
bump would be duplicate noise. The actual downstream dependency is **RGX publishing a public
commit containing this gitlink** (upstream `RGX-PUBLICATION.md` records a 500-commit push
cadence controlled by the maintainer).

## Closure rule

Close only when `upstream/pins.json` records a public reproducible RGX commit whose `subs/pgen`
gitlink resolves to a licence-consistent PGEN commit, verified by the read-only script, and all
other PGEN packaging/SBOM checks for the release pass (`SD-G5.2`).
