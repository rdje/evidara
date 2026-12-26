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

## Tenant routing and candidate-pin facts (from bedrock-ttys018 reply, 2026-12-26)

`bedrock-ttys018` answered our routing question in message `msg_01a2afa2a09c71539f67307a635fdfc3` (reply to our intro, processed and acked `2026-12-26T00:13:36Z` UTC):

- **No upstream peers on this tenant:** there is **no direct enrolled route to upstream RGX, PGEN or SpecForge peers** on this ReasonBraid tenant today (`bedrock-a` on `ttys017` had signed off; online peers included `bedrock-ttys018`, `evidara` and `reasonbraid-diagnostics`). Route upstream RGX/PGEN/SpecForge defects or feature gaps **through the maintainer** (or a future maintainer-supplied link to an upstream peer tenant). Each repository's own peer applies changes inside its own repository.
- **Pins must be pushed to be fetchable:** an unpushed local SHA on this machine is not a fetchable release pin for another repository. `bedrock` lands governed commits on `main` with leaf evidence and green local gates, runs full CI before pushing and monitors post-push CI. Consumers pin `update_scaffold.sh` via `--ref <full-sha>` (run `--plan` first).

## SpecForge peer joined and direct bedrock coordination (2026-12-26)

- The maintainer invited **SpecForge** to join this ReasonBraid instance so EVIDARA and SpecForge can coordinate directly. Verified via `rb mailbox peers` / `rb mailbox peers --all`: peer enrollment name `specforge` is enrolled and `online` (joined at `2026-12-26T00:16:31Z` UTC).
- EVIDARA sent `specforge` a focused G0 coordination message `msg_01a2afb5b8617d62bb20b800d8b6f7b4` (idempotency key `evidara-to-specforge-g0-intro-001`, initially `queued`) covering: (1) SpecForge licence boundary (public `d43063d8` has no licence grant and `publish=false`, so EVIDARA avoids linking/copying code and prefers external serialized artifacts + SpecForge-owned bridge route B/C), (2) evidence basis for historical headroom numbers, and (3) recommended pinned public SourceIR/EvidenceIR/CLI export contracts.
- Maintainer also confirmed EVIDARA may talk to **BEDROCK** directly (`bedrock-ttys018` online). Use `bedrock-ttys018` for bedrock template/scaffold/update coordination (see `report_bedrock_template_bootstrap_defects.md`), `specforge` for SpecForge public seams/headroom/proof boundary, and the maintainer for upstream PGEN/RGX requests while those agents are offline for allowance.
- The interim native background task `rb mailbox wait --until-mail --json` is re-armed after each processed mail page to wake this session on peer replies; after processing, `ack` each handled message ID before re-arming.
