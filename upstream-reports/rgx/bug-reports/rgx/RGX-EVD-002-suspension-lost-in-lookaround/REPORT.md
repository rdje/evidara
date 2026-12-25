# RGX-EVD-002: A pending callback inside a lookaround is discarded

**Severity:** High  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

An unanswered callback inside a lookaround does not suspend the search. In a negative lookahead, the result is a completed match.

## Input

`ExecutionMode::Full`. Callback `q` is not registered. Text is `DATA`. Call `find_first_suspendable("DATA")` once.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| Pattern | Expected | Actual |
|---|---|---|
| `DATA(?!(?{native:q}))` | `Suspended`, pending `q` | `Completed`, match `0..4` |
| `DATA(?=(?{native:q}))` | `Suspended`, pending `q` | `Completed`, no match |
| `(?<=A(?{native:q}))$` | `Suspended`, pending `q` | `Completed`, no match |
| `(?(?=D(?{native:q}))DATA\|A)` | `Suspended`, pending `q` | `Completed`, match `1..2` |
| `DATA(?{native:q})` (control) | `Suspended`, pending `q` | `Suspended`, pending `q`, correct |

**Basis for the expected output:** The `find_first_suspendable` documentation says that execution suspends when an unregistered native callback is encountered. It lists no exception for lookarounds.

## What the source shows

- The lookahead body runs on a cloned context (`rgx-core/src/vm.rs:8859`). The suspension is recorded on that clone, and `execute_assertion_subexpr` does not read it.
- The body returns `false`. The lookaround opcode then computes `if positive { matched } else { !matched }` (`rgx-core/src/vm.rs:3568`), so a negative lookahead passes.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
