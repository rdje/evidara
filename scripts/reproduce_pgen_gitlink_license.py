#!/usr/bin/env python3
"""Read-only metadata repro for the PGEN gitlink licence mismatch on RGX pins.

Never fetches, checks out or writes into the target repository. Uses only git ls-tree/show on
immutable commit objects. Exit codes: 0 = licences consistent (or --expect met); 1 = mismatch;
2 = cannot evaluate (missing objects/arguments).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

HEX40 = re.compile(r"^[0-9a-f]{40}$")
LICENSE_RE = re.compile(r'^license\s*=\s*"([^"]+)"', re.M)


def parse_manifest_license(cargo_toml: str) -> str | None:
    for line in cargo_toml.splitlines():
        s = line.strip()
        if s.startswith("[") and s != "[package]":
            # Keep looking: package block may be followed by dependencies before license in rare layouts.
            continue
        m = LICENSE_RE.match(s)
        if m:
            return m.group(1)
    return None


def parse_root_license_spdx(license_text: str) -> str | None:
    if "Apache License" in license_text and "Version 2.0" in license_text:
        return "Apache-2.0"
    if "Permission is hereby granted, free of charge" in license_text and "MIT" in license_text[:80]:
        return "MIT"
    return None


def classify_pair(manifest_license: str | None, root_license_spdx: str | None) -> tuple[bool, str]:
    if manifest_license and root_license_spdx and manifest_license == root_license_spdx:
        return False, "consistent"
    return True, "mismatch"


def git_read(repo: Path, *args: str) -> bytes:
    proc = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.decode("utf-8", errors="replace").strip() or f"git {args} failed")
    return proc.stdout


def inspect_commit(repo: Path, commit: str, pgen_repo: Path | None = None) -> dict:
    tree_out = git_read(repo, "ls-tree", commit, "subs/pgen").decode("utf-8").strip()
    parts = tree_out.split()
    if len(parts) < 3 or parts[0] != "160000":
        raise RuntimeError(f"no subs/pgen gitlink at {commit}")
    pgen_commit = parts[2]
    repo_p = pgen_repo if pgen_repo is not None else (repo / "subs" / "pgen")
    cargo = git_read(repo_p, "show", f"{pgen_commit}:rust/Cargo.toml").decode("utf-8")
    lic = git_read(repo_p, "show", f"{pgen_commit}:LICENSE").decode("utf-8")
    ml = parse_manifest_license(cargo)
    rl = parse_root_license_spdx(lic)
    mismatch, label = classify_pair(ml, rl)
    return {
        "rgx_commit": commit,
        "pgen_gitlink": pgen_commit,
        "pgen_object_repo": "explicit --pgen-repo" if pgen_repo is not None else "submodule checkout git dir",
        "manifest_license": ml,
        "root_license_spdx": rl,
        "result": label,
        "mismatch": mismatch,
    }


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("rgx_repo", type=Path, help="Path to any local clone containing the commit objects (read-only)")
    ap.add_argument("--commit", default="5f12a38132a50ec9a78350139759fffb1c46a11d", help="Full 40-hex RGX commit to inspect")
    ap.add_argument("--pgen-repo", type=Path, help="Clone whose git object store holds the PGEN gitlink commit (defaults to <rgx_repo>/subs/pgen)")
    ap.add_argument("--expect", choices=("consistent", "mismatch"), help="Assert expected outcome (exit 0 on match)")
    args = ap.parse_args(argv)
    if not HEX40.match(args.commit):
        print("reproduce-pgen-lic: commit must be a full 40-hex hash", file=sys.stderr)
        return 2
    try:
        res = inspect_commit(args.rgx_repo, args.commit, args.pgen_repo)
    except (RuntimeError, OSError) as exc:
        print(f"reproduce-pgen-lic: REFUSED cannot evaluate without fetching: {exc}", file=sys.stderr)
        return 2
    print(
        f"reproduce-pgen-lic: rgx={res['rgx_commit']} pgen_gitlink={res['pgen_gitlink']} "
        f"manifest_license={res['manifest_license']} root_license={res['root_license_spdx']} result={res['result']}"
    )
    if args.expect:
        return 0 if res["result"] == args.expect else 1
    return 1 if res["mismatch"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
