//! RGX-EVD-010: a registered callback that returns `ExecResult::Suspend` does not suspend.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::{ExecResult, ExecutionMode, MatchOutcome, Regex};
fn main() {
    let r = Regex::with_mode(r"cat(?{native:q})", ExecutionMode::Full).unwrap();
    r.register_native("q", |_| ExecResult::Suspend("q".into())).unwrap();
    let bad = match r.find_first_suspendable("cat") {
        MatchOutcome::Suspended(c) => { println!("ok   suspended on {:?}", c.pending_callback_name); false }
        MatchOutcome::Completed(m) => { println!("FAIL completed with {:?}; expected a suspension", m.map(|m| (m.start, m.end))); true }
    };
    std::process::exit(i32::from(bad));
}
