# PROJECT-SETUP: Align scaffold landing surfaces and build metadata with EVIDARA

## Metadata

- Tree ID: `PROJECT-SETUP`
- Status: `active`
- Roadmap lane: `repository setup after bootstrap`
- Created: `2026-12-25`
- Owner: repo-local workflow (role assignments and independent approvers tracked in the G0 register; no person names invented)

## Goal

Replace remaining starter-facing scaffold surfaces and stale lock metadata so the repository presents EVIDARA accurately and checks run without dirtying tracked files.

## Non-Goals

- Do not implement EVIDARA interpretation semantics; those belong to the SD gate trees.
- Do not choose a new product licence or raise README/MEMORY size caps.

## Acceptance Criteria

- `scripts/run check` leaves `Cargo.lock` unchanged and passes.
- `README.md` and the mdBook introduction describe EVIDARA's mission, current unimplemented status and canonical documentation links within policy caps.
- `scripts/handoff` passes at clean committed checkpoints.
- Focused validation passes per slice; `scripts/run check` and doctrine gates pass before each commit; broader CI runs before push.

## Task Tree

- ID: `PROJECT-SETUP`
  Status: `active`
  Goal: Replace remaining starter-facing scaffold surfaces and stale lock metadata so the repository presents EVIDARA accurately and checks run without dirtying tracked files.
  Children: `PROJECT-SETUP.1`

- ID: `PROJECT-SETUP.1`
  Status: `pending`
  Goal: Align lockfile, landing page, book intro and cleanup record. Sync `Cargo.lock` package name with the bootstrapped crate (`app` -> `evidara`).
  Acceptance: Sync `Cargo.lock` package name with the bootstrapped crate (`app` -> `evidara`).; Rewrite `README.md` within `README_POLICY.md` caps for EVIDARA's mission, boundaries and documentation map.; Update `docs/book/src/introduction.md` so the user guide distinguishes planned roadmap contracts from implemented behaviour.; Ignore editor swap files in `.gitignore`, seed `ARTIFACT_CLEANUP.md`, and record current starter/scaffold locations in `knowledge-map/subsystems.md`.; Run safe local build-scratch cleanup and `scripts/run check`.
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
| 1 | `PROJECT-SETUP.1` | `pending` | Sync `Cargo.lock` package name with the bootstrapped crate (`app` -> `evidara`). |

## Decisions

- `2026-12-25`: Tree seeded from roadmap product v1.7 (aligned to portfolio v1.9). Subcriteria close independently; `N/A` requires a recorded reason and owner review, never an implied pass.

## Open Questions

- Concrete person/team reviewers, external dataset authorization and upstream maintainer responses are assigned or obtained during SD-G0; none are invented here.

## Blockers

- See `ROADMAP.md` section 4.9 and the G0 dependency ledger for upstream LIMIT-STATUS, EFFECT-STATUS, continuation and F05 prerequisites. Unaffected neutral work proceeds.

## Verification Log

| Date | Leaf | Checks | Result |
| --- | --- | --- | --- |
| `2026-12-25` | tree setup | seeded from roadmap | PLANNED / NOT_RUN |

## Commit Log

| Leaf | Commit subject or reference | Notes |
| --- | --- | --- |
| — | tree seeded in roadmap adoption commit | documentation-only |

## Changelog

- `2026-12-25`: Created task tree from `ROADMAP.md` (product v1.7, portfolio alignment v1.9).
