//! RGX-EVD-005: recursive matching overflows the native stack under default settings.
//! Runs itself as a child process, because the failure kills the process.
//! Exit code 0 = correct behaviour, 1 = bug present.
use rgx_core::Regex;
use std::process::Command;
fn main() {
    let args: Vec<String> = std::env::args().collect();
    if let Some(d) = args.get(1) {
        let d: usize = d.parse().unwrap();
        // std::thread uses a 2 MiB stack by default; no stack or RGX limit is configured here.
        std::thread::spawn(move || {
            let text = format!("{}{}", "(".repeat(d), ")".repeat(d));
            let r = Regex::compile(r"\((?R)?\)").unwrap();
            println!("returned {:?} for {} bytes", r.find_first(&text).map(|m| (m.start, m.end)), text.len());
        }).join().unwrap();
        return;
    }
    let mut bad = 0;
    for d in [50, 200, 500, 700, 1000, 3000] {
        let o = Command::new(&args[0]).arg(d.to_string()).output().unwrap();
        let ok = o.status.success();
        if !ok { bad += 1; }
        println!("{} depth {d:4}: {} {}", if ok { "ok  " } else { "FAIL" }, o.status, String::from_utf8_lossy(if ok { &o.stdout } else { &o.stderr }).split_whitespace().collect::<Vec<_>>().join(" "));
    }
    std::process::exit(i32::from(bad > 0));
}
