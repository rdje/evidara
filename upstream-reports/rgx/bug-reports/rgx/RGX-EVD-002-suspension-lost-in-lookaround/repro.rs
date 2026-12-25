//! RGX-EVD-002: a pending callback inside a lookaround is discarded.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::{ExecutionMode, MatchOutcome, Regex};
fn main() {
    let mut bad = 0;
    for p in [r"DATA(?!(?{native:q}))", r"DATA(?=(?{native:q}))", r"(?<=A(?{native:q}))$", r"(?(?=D(?{native:q}))DATA|A)", r"DATA(?{native:q})"] {
        let r = Regex::with_mode(p, ExecutionMode::Full).unwrap();
        // "q" is never registered, so every pattern must suspend.
        match r.find_first_suspendable("DATA") {
            MatchOutcome::Suspended(c) => println!("ok   {p:32} suspended on {:?}", c.pending_callback_name),
            MatchOutcome::Completed(m) => { bad += 1; println!("FAIL {p:32} completed with {:?} without asking for the callback", m.map(|m| (m.start, m.end))); }
        }
    }
    std::process::exit(i32::from(bad > 0));
}
