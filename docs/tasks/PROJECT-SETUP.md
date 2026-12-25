# PROJECT-SETUP: Align scaffold landing surfaces and build metadata with EVIDARA

## Metadata

- Tree ID: `PROJECT-SETUP`
- Status: `done`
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
  Status: `done`
  Goal: Replace remaining starter-facing scaffold surfaces and stale lock metadata so the repository presents EVIDARA accurately and checks run without dirtying tracked files.
  Children: `PROJECT-SETUP.1`

- ID: `PROJECT-SETUP.1`
  Status: `done`
  Goal: Align lockfile, landing page, book intro and cleanup record. Sync `Cargo.lock` package name with the bootstrapped crate (`app` -> `evidara`).
  Acceptance: Sync `Cargo.lock` package name with the bootstrapped crate (`app` -> `evidara`).; Rewrite `README.md` within `README_POLICY.md` caps for EVIDARA's mission, boundaries and documentation map.; Update `docs/book/src/introduction.md` so the user guide distinguishes planned roadmap contracts from implemented behaviour.; Ignore editor swap files in `.gitignore`, seed `docs/ARTIFACT_CLEANUP.md`, and record current starter/scaffold locations in `knowledge-map/subsystems.md`.; Run safe local build-scratch cleanup and `scripts/run check`.
  Verification: focused setup checks and `scripts/run check` plus `scripts/run docs` green; evidence in checklist below.
  Commit: `EVIDARA-SETUP-0002 (leaf PROJECT-SETUP.1)`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [x] **REPRODUCE / ISSUE** — bootstrap renamed `crates/app/Cargo.toml` to `evidara` but left `Cargo.lock` at `app`, so every `scripts/run check` dirtied a tracked file; `README.md` and the book intro still described bedrock, and `docs/ARTIFACT_CLEANUP.md` was missing.
  - [x] **ROOT CAUSE (WHY + WHERE)** — `grep -n '^name =' Cargo.lock crates/app/Cargo.toml` -> `Cargo.lock:6:name = "app"` and `crates/app/Cargo.toml:3:name = "evidara"`; baseline `scripts/run check` then `git diff --exit-code Cargo.lock` -> `rc=0` for check and `rc=1` for clean-lock check; `head -1 README.md` -> `# bedrock — a project discipline-spine template` (`rc=0`). Root cause is incomplete starter metadata sync in `Cargo.lock` and uncustomized pack landing files, located at `Cargo.lock:6`, `README.md:1` and `docs/book/src/introduction.md:1`.
  - [x] **FIX** — synced `Cargo.lock` package name via Cargo metadata resolution, rewrote `README.md` within README_POLICY caps, rewrote `docs/book/src/introduction.md` with honest G0 status and authority boundaries, ignored swap files in `.gitignore`, added `docs/ARTIFACT_CLEANUP.md` after local incremental/deps cleanup, updated `knowledge-map/subsystems.md`, and marked `PROJECT-SETUP` done with next frontier `SD-G0.1`.
  - [x] **ADDRESSED (verified)** — `scripts/run check` after lock sync -> `Cargo.lock` sha256 unchanged across check (`rc=0`, `before == after`); `grep -n "^name =" Cargo.lock` -> `6:name = "evidara"` (`rc=0`); README caps `79` lines / `4685` bytes <= `300` / `16384` (`rc=0`).
  - [x] **NO REGRESSION** — `scripts/run check` -> `test result: ok. 1 passed; 0 failed` (`rc=0`); `scripts/run docs` -> `HTML book written` (`rc=0`). Full doctrine enforcer runs in pre-commit and commit-msg hooks.
  - [x] **LOCKSTEP** — `README.md`, `docs/book/src/introduction.md`, `docs/ARTIFACT_CLEANUP.md`, `knowledge-map/subsystems.md`, `docs/TASK_TREE.md` and `MEMORY.md` updated together; no pack logic or governed scripts changed so book coverage of spine gates is unchanged.

