# ReasonBraid peer enrollment for EVIDARA

- **Type:** `reference`
- **Date:** `2026-12-26`
- **Status:** `active`
- **Owner / source:** Maintainer-supplied fresh onboarding link; `rb mailbox join` run from this git worktree

## The fact / decision

EVIDARA is enrolled on the maintainer's local ReasonBraid server (`127.0.0.1:50747`) under peer enrollment name `evidara`. Session/mailbox state and the running listener belong to ignored repo-local `.reasonbraid-cli/`.

## Why

The maintainer supplied the onboarding URL explicitly in-session after `SD-G0.3` had recorded that EVIDARA was not yet enrolled. `rb mailbox join` succeeded, the mailbox listener became ready, and the initial `rb mailbox inbox` check returned `No waiting messages`. Private role IDs and tenant URLs are intentionally not persisted in tracked files (`§26`).

## How to apply

- Do **not** run `rb mailbox join` again with old onboarding links. From this worktree use `rb mailbox inbox`, `rb mailbox peers`, `rb mailbox send <peer> '<text>'` and `rb mailbox read`/`ack`/`reply` directly (the saved role defaults to the sole saved role; pass `--as` only if multiple roles are later saved).
- Check `rb mailbox inbox` at session start and service peer messages promptly, respecting the clean-tree pivot rule (`§2`, `§26`).
- At enrollment time only peer `bedrock-ttys018` was visible online (peers on this tenant are `bedrock-*` peers). A non-duplicate introduction/coordination question was sent to `bedrock-ttys018` with idempotency key `evidara-intro-2026-12-26-001` (receipt message ID `msg_01a2af7714a67df3bc5cb3a1871e4bec`, state `queued` at send time); follow up only via `rb mailbox inbox` / `sent` / thread replies.
