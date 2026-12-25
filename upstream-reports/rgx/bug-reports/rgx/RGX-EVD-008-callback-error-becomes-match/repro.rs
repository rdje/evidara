//! RGX-EVD-008: a callback error is treated as "no", so a negative lookahead turns it into a match.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::{ExecResult, ExecutionMode, Regex};
fn main() {
    let run = |answer: ExecResult| {
        let r = Regex::with_mode(r"DATA(?!(?{native:is_blocked}))", ExecutionMode::Full).unwrap();
        r.register_native("is_blocked", move |_| answer.clone()).unwrap();
        r.find_first("DATA").map(|m| (m.start, m.end))
    };
    println!("callback says yes   : {:?}", run(ExecResult::Success));
    println!("callback says no    : {:?}", run(ExecResult::Failure));
    let e = run(ExecResult::Error("database unavailable".into()));
    println!("callback has failed : {e:?}");
    let bad = e.is_some();
    println!("{} a failed check {}", if bad { "FAIL" } else { "ok  " }, if bad { "was reported as a successful match" } else { "did not produce a match" });
    std::process::exit(i32::from(bad));
}
