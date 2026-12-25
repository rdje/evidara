# RGX-EVD-006: A safety limit silently changes which match is returned

**Severity:** High  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

When a limit is reached, RGX can return a different match, a shorter one, or fewer matches, with nothing to show that a limit was involved. The built-in recursion cap does this with default settings.

## Input

**Part 1.** Pattern `\((?R)?\)`, `Regex::compile`, no limit set. Text is N opening brackets followed by N closing brackets. A 512 MB thread stack avoids report 005.

**Part 2.** Pattern `(\w+)(?:\s\w+)*\sDATA\sshall(?=\s)|DATA`. Text `when ENABLE is asserted DATA shall remain stable; DATA`. `set_max_steps` as shown.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

**Part 1**

| N | Expected | Actual |
|---|---|---|
| 1,000 | `0..2000` | `0..2000`, correct |
| 1,030 | `0..2060`, or a sign that the cap was reached | `5..2055`, no sign |

**Part 2**

| `max_steps` | Expected | Actual `find_first` | Actual `find_all` count |
|---|---|---|---|
| Not set | `0..34` and 2 matches | `0..34` | 2, correct |
| 1,000 | `0..34` and 2 matches | `0..34` | 2, correct |
| 100 | The same, or a sign that the limit was reached | `50..54` | 1, no sign |
| 20 | The same, or a sign that the limit was reached | No match | 0, no sign |

**Basis for the expected output:** The expected spans are the results without a binding limit.

## What the source shows

- The step check (`rgx-core/src/vm.rs:3438`) and the recursion check (`rgx-core/src/vm.rs:3353`) return plain `false`, as an ordinary mismatch does. The search then tries the next start position.
- **This is partly documented.** `safety-limits.md:279` says RGX "does not currently expose the exhaustion reason in the return value". It does not say that the returned match may be a different one.
- `sandboxing.md:117` says that the VM "aborts with an error" when the step limit is exceeded. No error was returned in these runs.
- **A case that behaved correctly:** `DATA shall(?!.*\bnot\b)` on a text containing `not` gave no false match at step limits of 200, 60, 30, 18 and 15.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
