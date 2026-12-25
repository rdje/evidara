# RGX-EVD-005: Recursive matching aborts the process under default settings

**Severity:** Critical  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

A recursive pattern on nested input overflows the native stack and kills the process with `SIGABRT`.

## Input

Pattern `\((?R)?\)`, compiled with `Regex::compile`. No RGX limit is set. Text is N opening brackets followed by N closing brackets. `find_first` runs on a `std::thread` with the default 2 MB stack, in a release build.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| N | Text length | Expected | Actual |
|---|---|---|---|
| 50 | 100 bytes | `0..100` | `0..100`, correct |
| 200 | 400 bytes | `0..400` | `0..400`, correct |
| 500 | 1,000 bytes | `0..1000` | `0..1000`, correct |
| 700 | 1,400 bytes | `0..1400` | Process aborted, `SIGABRT` |
| 1,000 | 2,000 bytes | `0..2000` | Process aborted, `SIGABRT` |
| 3,000 | 6,000 bytes | A normal return, with the process still running | Process aborted, `SIGABRT` |

**Basis for the expected output:** The whole text is one balanced group, so the full span is the correct match. For 3,000, the documented cap of 1,024 levels applies, so I expect only a normal return. `sandboxing.md:121` says that a recursive pattern "cannot blow the native stack", and `safety-limits.md:135` says that the default cap "prevents runaway recursion from crashing the process".

## What the source shows

- The message is `thread '<unknown>' has overflowed its stack` / `fatal runtime error: stack overflow, aborting`.
- The built-in cap is 1,024 levels (`rgx-core/src/vm.rs:431`). Each level calls `invoke_subroutine_inner` (`rgx-core/src/vm.rs:3338`) recursively on the native stack.
- In separate release runs on a 2 MB stack, 550 and 600 levels returned normally and 650 aborted.
- On an 8 MB main-thread stack, a **debug** build handled 50 levels and aborted at 200. The release build returned at 3,000.
- The pattern `\((?:[^()]|(?R))*\)` returned at 500 levels and aborted at 1,000 on a 2 MB release stack.
- With `set_max_recursion_depth(Some(100))`, 2,000 levels on a 2 MB release stack returned `1899..2101` and did not abort.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
