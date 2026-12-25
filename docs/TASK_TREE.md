# Task-Tree Workflow

This document defines the repo-local task-tree workflow. A step-by-step setup guide is in
[TASK_TREE_README.md](TASK_TREE_README.md). Individual trees live under
[`tasks/`](tasks/); the leaf template is [`tasks/TEMPLATE.md`](tasks/TEMPLATE.md).

## Purpose

Use a task tree when a top-level task is too broad to finish safely as one signoff-quality
slice, or when it is expected to discover subtasks over time. The tree owns the recursive
breakdown, current frontier, acceptance criteria, blockers, decisions, validation, and
completion evidence for one top-level task — so the project survives a lost session and
continuity holds across sessions, machines, and harness switches.

The tree is not a second roadmap. `ROADMAP.md` states the high-level direction; a task tree
owns the disciplined execution of one lane of it. Roadmap product version is **v1.7**
(aligned to consolidated portfolio **v1.9**); stable `V15`–`V19` prefixes identify originating
portfolio contract versions, not product releases.

## Code-change doctrine (binding, non-negotiable)

**It is strictly forbidden to change any governed path unless a task-tree leaf owns the change
in the same commit.** Every path is governed except documentation (Markdown, text, licence files,
images, and what `.doctrine/docs_paths.txt` declares): sources in any language, build files, the
hooks and workflows, `.doctrine/`, generated artifacts, anything altering behaviour. Before
touching one, a leaf must exist that owns the change (create/extend a tree, or add a leaf); the
commit subject names it, `(leaf <TREE-ID>.<n>)`, and the leaf's section gains that commit's row
and evidence. The leaf — its goal, acceptance, verification, and commit — is the unit of
traceability. Enforced by `scripts/check_task_tree_ownership.sh` and
`scripts/check_task_acceptance.sh` at commit time and per commit in CI.

## Leaf lifecycle (statuses)

`proposed` → `pending` → `active`/`in_progress` → `done`. A leaf is `done` only when its
acceptance criteria are met, verification is recorded, and it is committed via `COMMIT.md`.
Mark `blocked` (with the blocker named) rather than leaving a stalled leaf `active`.

## The pivot rule

**Do not pivot to a different task-tree while the repo is dirty.** The repo is
handoff-ready only when the tree is clean (no modified/untracked work except the task-tree
file itself). Finish the current leaf and get the repo clean before switching — even if
asked to pivot immediately. The guarantor of repo integrity holds this line.

## Commit traceability

Each slice uses a work-unit id in the commit subject (e.g. `EVIDARA-G0-0001`). When the
slice belongs to a leaf, the subject also names the leaf ID (e.g. `EVIDARA-SETUP-0002 (leaf
PROJECT-SETUP.1): …`), so the slice id and the tree node coexist on the same commit. An open leaf
may own several commits; a `done` leaf owns none — a follow-up is a child leaf.

## Active Task Trees

| Tree | Status | Frontier (next leaf) | Owner |
| --- | --- | --- | --- |
| [`BOOTSTRAP`](tasks/BOOTSTRAP.md) | `done` | — (closed; historical record) | repo-local |
| [`PROJECT-SETUP`](tasks/PROJECT-SETUP.md) | `active` | `.1` — align lockfile, README, book intro and cleanup record | repo-local |
| [`SD-G0`](tasks/SD-G0.md) | `pending` | `.1` — Machine-readable requirement register and generated phase/DAG views (first G0 leaf: machine-readable requirement register and generated views) | repo-local |
| [`SD-G1`](tasks/SD-G1.md) | `proposed` | `.1` — Workspace module boundaries, neutral core skeleton and dependency-direction gate (next after preceding gate prerequisites and frontier) | repo-local |
| [`SD-G2`](tasks/SD-G2.md) | `proposed` | `.1` — Effect placement and public RGX capability matrix (next after preceding gate prerequisites and frontier) | repo-local |
| [`SD-G3`](tasks/SD-G3.md) | `proposed` | `.1` — Deterministic local resolver SD-G3-D and risk/ambiguity policy (next after preceding gate prerequisites and frontier) | repo-local |
| [`SD-G4`](tasks/SD-G4.md) | `proposed` | `.1` — Candidate closure, finite provider proofs and F05 capability tracking (next after preceding gate prerequisites and frontier) | repo-local |
| [`SD-G5`](tasks/SD-G5.md) | `proposed` | `.1` — Release-profile manifests, severity audit and prerequisite DAG closure gate (next after preceding gate prerequisites and frontier) | repo-local |
