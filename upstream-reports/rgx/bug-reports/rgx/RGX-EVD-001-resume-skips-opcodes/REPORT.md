# RGX-EVD-001: Matching after `resume` fails on ordinary quantifiers

**Severity:** High  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

After a suspended match is resumed, a `+`, `*`, `?` or `\X` that follows the callback behaves as a failed match. A lazy quantifier before the callback can give a wrong span.

## Input

`ExecutionMode::Full`. Callback `q` is not registered. Call `find_first_suspendable(text)`, then `resume(continuation, ExecResult::Success)` until the search completes.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| Pattern | Text | Expected | Actual |
|---|---|---|---|
| `cat(?{native:q})\d+` | `cat42` | `0..5` | No match |
| `cat(?{native:q})\d*` | `cat42` | `0..5` | No match |
| `cat(?{native:q})s?!` | `cats!` | `0..5` | No match |
| `cat(?{native:q})\d+?!` | `cat42!` | `0..6` | No match |
| `cat(?{native:q})\X` | `catx` | `0..4` | No match |
| `a+?(?{native:q})b` | `aab` | `0..3` | `1..3` |
| `(x)?(?{native:q})(?(1)y\|a)` | `ab` | `0..1` | No match |
| `cat(?{native:q})dog` (control) | `catdog` | `0..6` | `0..6`, correct |

**Basis for the expected output:** The same pattern and text with `q` registered and returning `Success`, searched with `find_first`, gives the expected spans. The `resume` documentation says matching "continues from where it left off".

## What the source shows

- `resume` runs `execute_at_continuation` (`rgx-core/src/vm.rs:6564`), a separate copy of the main loop in `execute_at` (`rgx-core/src/vm.rs:3414`).
- The copy has no arm for `PlusGreedy`, `PlusLazy`, `StarGreedy`, `StarLazy`, `QuestionGreedy`, `QuestionLazy` or `GraphemeCluster`. Its catch-all arm (`rgx-core/src/vm.rs:7358`) handles them as a failed match, with the comment "Unhandled opcode in continuation — fail gracefully".
- `VmResumeState` (`rgx-core/src/execution.rs:3125`) has no field for `lazy_iter_save`, `atomic_depth`, `pending_alt_revival` or `marks_atomic_depths`. The main loop's context has all four.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
