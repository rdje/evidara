# BOOTSTRAP: this project's bootstrap from the bedrock template

## Metadata

- Tree ID: `BOOTSTRAP`
- Status: `done`
- Roadmap lane: project setup
- Created: `2026-12-25`
- Owner: repo-local workflow

## Goal

Record the one-time initialisation of this copy of bedrock (bedrock-scaffold 1.1.8) into project `evidara`
(title "evidara", work-unit prefix `EVIDARA`), performed by `scripts/bootstrap.sh evidara`, with the
evidence that run measured — so the first commit of this project passes the same gates every later
commit will.

## Non-Goals

- This tree does not describe the project's roadmap. Seed that tree from `ROADMAP.md`.

## Task Tree

- ID: `BOOTSTRAP.1`
  Status: `done`
  Goal: de-template, install the selected packs (rust,mdbook), record the identity, install the hooks, regenerate the Knowledge Map, judge the staged first commit.

  ### Acceptance Checklist (enforced by `TASK-ACCEPTANCE`)

  - [x] **ROOT CAUSE (WHY + WHERE)** — a copy of bedrock carries the template's maintainer files, its live-doc
    history and the starter's placeholder name: `ls MAINTAINING.md` → present before this run (`rc=0`),
    absent after (`rc=2`); the de-template step removed them; packs installed: rust,mdbook. rust pack: crate renamed: `grep -c '^name = "app"' crates/app/Cargo.toml` → `1` before, `0` after (`rc=1`, grep's no-match status); `grep -c '^name = "evidara"'` → `1` (`rc=0`). rust pack: `cargo metadata --no-deps` → valid workspace (`rc=0`). mdbook pack: `grep -c "^title = \"evidara\"" docs/book/book.toml` → `1` (`rc=0`).
  - [x] **ADDRESSED (verified)** — identity written: `sed -n 's/^name = //p' .bedrock/project` → `evidara`
    (`rc=0`); hooks installed: `git config core.hooksPath` → `.githooks` (`rc=0`); the Knowledge Map
    regenerated; the enforcer over the STAGED index with this commit's subject: `scripts/check_doctrines.sh --message <subject>` → `=== all doctrines green ===` (`rc=0`), over 85 staged path(s).
  - [x] **NO REGRESSION** — the same enforcer is the pre-commit and commit-msg hook, so the first commit is
    judged again by `scripts/check_doctrines.sh` exactly as measured here (`rc=0` expected; `scripts/gate`
    re-runs it anytime); 85 path(s) staged, all written by this run.

## Current Frontier

| Order | Leaf | Status | Why next |
| --- | --- | --- | --- |
| — | `BOOTSTRAP.1` | `done` | the bootstrap itself; nothing further belongs here — seed your first real tree from `ROADMAP.md` |

## Commit Log

| Leaf | Commit subject or reference | Notes |
| --- | --- | --- |
| `BOOTSTRAP.1` | `EVIDARA-BOOTSTRAP-0001 (leaf BOOTSTRAP.1): bootstrapped from bedrock` | the first commit |
