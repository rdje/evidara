# RGX-EVD-003: Resuming a callback inside a subroutine loses the match

**Severity:** High  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

A callback inside a named subroutine suspends, but answering `Success` then gives no match.

## Input

`ExecutionMode::Full`. Callback `q` is not registered. Call `find_first_suspendable(text)`, then `resume(continuation, ExecResult::Success)`.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| Pattern | Text | Expected | Actual |
|---|---|---|---|
| `(?(DEFINE)(?<x>a(?{native:q})))(?&x)b` | `ab` | `0..2` | No match, 1 suspension |
| `(?(DEFINE)(?<x>a(?{native:q})b))(?&x)c` | `abc` | `0..3` | No match, 1 suspension |
| `a(?{native:q})b` (inlined control) | `ab` | `0..2` | `0..2`, correct |

**Basis for the expected output:** The same patterns with `q` registered and returning `Success`, searched with `find_first`, give the expected spans.

## What the source shows

- Inside a subroutine, the stored instruction position (`rgx-core/src/vm.rs:7933`) refers to the subroutine's own bytecode.
- `resume` uses that position in the main program, `self.program.code` (`execute_at_continuation`, `rgx-core/src/vm.rs:6564`).
- This link between the code and the failure comes from reading the source. I did not confirm it with a debugger.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
