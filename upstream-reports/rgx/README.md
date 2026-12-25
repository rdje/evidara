# RGX bug reports

Ten reproducible bugs in RGX at commit `5f12a381`, the latest public commit on 24 December 2026. Each report gives the exact input, the expected output and the actual output. The reports contain observations only, with no fixes.

| ID | Severity | Bug |
|---|---|---|
| [005](bug-reports/rgx/RGX-EVD-005-recursion-aborts-process/REPORT.md) | Critical | Recursive matching aborts the process under default settings |
| [001](bug-reports/rgx/RGX-EVD-001-resume-skips-opcodes/REPORT.md) | High | Matching after `resume` fails on ordinary quantifiers |
| [002](bug-reports/rgx/RGX-EVD-002-suspension-lost-in-lookaround/REPORT.md) | High | A pending callback inside a lookaround is discarded |
| [003](bug-reports/rgx/RGX-EVD-003-resume-inside-subroutine/REPORT.md) | High | Resuming a callback inside a subroutine loses the match |
| [004](bug-reports/rgx/RGX-EVD-004-foreign-continuation-accepted/REPORT.md) | High | A continuation can be resumed on a different pattern |
| [006](bug-reports/rgx/RGX-EVD-006-limit-changes-result-silently/REPORT.md) | High | A safety limit silently changes which match is returned |
| [007](bug-reports/rgx/RGX-EVD-007-callback-in-quantifier-unregistrable/REPORT.md) | High | Callbacks used only inside a quantified group cannot be registered |
| [008](bug-reports/rgx/RGX-EVD-008-callback-error-becomes-match/REPORT.md) | High | A failed callback can become a successful match |
| [009](bug-reports/rgx/RGX-EVD-009-resume-resets-step-budget/REPORT.md) | Medium | Each `resume` starts with a fresh step budget |
| [010](bug-reports/rgx/RGX-EVD-010-returned-suspend-ignored/REPORT.md) | Medium | A callback that returns `Suspend` does not suspend |

**Severity:** *Critical* kills the process. *High* gives a wrong result without warning, or makes a feature unusable. *Medium* weakens a limit or contradicts the documentation.

Reports 006 and 008 concern behaviour that is partly documented, and 010 may be a documentation error. Each report says so.

`ADDITIONAL-OBSERVATIONS.md` lists smaller things I saw that I am not reporting as bugs.

## Run the reproductions

```bash
make build                       # once, in the RGX checkout
./run_all.sh /path/to/rgx        # in this folder, release build
```

The script copies ten small files into `rgx-core/examples`, builds and runs them, then removes them. It changes no RGX source. The first build took 10 to 20 minutes on a two-core machine. Run one build at a time: two in parallel exhausted 7 GB of memory.

## Contents

| Path | Content |
|---|---|
| `bug-reports/rgx/<id>/` | `REPORT.md`, `repro.rs` and `actual.log` |
| `logs/all-reproductions.log` | The complete run on unmodified RGX |
| `logs/sync-vs-suspend.log` | 480 comparisons of the two search paths |
| `environment.txt` | Versions used |

**Not tested:** other platforms, other language back ends, the C and WASM bindings, and the PCRE2 conformance suite.
