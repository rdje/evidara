#!/usr/bin/env python3
"""Negative controls for upstream issue ledger, archive manifest and licence probe parser."""

from __future__ import annotations

import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check_issue_ledger as cl  # noqa: E402
import reproduce_pgen_gitlink_license as rp  # noqa: E402


class IssueLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.ledger = json.loads((ROOT / cl.LEDGER_PATH).read_text(encoding="utf-8"))
        cls.manifest = json.loads((ROOT / cl.MANIFEST_PATH).read_text(encoding="utf-8"))
        cls.pins = json.loads((ROOT / "upstream" / "pins.json").read_text(encoding="utf-8"))
        cls.leaves = cl.collect_leaf_ids(ROOT)

    def errs(self, mutate):
        l = copy.deepcopy(self.ledger)
        mutate(l)
        return cl.validate_ledger(l, self.manifest, self.pins, self.leaves)

    def assertHas(self, errs, needle):
        self.assertTrue(errs, f"expected errors containing {needle!r}")
        self.assertIn(needle, "\n".join(errs))

    def test_01_baseline_ledger_and_archive_valid(self):
        self.assertEqual(cl.validate_ledger(self.ledger, self.manifest, self.pins, self.leaves), [])
        self.assertEqual(cl.run_verify_archive_fs(ROOT), [])

    def test_02_duplicate_item_id_rejected(self):
        def m(l):
            l["items"][1]["id"] = l["items"][0]["id"]
        self.assertHas(self.errs(m), "duplicate item IDs")

    def test_03_untracked_regression_for_004_rejected(self):
        def m(l):
            next(i for i in l["items"] if i["id"] == "RGX-004")["tracking"]["state"] = "UNTRACKED"
        self.assertHas(self.errs(m), "RGX-004: tracking must be TRACKED")

    def test_04_unsubstantiated_downstream_verified_rejected(self):
        def m(l):
            it = next(i for i in l["items"] if i["id"] == "RGX-006")
            it["downstream"]["status"] = "DOWNSTREAM_VERIFIED"
            it["downstream"]["evidence_level"] = "DOWNSTREAM_VERIFIED"
        self.assertHas(self.errs(m), "requires evidence, test_ids and 64-hex result digest")

    def test_05_public_artifact_required_for_downstream_verified(self):
        def m(l):
            it = next(i for i in l["items"] if i["id"] == "RGX-001")
            it["downstream"].update({"status": "DOWNSTREAM_VERIFIED", "evidence_level": "DOWNSTREAM_VERIFIED",
                                     "digest": "a" * 64, "test_ids": ["t"], "evidence": ["log"]})
        self.assertHas(self.errs(m), "requires a public reproducible candidate artifact")

    def test_06_limit_status_applies_to_pure_too(self):
        def m(l):
            next(i for i in l["items"] if i["id"] == "RGX-006")["applicable_profiles"] = ["EFFECT-RGX"]
        self.assertHas(self.errs(m), "both PURE-RGX and EFFECT-RGX")

    def test_07_f05_not_imposed_on_partial_producers(self):
        def m(l):
            next(i for i in l["items"] if i["id"] == "F05")["mandatory_for_profiles"] = ["PARTIAL-PRODUCER"]
        self.assertHas(self.errs(m), "partial producers do not require F05")

    def test_08_duplicate_filing_status_rejected(self):
        def m(l):
            next(i for i in l["items"] if i["id"] == "RGX-002")["filing_status"] = "NEW_GITHUB_ISSUE_FILED"
        self.assertHas(self.errs(m), "no duplicate filings allowed")

    def test_09_nonexistent_owning_leaf_rejected(self):
        def m(l):
            l["items"][0]["owning_task_leaves"] = ["SD-G9.99"]
        self.assertHas(self.errs(m), "does not exist")

    def test_10_archive_pure_reader_catches_tamper_missing_extra(self):
        # Small synthetic in-memory archive exercising the pure verifier without touching disk.
        files = [{"path": f"dir/f{i}.txt", "bytes": 3, "sha256": hashlib.sha256(b"abc").hexdigest(), "mode": 0o644}
                 for i in range(36)]
        man = {"files": files, "canonical_tree_sha256": cl.canonical_archive_digest(files)}
        data = {e["path"]: b"abc" for e in files}

        def make_reader(d):
            def read(rel):
                return d.get(rel)
            read.list_paths = lambda: sorted(d.keys())
            return read

        self.assertEqual(cl.verify_archive_entries(man, make_reader(data)), [])

        tampered = dict(data)
        tampered["dir/f0.txt"] = b"abd"
        self.assertHas(cl.verify_archive_entries(man, make_reader(tampered)), "archive byte/hash mismatch")

        missing = dict(data)
        del missing["dir/f1.txt"]
        self.assertHas(cl.verify_archive_entries(man, make_reader(missing)), "archive file missing")

        extra = dict(data)
        extra["rogue.txt"] = b"xyz"
        self.assertHas(cl.verify_archive_entries(man, make_reader(extra)), "extra untracked-by-manifest file")

    def test_11_ledger_md_render_changes_when_status_changes(self):
        a = cl.render_ledger_md(self.ledger)
        l2 = copy.deepcopy(self.ledger)
        next(i for i in l2["items"] if i["id"] == "F05")["tracking"]["refs"] = ["OTHER"]
        self.assertNotEqual(a, cl.render_ledger_md(l2))

    def test_12_license_probe_parser_classifies_correctly(self):
        ml = rp.parse_manifest_license('[package]\nname = "pgen"\nlicense = "MIT"\n\n[dependencies]\nx = "1"\n')
        self.assertEqual(ml, "MIT")
        self.assertEqual(rp.classify_pair("MIT", "Apache-2.0"), (True, "mismatch"))
        self.assertEqual(rp.classify_pair("Apache-2.0", "Apache-2.0"), (False, "consistent"))
        self.assertEqual(rp.classify_pair(None, "Apache-2.0"), (True, "mismatch"))


if __name__ == "__main__":
    unittest.main()
