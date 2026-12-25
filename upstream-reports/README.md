# Upstream bug reports root (`V17-P-01`, `V18-SD-03`)

## What is here

`rgx/` is a **byte-identical, mode-preserved adoption** of the original 36-file review report
bundle found in the local read-only RGX checkout's ignored scratch directory
`tmp/inbox-bugreports/rgx-bug-reports` (referenced by upstream `docs/tasks/EVD-REPORTS.md` at
unpublished commit `439b37f8a2bf2a65554d6837b191329660f0c366`).

- Per-issue directories: `rgx/bug-reports/rgx/RGX-EVD-001-.../` through
  `RGX-EVD-010-.../`, each containing the original `REPORT.md`, `repro.rs` and `actual.log`.
- Original bundle-level files (`README.md`, `ADDITIONAL-OBSERVATIONS.md`, `environment.txt`,
  `run_all.sh`, `logs/`) are preserved in place so original relative links resolve.
- `../upstream/issues/archive-manifest.json` records every original relative path, byte size,
  SHA-256, file mode and a canonical tree digest. `../upstream/issues/ledger.json` links each
  ledger item to its directory. Neither original file contents nor filenames were edited.
- The original zip file `rgx-bug-reports.zip` itself was **not** found; no zip SHA-256 is
  claimed. File-level digests of the extracted copy are verified by
  `python3 scripts/check_issue_ledger.py check`.

## Execution safety (read before running any original script)

The original `rgx/run_all.sh` copies `repro.rs` files into a target checkout's
`rgx-core/examples/`, compiles them and deletes them on exit, and writes its build log under
`${TMPDIR:-/tmp}`. EVIDARA agents therefore **must not run `run_all.sh` directly against a
shared sibling checkout** (other repositories are strictly read-only, and scratch must stay on
the repository volume under `target/`).

Likewise, `RGX-EVD-005`'s reproduction exercises deep recursion that aborts a process when the
defect is present (`containment_required=true` in the ledger). Any future downstream run must:

1. Run against an **EVIDARA-owned isolated copy/worktree** (never a peer's active checkout) on
   the same filesystem, with `TMPDIR` and `CARGO_TARGET_DIR` inside that isolated workspace's
   ignored `target/` directory, `CARGO_HOME` project-local per `DATA` locality rules, and bounded
   jobs.
2. Isolate each case in a subprocess with timeout and memory guards so a stack overflow or hang
   cannot take down the harness or peer work.
3. Record exact commit/tree/lock digests, toolchain, features, debug/release mode and command
   output digest before promoting any ledger row out of `NOT_RUN`.
