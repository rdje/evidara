# Additional observations

Seen on RGX `5f12a381`. I am not reporting these as bugs.

## Synchronous and suspended searches compared

I ran 24 patterns on 10 texts, with every callback answer set to `Success` and then to `Failure`: 480 comparisons. The expected output is that both paths agree on the span and groups. **65 of 480 differed.** The differences shown fall under reports 001, 002 and 003. `logs/sync-vs-suspend.log` prints at most three differences per pattern, so it does not list all 65.

## Behaviour

| Input | Observed |
|---|---|
| `(\w+)(?{native:q})!` on `abcdefgh`, `q` returns `Success` | No match, after 36 callback calls. `sandboxing.md` says that callbacks may run several times |
| `DATA(?{native:q})` on `DATA`, `q` not registered, `find_first` | No match and no error. An existing RGX test expects this |
| `find_all` with an unregistered callback | Cannot suspend. An existing RGX test acknowledges this |
| Suspendable search from a given offset | No public method. `find_first_suspendable` takes only the text |

## Types

- `MatchContinuation` has no `Clone` or serialisation support.
- Numeric callback values are `i64` or `f64`. There is no exact decimal type.

## Build

- `cargo build` printed 7,093 warnings for `pgen` and 24 for `rgx-core`.
- Repeated `cargo build` calls that differed only in the example being built took many minutes each. I did not establish why.
