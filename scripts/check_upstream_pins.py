#!/usr/bin/env python3
"""Offline validator for upstream/pins.json identity, licence consistency and MSRV facts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PINS_PATH = "upstream/pins.json"
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
ABS_MACHINE = re.compile(r"(/Volumes/|/Users/|/home/|[A-Za-z]:\\\\)")
ALLOWED_QUALIFICATION = {"NOT_RUN", "UNQUALIFIED"}


class Refusal(Exception):
    pass


def version_tuple(v: str) -> tuple[int, ...]:
    parts = v.split("-")[0].split(".")
    if not parts or any(not p.isdigit() for p in parts):
        raise ValueError(f"invalid version {v!r}")
    return tuple(int(p) for p in parts)


def read_channel(root: Path) -> str:
    text = (root / "rust-toolchain.toml").read_text(encoding="utf-8")
    m = re.search(r'^channel\s*=\s*"([^"]+)"', text, re.M)
    if not m:
        raise Refusal("rust-toolchain.toml has no channel field")
    return m.group(1)


def computed_license_consistent(entry: dict) -> bool:
    pkg = entry.get("package", {})
    root = entry.get("root_license", {})
    ml = pkg.get("manifest_license")
    spdx = root.get("spdx") if root.get("present") else None
    return bool(ml and spdx and ml == spdx)


def apply_toolchain_compatibility(data: dict, channel: str) -> dict:
    rust_versions = [p["package"]["rust_version"] for p in data["pins"]]
    max_rv = max(rust_versions, key=version_tuple)
    data["compatibility"]["max_upstream_rust_version"] = max_rv
    data["compatibility"]["msrv_met_by_current_toolchain"] = version_tuple(channel) >= version_tuple(max_rv)
    return data


def validate_pins(data: dict, channel: str) -> list[str]:
    errors: list[str] = []

    def err(msg: str) -> None:
        errors.append(msg)

    raw = json.dumps(data, ensure_ascii=False)
    if ABS_MACHINE.search(raw):
        err("persisted pin metadata contains a checkout/machine absolute path")

    if data.get("schema_version") != 1 or data.get("project") != "EVIDARA":
        err("schema_version must be 1 and project EVIDARA")
    if data.get("qualification") not in ALLOWED_QUALIFICATION:
        err(f"global qualification must be one of {sorted(ALLOWED_QUALIFICATION)}, never a capability pass")

    repos = data.get("repos", {})
    if set(repos) != {"rgx", "pgen", "specforge"}:
        err("repos must contain exactly rgx, pgen, specforge")

    pins = data.get("pins", [])
    ids = [p.get("id") for p in pins]
    if not pins or len(ids) != len(set(ids)):
        err("pins must be non-empty with unique ids")

    by_id = {}
    for p in pins:
        pid = p.get("id", "<missing>")
        by_id[pid] = p
        if p.get("repo") not in repos:
            err(f"{pid}: unknown repo {p.get('repo')!r}")
        if not HEX40.match(str(p.get("commit", ""))) or not HEX40.match(str(p.get("tree", ""))):
            err(f"{pid}: commit and tree must be full 40-hex hashes (abbreviated IDs rejected)")
        if p.get("qualification") not in ALLOWED_QUALIFICATION:
            err(f"{pid}: pin qualification must be NOT_RUN or UNQUALIFIED")
        try:
            computed_cons = computed_license_consistent(p)
            if p.get("license_consistent") != computed_cons:
                err(f"{pid}: license_consistent={p.get('license_consistent')} disagrees with manifest/root licence facts ({computed_cons})")
        except Exception as exc:
            err(f"{pid}: malformed licence fields: {exc}")

        pkg = p.get("package", {})
        for k in ("name", "version", "rust_version", "edition"):
            if not isinstance(pkg.get(k), str) or not pkg[k]:
                err(f"{pid}: package.{k} missing")
        try:
            version_tuple(pkg.get("rust_version", ""))
        except ValueError as exc:
            err(f"{pid}: {exc}")

        for rel, digest in p.get("content_sha256", {}).items():
            if rel.startswith("/") or ".." in rel.split("/"):
                err(f"{pid}: non-relative content path {rel!r}")
            if not HEX64.match(str(digest)):
                err(f"{pid}: content_sha256[{rel}] must be 64 lowercase hex")

        rights = p.get("rights", {})
        if rights.get("source_code_reuse_authorized") is True:
            if not p.get("root_license", {}).get("present") or not rights.get("grant_record"):
                err(f"{pid}: source_code_reuse_authorized=true without root licence and grant_record")

        wcrates = pkg.get("workspace_crates")
        if wcrates is not None:
            for cname, cinfo in wcrates.items():
                if cinfo.get("publish") is False and p.get("root_license", {}).get("present") is False:
                    if p.get("rights", {}).get("source_code_reuse_authorized"):
                        err(f"{pid}: unpublished unlicensed crate {cname} cannot be marked authorized for code reuse")

    rgx_pub = next((p for p in pins if p.get("id") == "rgx-public-main-2026-12-25"), None)
    pgen_link = next((p for p in pins if p.get("id") == "pgen-rgx-gitlink-d9d41c28"), None)
    if rgx_pub and pgen_link:
        expected = repos["rgx"]["submodule_gitlinks"]["pgen"]
        if pgen_link["commit"] != expected:
            err(f"pgen gitlink pin commit {pgen_link['commit']} != rgx submodule_gitlinks.pgen {expected}")

    compat = data.get("compatibility", {})
    try:
        rust_versions = [p["package"]["rust_version"] for p in pins]
        max_rv = max(rust_versions, key=version_tuple)
        expected_met = version_tuple(channel) >= version_tuple(max_rv)
        if compat.get("max_upstream_rust_version") != max_rv:
            err(f"compatibility.max_upstream_rust_version must be {max_rv}")
        if compat.get("msrv_met_by_current_toolchain") != expected_met:
            err(f"compatibility.msrv_met_by_current_toolchain must be {expected_met} for toolchain {channel}")
    except (KeyError, ValueError) as exc:
        err(f"compatibility MSRV computation failed: {exc}")

    return errors


def check(root: Path = ROOT) -> int:
    try:
        data = json.loads((root / PINS_PATH).read_text(encoding="utf-8"))
        channel = read_channel(root)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"upstream-pins-check: REFUSED {exc}", file=sys.stderr)
        return 2
    errors = validate_pins(data, channel)
    if errors:
        for e in errors:
            print(f"upstream-pins-check: ERROR {e}", file=sys.stderr)
        return 1
    mismatches = sum(1 for p in data["pins"] if not p["license_consistent"])
    print(
        f"upstream-pins-check: OK pins={len(data['pins'])} "
        f"max_msrv={data['compatibility']['max_upstream_rust_version']} "
        f"current_toolchain={channel} "
        f"msrv_met={str(data['compatibility']['msrv_met_by_current_toolchain']).lower()} "
        f"license_inconsistencies={mismatches}"
    )
    return 0


def sync_toolchain(root: Path = ROOT) -> int:
    try:
        path = root / PINS_PATH
        data = json.loads(path.read_text(encoding="utf-8"))
        channel = read_channel(root)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"upstream-pins-sync: REFUSED {exc}", file=sys.stderr)
        return 2
    apply_toolchain_compatibility(data, channel)
    errors = validate_pins(data, channel)
    if errors:
        for e in errors:
            print(f"upstream-pins-sync: ERROR {e}", file=sys.stderr)
        return 1
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(f"upstream-pins-sync: toolchain {channel}; msrv_met={data['compatibility']['msrv_met_by_current_toolchain']}")
    return 0


def self_test() -> int:
    import unittest

    suite = unittest.defaultTestLoader.discover(str(ROOT / "scripts" / "tests"), pattern="test_upstream_pins.py")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "sync-toolchain", "self-test"))
    args = parser.parse_args(argv)
    if args.command == "check":
        return check()
    if args.command == "sync-toolchain":
        return sync_toolchain()
    return self_test()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
