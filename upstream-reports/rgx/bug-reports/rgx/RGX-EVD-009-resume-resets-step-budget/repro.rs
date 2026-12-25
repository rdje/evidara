//! RGX-EVD-009: every `resume` starts with a fresh step budget.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::{ExecResult, ExecutionMode, MatchOutcome, Regex};
use std::sync::{atomic::{AtomicUsize, Ordering::SeqCst}, Arc};
fn main() {
    let (p, t) = (r"^\w*(?{native:q})\w*!", "a".repeat(30));
    let calls = Arc::new(AtomicUsize::new(0));
    let r = Regex::with_mode(p, ExecutionMode::Full).unwrap();
    r.set_max_steps(Some(100));
    let c = calls.clone();
    r.register_native("q", move |_| { c.fetch_add(1, SeqCst); ExecResult::Success }).unwrap();
    let s = r.find_first(&t).is_some();
    let sync = calls.load(SeqCst);
    let r = Regex::with_mode(p, ExecutionMode::Full).unwrap();
    r.set_max_steps(Some(100));
    let (mut o, mut n) = (r.find_first_suspendable(&t), 0);
    while let MatchOutcome::Suspended(k) = o { n += 1; o = r.resume(*k, ExecResult::Success); }
    println!("max_steps=100: synchronous matched={s} after {sync} callbacks");
    println!("max_steps=100: suspended path needed {n} callbacks");
    // One anchored attempt has one budget, so both paths must stop at a similar point.
    let bad = n > sync * 2;
    println!("{}", if bad { "FAIL the step budget did not bind across resumes" } else { "ok   the step budget binds across resumes" });
    std::process::exit(i32::from(bad));
}
