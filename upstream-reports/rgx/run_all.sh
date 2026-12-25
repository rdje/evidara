#!/usr/bin/env bash
# Usage: ./run_all.sh /path/to/rgx [debug|release]     (default: release)
# Copies each repro.rs into rgx-core/examples, runs it, then removes the copy.
# RGX must already build (run `make build` in the RGX checkout first).
set -u
RGX=$(cd "${1:?usage: run_all.sh /path/to/rgx [debug|release]}" && pwd) || exit 2
PROFILE=${2:-release}
HERE=$(cd "$(dirname "$0")" && pwd)
EX="$RGX/rgx-core/examples"; HAD_EX=1; [ -d "$EX" ] || { HAD_EX=0; mkdir -p "$EX"; }
FLAG=""; [ "$PROFILE" = release ] && FLAG=--release
cleanup(){ rm -f "$EX"/rgx_evd_[0-9][0-9][0-9].rs; [ $HAD_EX = 1 ] || rmdir "$EX" 2>/dev/null; }
trap cleanup EXIT
present=0; total=0; errors=0; BUILD=()
for dir in "$HERE"/bug-reports/rgx/RGX-EVD-*/; do
  n=$(basename "$dir" | cut -d- -f3); cp "$dir/repro.rs" "$EX/rgx_evd_$n.rs"; BUILD+=(--example "rgx_evd_$n")
done
cd "$RGX" || exit 2
# One cargo call for everything: PGEN is slow to compile and may be rebuilt on each call.
LOG="${TMPDIR:-/tmp}/rgx_evd_build.log"
echo "Building ($PROFILE), log: $LOG"
cargo build $FLAG -p rgx-core "${BUILD[@]}" >"$LOG" 2>&1 || { echo "BUILD FAILED"; grep -E '^error' -A8 "$LOG" | head -40; exit 2; }
for dir in "$HERE"/bug-reports/rgx/RGX-EVD-*/; do
  id=$(basename "$dir"); n=$(echo "$id" | cut -d- -f3); total=$((total+1))
  echo "=== $id"
  "${CARGO_TARGET_DIR:-target}/$PROFILE/examples/rgx_evd_$n"; rc=$?
  case $rc in 0) echo "--> BUG NOT PRESENT";; 1) echo "--> BUG PRESENT"; present=$((present+1));; *) echo "--> UNEXPECTED EXIT $rc"; errors=$((errors+1));; esac
done
echo "Summary: $total checked, $present with the bug present, $errors errors"
[ $present -eq 0 ] && [ $errors -eq 0 ]
