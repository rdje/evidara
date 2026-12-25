//! RGX-EVD-007: callbacks that occur only inside a quantified group cannot be registered.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::{ExecResult, ExecutionMode, Regex};
fn main() {
    let mut bad = 0;
    for (p, want) in [(r"(?:D(?{native:q}))", Some((0, 1))), (r"(?:D(?{native:q}))+", Some((0, 1))), (r"(?:D(?{native:q})){1}", Some((0, 1))), (r"(?:D(?{native:q}))?", Some((0, 1))), (r"(?:D(?{native:q}))+(?{native:q})", Some((0, 1)))] {
        let r = Regex::with_mode(p, ExecutionMode::Full).unwrap();
        let reg = r.register_native("q", |_| ExecResult::Success).map_err(|e| e.to_string());
        let got = r.find_first("D").map(|m| (m.start, m.end));
        let ok = reg.is_ok() && got == want;
        if !ok { bad += 1; }
        println!("{} {p:36} register={reg:?} find_first={got:?} expected={want:?}", if ok { "ok  " } else { "FAIL" });
    }
    std::process::exit(i32::from(bad > 0));
}
