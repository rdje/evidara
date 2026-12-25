//! RGX-EVD-001: matching after `resume` fails on ordinary quantifiers.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::{ExecResult, ExecutionMode, MatchOutcome, Regex};
type Span = Option<(usize, usize)>;
fn sync(p: &str, t: &str) -> Span {
    let r = Regex::with_mode(p, ExecutionMode::Full).unwrap();
    r.register_native("q", |_| ExecResult::Success).unwrap();
    r.find_first(t).map(|m| (m.start, m.end))
}
fn suspended(p: &str, t: &str) -> (Span, usize) {
    let r = Regex::with_mode(p, ExecutionMode::Full).unwrap();
    let (mut o, mut n) = (r.find_first_suspendable(t), 0);
    loop {
        match o {
            MatchOutcome::Completed(m) => return (m.map(|m| (m.start, m.end)), n),
            MatchOutcome::Suspended(c) => { n += 1; o = r.resume(*c, ExecResult::Success); }
        }
    }
}
fn main() {
    let cases = [
        (r"cat(?{native:q})\d+", "cat42"),
        (r"cat(?{native:q})\d*", "cat42"),
        (r"cat(?{native:q})s?!", "cats!"),
        (r"cat(?{native:q})\d+?!", "cat42!"),
        (r"cat(?{native:q})\X", "catx"),
        (r"a+?(?{native:q})b", "aab"),
        (r"(x)?(?{native:q})(?(1)y|a)", "ab"),
        (r"cat(?{native:q})dog", "catdog"), // control: no quantifier
    ];
    let mut bad = 0;
    for (p, t) in cases {
        let (e, (a, n)) = (sync(p, t), suspended(p, t));
        if e != a { bad += 1; }
        println!("{} {p:32} on {t:8} synchronous={e:?} suspend+resume={a:?} suspensions={n}", if e == a { "ok  " } else { "FAIL" });
    }
    std::process::exit(i32::from(bad > 0));
}
