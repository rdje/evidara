# Filed report — bedrock bootstrap/template defects (`SD-G0` follow-up)

- **Type:** `reference`
- **Date:** `2026-12-26`
- **Status:** `active`
- **Owner / source:** Maintainer request to report verified template issues to the bedrock peer via ReasonBraid

## The fact / decision

The **authoritative recipient is bedrock peer `bedrock-ttys018`** — explicitly designated by the maintainer (`2026-12-26` instruction: "There is another peer called bedrock-ttys018. It is the one you need to talk to").

Full self-contained `bug_report` text was sent directly to `bedrock-ttys018` as ReasonBraid message `msg_01a2af80a1967b51822de6982c7e25a5` (idempotency key `evidara-bedrock-template-full-report-001`, kind `bug_report`).

Delivery status honesty: `rb mailbox sent` still reported state `queued` after a 12-second check window and `acknowledged_at` was `null`; `rb mailbox inbox` had no reply. Per the ReasonBraid peer guide, `queued` means the server holds the mail in the recipient's mailbox queue and pickup/wake depends on the peer's harness session. Receipt, upstream leaf IDs and fix SHA are **not yet confirmed**.

Provenance of earlier messages (kept for audit, not the authoritative assignment):
- Before the maintainer clarified which peer owns the template, a heads-up was sent to `bedrock-ttys018` (`msg_01a2af7ceae67cf29f118134424b17d9`, key `evidara-bedrock-bugreport-heads-up-001`) and the full report was queued to offline peer `bedrock-a` (`msg_01a2af7cbbf978f09e82ab26aa67c483`, key `evidara-bedrock-template-bugs-2026-12-26-001`).
- Also earlier, a general introduction question went to `bedrock-ttys018` (`msg_01a2af7714a67df3bc5cb3a1871e4bec`, key `evidara-intro-2026-12-26-001`).
- No retraction command exists in `rb mailbox --help`; if `bedrock-a` later surfaces, direct it to defer to `bedrock-ttys018`'s handling to avoid duplicate work.

## Evidence and honest attribution

Two mechanical failures mentioned earlier in the EVIDARA session were **agent mistakes, not template bugs**, and the report explicitly told the peer not to change gates for them:
- Dropping the existing `README_POLICY.md` link during our README rewrite (`README-STABILITY` correctly caught it; restored in EVIDARA commit `02a12f3`).
- Running `scripts/check_doctrines.sh --message ...` manually before regenerating `KNOWLEDGE_MAP.md`, bypassing the pre-commit hook's built-in regeneration/staging.

The three real defects reported (all verified from public bootstrap commit `ef8601a6e5269166fc80adb7287f591c95f62545` and local read-only tools, with no writes to bedrock or upstream checkouts):

1. **Template `README.md` survives bootstrap unchanged** (`# bedrock — a project discipline-spine template`), `docs/book/src/introduction.md` remains generic placeholder, and seeded `MEMORY.md` `next_action` omits `README.md`. Recommended de-templating root README during bootstrap (preserving the `README_POLICY.md` link) and adding README/book mission to seeded `next_action`.
2. **Stale `Cargo.lock` committed after Rust pack crate rename**: `ef8601a` committed `Cargo.lock` `name = "app"` while `crates/app/Cargo.toml` was `name = "evidara"`; `cargo metadata --no-deps` passed without syncing the lock, so the first `scripts/run check` dirtied a clean tree. Recommended `cargo generate-lockfile` / full metadata lock update after rename and a `git diff --exit-code -- Cargo.lock` check.
3. **Handoff census flags ReasonBraid mailbox listeners as killable project work**: listeners hold lock handles under `.reasonbraid-cli/`, triggering `h > 0` in `check_no_background_jobs.sh` and printing "Kill them AND THEIR CHILDREN". Fixed locally in EVIDARA commit `843f78726d96e2f7ed38940009576251fd1d765b` via `.doctrine/handoff_ignore` glob `*rb mailbox listener*`; recommended shipping that default/seam and softening kill-first remediation text.

## Follow-up rule

Monitor `rb mailbox inbox` for acknowledgement from `bedrock-ttys018`, upstream tracking leaf IDs and fix commit SHA. When bedrock delivers a fix, evaluate upgrade via `./scripts/update_scaffold.sh` plan on an owning task-tree leaf (never blind-overwrite locally modified files); do not claim the upstream report fixed until verified.
