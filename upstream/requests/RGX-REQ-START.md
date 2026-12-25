# Feature request tracking: offset-aware suspendable matching over original context (`RGX-REQ-START`)

Status: **existing agreed upstream feature gap — found already tracked and implemented on
unpublished local candidate commit `439b37f8a2bf2a65554d6837b191329660f0c366`; EVIDARA
downstream verification `NOT_RUN`; no new feature request filed by EVIDARA.**

This is a downstream tracking specification (`V17-P-01`, `V18-P-02`), not a duplicate filing.

## Required semantics

A caller performing suspendable pattern matching from a byte position inside a larger document
must retain the **original full input/view identity, coordinate semantics and search options**,
so captures, lookaround context, anchors (`^`, `\A`, `\G`), empty-match rules and post-resume
scanning behave as the engine's documented search semantics rather than treating a sliced
substring as a new document. Searching over successive matches while suspending must preserve
unconsumed context and distinguish stop/suspend from completion, limit and fault.

## API boundary and compatibility

- Public documented symbols on unpublished candidate commit `439b37f8` (verified via `git grep`
  on `rgx-core/src/lib.rs` and `engine.rs`):
  - `Search::find_suspendable` (keeps start/options through continuation/resume),
  - `Search::after(found: Range<usize>)` (steps by `find_iter`'s match rule),
  - `Search::find_async`, `Search::find_all_async`, `Regex::find_all_async`,
  - `Regex::try_resume` (checked foreign-continuation refusal, decision 0016).
- Decision record `docs/decisions/0019-a-suspendable-search-takes-a-searchs-options.md` at
  `439b37f8` (content sha256 `371b4db878f462607afa677de7c5a9137cc04e92d35af76233d0b63b06b0bb68`).
- At public `5f12a381`, `git grep` for exact signatures `pub fn try_resume`,
  `pub fn find_suspendable` returned `rc=1` (absent); public pin has only legacy
  `find_first_suspendable` / `find_first_at`. Candidate is **not on public GitHub `main`** and
  is subject to upstream's documented 500-commit push cadence.

## Non-goals

- No arbitrary-slice relabelling as original input (`ROADMAP.md` V18-SD-02).
- No assumption that `MatchContinuation` is `Clone`, serializable or VM-serialization safe.
- No general exhaustive-derivation guarantee (`F05` is separate).

## Objective downstream acceptance (before `SD-G2` enables this profile)

1. Pin a public (or explicitly authorized reproducible) full commit with its exact `Cargo.lock`
   and PGEN gitlink; verify Rust toolchain compatibility.
2. Independent fixtures with lookbehind/context-sensitive patterns, anchors, `\K`, CRLF,
   Unicode multibyte boundaries, zero-width matches and competing spans, run with full original
   input plus start options — expected results derived from an independent reference.
3. Resume with both valid answers and foreign continuations; test stale/duplicate/wrong-session
   replies, cancellation/drain and cumulative budgets across resume (`RGX-009`).
4. Multi-match iteration via `after` compared with non-suspending search on identical context
   and options; record artifact digest, test IDs and evidence digest in the ledger.
