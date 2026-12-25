# RGX-EVD-007: Callbacks used only inside a quantified group cannot be registered

**Severity:** High  
**Component:** `rgx-core`, commit `5f12a38132a50ec9a78350139759fffb1c46a11d`

## Summary

If a native callback appears only inside a quantified group, `register_native` returns an error and the callback never runs.

## Input

`ExecutionMode::Full`. Call `register_native("q", …)` with a callback that returns `Success`, then `find_first("D")`.

## Expected and actual output

Spans are byte offsets, `start..end`, with the end excluded.

| Pattern | Expected registration | Expected match | Actual registration | Actual match |
|---|---|---|---|---|
| `(?:D(?{native:q}))+` | Ok | `0..1` | Error | No match |
| `(?:D(?{native:q})){1}` | Ok | `0..1` | Error | No match |
| `(?:D(?{native:q}))?` | Ok | `0..1` | Error | `0..0`, empty |
| `(?:D(?{native:q}))` (control) | Ok | `0..1` | Ok | `0..1`, correct |
| `(?:D(?{native:q}))+(?{native:q})` (control) | Ok | `0..1` | Ok | `0..1`, correct |

The error text is `engine error: native callback registration is unavailable for this compiled regex`.

**Basis for the expected output:** The callback always succeeds, so each pattern should match `D`. All five patterns compile without an error.

## What the source shows

- `analyze_pass` counts a quantifier without visiting the expression inside it (`rgx-core/src/vm.rs:10098`), so `has_code_blocks` is not set.
- The engine creates its execution manager only when `has_code_blocks` is set (`rgx-core/src/engine.rs:653`).
- `has_lookarounds` and `has_backrefs` are set in the same function. Five patterns with lookarounds or backreferences inside quantifiers matched correctly.
- I tested native callbacks only, not Lua, JavaScript, Rhai or WASM.

## Files

- `repro.rs`: the program that runs these inputs
- `actual.log`: its unedited output on the commit above
