# RGX-EVD-009: Each `resume` starts with a fresh step budget

**Severity:** Medium  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

The step limit does not carry over when a suspended match is resumed.

## Input

Pattern `^\w*(?{native:q})\w*!`, `ExecutionMode::Full`, `set_max_steps(Some(100))`. Text is the letter `a` 30 times. Every callback answer is `Success`.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| Path | Expected callbacks | Actual callbacks | Match |
|---|---|---|---|
| Synchronous `find_first` | Reference | 7 | No match |
| `find_first_suspendable` and `resume` | About 7 | 31 | No match |

**Basis for the expected output:** The pattern is anchored, so there is one match attempt. `safety-limits.md:381` lists the async resume path among those that spend the same budget as the rest of the attempt. The text allows 31 callback positions, and the suspended path used all of them.

## What the source shows

- `resume` builds its context with `step_count: 0` (`rgx-core/src/vm.rs:6327`).
- `VmResumeState` has no field for the step count.
- A comment in the resume loop (`rgx-core/src/vm.rs:6611`) says that a resumed match "must not get a fresh, unbounded one".

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
