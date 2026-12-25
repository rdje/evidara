//! RGX-EVD-004: a continuation can be resumed on a different pattern and yields a false match.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::{ExecResult, ExecutionMode, MatchOutcome, Regex};
fn main() {
    let mut bad = 0;
    for (a, b, t) in [(r"ab(?{native:q})c", r"zz(?{native:q})", "abQ"), (r"x(?{native:q})y", r"\w(?{native:q})..", "xqz")] {
        let ra = Regex::with_mode(a, ExecutionMode::Full).unwrap();
        let rb = Regex::with_mode(b, ExecutionMode::Full).unwrap();
        let MatchOutcome::Suspended(c) = ra.find_first_suspendable(t) else { panic!("pattern A must suspend") };
        match rb.resume(*c, ExecResult::Success) {
            MatchOutcome::Completed(Some(m)) => { bad += 1; println!("FAIL A={a} B={b} text={t:?}: resume on B returned match {}..{} {:?}", m.start, m.end, &t[m.start..m.end]); }
            other => println!("ok   A={a} B={b} text={t:?}: {other:?}"),
        }
    }
    std::process::exit(i32::from(bad > 0));
}
