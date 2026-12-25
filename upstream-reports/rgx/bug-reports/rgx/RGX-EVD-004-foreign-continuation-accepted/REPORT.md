# RGX-EVD-004: A continuation can be resumed on a different pattern

**Severity:** High  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

`resume` accepts a continuation that another `Regex` created, and can return a match that is wrong for both patterns.

## Input

`ExecutionMode::Full`. Callback `q` is not registered. Call `A.find_first_suspendable(text)`, then pass its continuation to `B.resume(continuation, ExecResult::Success)`.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| Pattern A | Pattern B | Text | Expected | Actual |
|---|---|---|---|---|
| `ab(?{native:q})c` | `zz(?{native:q})` | `abQ` | No match returned | Match `0..2`, `ab` |
| `x(?{native:q})y` | `\w(?{native:q})..` | `xqz` | No match returned | Match `0..1`, `x` |

**Basis for the expected output:** In the first case neither pattern matches the text: A needs `c` after `ab`, and the text has no `zz`. In the second case A does not match, and B can only match three characters, never one. The documentation does not say what should happen with a foreign continuation.

## What the source shows

- `MatchContinuation` (`rgx-core/src/execution.rs`) contains the text, the callback name, a context snapshot and the VM state. It contains nothing that identifies the pattern.
- `resume` performs no check that would detect the mismatch.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
