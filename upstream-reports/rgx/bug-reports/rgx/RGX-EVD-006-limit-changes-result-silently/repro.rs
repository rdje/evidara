//! RGX-EVD-006: a safety limit silently changes which match is returned.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::Regex;
fn main() {
    let mut bad = 0;
    // Part 1: no limit configured. The built-in recursion cap (1024) applies. Large stack avoids RGX-EVD-005.
    bad += std::thread::Builder::new().stack_size(512 << 20).spawn(|| {
        let mut bad = 0;
        for d in [1000usize, 1030] {
            let text = format!("{}{}", "(".repeat(d), ")".repeat(d));
            let got = Regex::compile(r"\((?R)?\)").unwrap().find_first(&text).map(|m| (m.start, m.end));
            let ok = got == Some((0, 2 * d));
            if !ok { bad += 1; }
            println!("{} default settings, {d} nested pairs: {got:?}, full span is (0, {})", if ok { "ok  " } else { "FAIL" }, 2 * d);
        }
        bad
    }).unwrap().join().unwrap();
    // Part 2: explicit step limit.
    let text = "when ENABLE is asserted DATA shall remain stable; DATA";
    let p = r"(\w+)(?:\s\w+)*\sDATA\sshall(?=\s)|DATA";
    let want = Regex::compile(p).unwrap().find_first(text).map(|m| (m.start, m.end));
    for steps in [1000u64, 100, 20] {
        let r = Regex::compile(p).unwrap();
        r.set_max_steps(Some(steps));
        let got = r.find_first(text).map(|m| (m.start, m.end));
        let ok = got == want;
        if !ok { bad += 1; }
        println!("{} max_steps={steps:4}: find_first={got:?} find_all count={} (unlimited: {want:?}, 2)", if ok { "ok  " } else { "FAIL" }, r.find_all(text).len());
    }
    println!("note: once a limit status exists, a reported limit is correct; update this check then.");
    std::process::exit(i32::from(bad > 0));
}
