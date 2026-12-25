# Requirements and evidence register

EVIDARA separates **what the design requires** from **what evidence has actually been
produced**. `ROADMAP.md` (product v1.7, aligned to portfolio v1.9) is the normative design
text. `requirements/register.json` is the single machine-readable store for execution and
evidence metadata required by `V19-P-01` and `V17-SD-09`.

## One store, derived views

Hand-edited Markdown status tables drift. Instead, four Markdown views are generated from
the JSON register by `scripts/requirements_register.py`:

- `requirements/traceability.md` — each requirement linked to its planned profiles,
  subcriteria, task-tree leaves, test ID, independent oracle, owner/reviewer roles and actual
  result status.
- `requirements/views/phase-worklists.md` — obligations by evidence phase (`PLAN`,
  `IMPLEMENT`, `VERIFY`, `RELEASE`). Closing a phase item does not by itself close a gate.
- `requirements/views/profile-dag.md` — the profile prerequisite subcriteria, hard edges,
  `any_of` alternatives and capability prerequisites (such as `F05` or a proved complete
  finite provider, `LIMIT-STATUS` and `EFFECT-STATUS`).
- `requirements/views/release-checklists.md` — per-profile release obligations and explicit
  nonclaims. Nothing is marked passed by implication.

`python3 scripts/requirements_register.py check` runs as part of `scripts/run check` and
rejects duplicate or missing IDs, unresolved section-scoped anchors, definition hash drift,
cycles, nonexistent task-tree leaves, stale generated views and unsupported closure claims.

## What closure takes

A row is `PASSED` only when it cites evidence, a 64-hex artifact/evidence digest, a pinned
artifact configuration and an actual disposition, and names assigned concrete owners and
independent reviewers. At the G0 baseline every row is `NOT_RUN` and owner/reviewer entries
are roadmap roles with explicit `unassigned` flags — the project does not invent names to
look complete.

`N/A` is a reviewed non-claim requiring a reason, approver and durable record (`V16-P-A`).
`BLOCKED` and `FAILED` carry their explanation and never mean domain rejection.

## Profiles close independently

- A narrow core profile can qualify without effects, `F05` exhaustive enumeration, joint
  interchange or SpecForge adoption.
- RGX-backed pure profiles require verified `LIMIT-STATUS` on the exact pinned public
  artifact and configuration; reference implementations verify but never replace RGX as the
  production engine.
- Effect profiles add `EFFECT-STATUS` and qualified continuation/observation placements.
- Partial producer envelopes interoperate with explicit incomplete coverage. Complete
  producers require proved finite closure.
- SpecForge S1 (shadow), S2 (verified opt-in) and S3 (deployment) close independently, and
  combined paths additionally need noncircular `J-PAIR` evidence after separate producer
  and consumer adapter conformance.