- ID: `PROJECT-SETUP.2`
  Status: `done`
  Goal: Correct README command descriptions and stop session handoff from flagging the managed ReasonBraid listener as killable project work.
  Acceptance: README describes `scripts/run check` and `scripts/handoff` accurately and links `README_POLICY.md`; `scripts/handoff` prints `handoff: OK` while the ReasonBraid listener stays running; `scripts/run check` passes.
  Verification: `scripts/handoff` OK with listener running; `scripts/run check` and `scripts/run docs` green.
  Commit: `EVIDARA-SETUP-0003 (leaf PROJECT-SETUP.2)`

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE` — one per leaf, INSIDE the leaf)

  - [x] **REPRODUCE / ISSUE** — after `rb mailbox join`, `scripts/handoff` reported `handoff: 2 project-owned process(es) STILL RUNNING` (`rc=1`) for `rb mailbox listener supervise` and `rb mailbox listener run` and instructed killing them; killing a managed peer listener would break cross-project mail delivery. `README.md` `scripts/run check` comment still listed only cargo fmt/clippy/test after register/pin/ledger/codec checks were added.
  - [x] **ROOT CAUSE (WHY + WHERE)** — `lsof -p <listener-pids>` showed open non-cwd lock/control handles under repo `.reasonbraid-cli/` (`state.lock` etc., `rc=0`), which `scripts/check_no_background_jobs.sh` treats as blocking via its `h > 0` arm (`lsof` non-cwd handle count); the script reads session-exclusion globs from `.doctrine/handoff_ignore` (`grep` in script lines 98–104) and bedrock's file did not include ReasonBraid listeners. Separately, bootstrap commit `ef8601a` itself proved two upstream template gaps (`git show ef8601a:README.md` -> `# bedrock — a project discipline-spine template`; `git show ef8601a:Cargo.lock` -> `name = "app"`).
  - [x] **FIX** — appended `*rb mailbox listener*` with explanatory comments to `.doctrine/handoff_ignore` (the seam designed for session processes holding repo handles/cwd, not build jobs); updated `README.md` layout and command comments while keeping the `README_POLICY.md` link; opened, executed and closed child leaf `PROJECT-SETUP.2` without touching `done` leaf `.1`.
  - [x] **ADDRESSED (verified)** — before: `scripts/handoff` exited `rc=1` citing 2 listener processes; after: `scripts/handoff` -> `handoff: OK — resumable from the repository alone` (`rc=0`) while `ps` still shows both rb listener processes alive (`rc=0`); README under caps and all backticked repo links exist (`python3` link check `missing=0`, `rc=0`).
  - [x] **NO REGRESSION** — `scripts/run check` (`rc=0`) and `scripts/run docs` (`rc=0`); `.doctrine/handoff_ignore` patterns tested only against process command lines by the existing census; full doctrine enforcer runs in commit hooks.
  - [x] **LOCKSTEP** — `README.md`, `.doctrine/handoff_ignore`, this tree, `docs/TASK_TREE.md` and `MEMORY.md` updated; upstream template bug report sent via ReasonBraid to bedrock peer (message receipt recorded in task/decision evidence after send).

## Current Frontier

| Order | Leaf | Status | Why next |
| --- | --- | --- | --- |
| — | `PROJECT-SETUP.2` | `done` | README check descriptions and ReasonBraid listener handoff exclusion verified; active work remains `SD-G0.5`. |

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
| `2026-12-25` | `PROJECT-SETUP.1` | `scripts/run check`, `scripts/run docs`, doctrine enforcer | green (`rc=0`) |
| `2026-12-26` | `PROJECT-SETUP.2` | `scripts/handoff` with rb listener alive, `scripts/run check`, `scripts/run docs` | green (`rc=0`) |

## Commit Log

| Leaf | Commit subject or reference | Notes |
| --- | --- | --- |
| — | tree seeded in roadmap adoption commit | documentation-only |
| `PROJECT-SETUP.1` | `EVIDARA-SETUP-0002 (leaf PROJECT-SETUP.1): align scaffold landing surfaces with EVIDARA` | lockfile, README, book intro, cleanup record and frontier handoff |
| `PROJECT-SETUP.2` | `EVIDARA-SETUP-0003 (leaf PROJECT-SETUP.2): fix README check description and ignore rb listener in handoff` | README check comments, rb listener glob in handoff_ignore |

## Changelog

- `2026-12-25`: Created task tree from `ROADMAP.md` (product v1.7, portfolio alignment v1.9).
- `2026-12-25`: `PROJECT-SETUP.1` completed; tree closed and frontier handed to `SD-G0.1`.
- `2026-12-26`: `PROJECT-SETUP.2` closed: README command descriptions corrected and managed ReasonBraid listener excluded from kill-list handoff census via `.doctrine/handoff_ignore`.
