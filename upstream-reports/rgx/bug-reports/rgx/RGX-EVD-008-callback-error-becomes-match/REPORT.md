# RGX-EVD-008: A failed callback can become a successful match

**Severity:** High  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

A callback that returns `ExecResult::Error` inside a negative lookahead produces a successful match.

## Input

Pattern `DATA(?!(?{native:is_blocked}))`, `ExecutionMode::Full`, text `DATA`. Register `is_blocked` with the answer shown, then call `find_first`.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| Callback answer | Expected | Actual |
|---|---|---|
| `Success` (blocked) | No match | No match, correct |
| `Failure` (not blocked) | `0..4` | `0..4`, correct |
| `Error("database unavailable")` | No successful match, or a visible error | `0..4`, no visible error |

**Basis for the expected output:** The check did not run, so its answer is unknown. This expectation is my judgement: the documentation does not cover errors inside negative lookaheads.

## What the source shows

- `evaluate_code_block` handles `Error` as `Fail` (`rgx-core/src/vm.rs:5155`). The message goes only to a debug log.
- `resume` handles `Error` as `Fail` too (`rgx-core/src/vm.rs:6352`).
- **Treating an error as a failure is documented**, in the `ExecResult::Error` comment and in `async-io.md:258`.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
