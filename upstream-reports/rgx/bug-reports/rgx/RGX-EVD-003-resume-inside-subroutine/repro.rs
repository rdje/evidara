//! RGX-EVD-003: resuming a callback that suspended inside a subroutine loses the match.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::{ExecResult, ExecutionMode, MatchOutcome, Regex};
fn main() {
    let mut bad = 0;
    // The first pattern is the inlined control for the second.
    for (p, t) in [(r"a(?{native:q})b", "ab"), (r"(?(DEFINE)(?<x>a(?{native:q})))(?&x)b", "ab"), (r"(?(DEFINE)(?<x>a(?{native:q})b))(?&x)c", "abc")] {
        let r = Regex::with_mode(p, ExecutionMode::Full).unwrap();
        let (mut o, mut n) = (r.find_first_suspendable(t), 0);
        let got = loop {
            match o {
                MatchOutcome::Completed(m) => break m.map(|m| (m.start, m.end)),
                MatchOutcome::Suspended(c) => { n += 1; o = r.resume(*c, ExecResult::Success); }
            }
        };
        let r = Regex::with_mode(p, ExecutionMode::Full).unwrap();
        r.register_native("q", |_| ExecResult::Success).unwrap();
        let want = r.find_first(t).map(|m| (m.start, m.end));
        if got != want { bad += 1; }
        println!("{} {p:42} on {t:4} synchronous={want:?} suspend+resume={got:?} suspensions={n}", if got == want { "ok  " } else { "FAIL" });
    }
    std::process::exit(i32::from(bad > 0));
}
