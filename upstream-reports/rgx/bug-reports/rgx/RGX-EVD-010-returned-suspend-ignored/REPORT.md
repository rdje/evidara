# RGX-EVD-010: A callback that returns `Suspend` does not suspend

**Severity:** Medium  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

A registered callback that returns `ExecResult::Suspend` gives no match instead of a suspension.

## Input

Pattern `cat(?{native:q})`, `ExecutionMode::Full`, text `cat`. Register `q` with a callback that returns `ExecResult::Suspend("q")`, then call `find_first_suspendable`.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| Expected | Actual |
|---|---|
| `Suspended`, pending `q` | `Completed`, no match |

**Basis for the expected output:** `the-vm.md:162` says that when a callback returns `ExecResult::Suspend`, the VM captures its state into a continuation.

## What the source shows

- `evaluate_code_block_suspendable` (`rgx-core/src/vm.rs:5212`) suspends only for unregistered names. For registered names it calls the synchronous function, which handles `Suspend` as `Fail` (`rgx-core/src/vm.rs:5190`).
- `async-io.md` describes suspension only for unregistered callbacks. The two documents therefore differ, and this may be a documentation error.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
