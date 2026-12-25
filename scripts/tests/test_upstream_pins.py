#!/usr/bin/env python3
"""Negative controls for upstream pin, licence and MSRV metadata."""

from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check_upstream_pins as cp  # noqa: E402


class UpstreamPinsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = json.loads((ROOT / cp.PINS_PATH).read_text(encoding="utf-8"))
        cls.channel = cp.read_channel(ROOT)

    def errs(self, mutate, channel=None):
        d = copy.deepcopy(self.data)
        mutate(d)
        return cp.validate_pins(d, channel or self.channel)

    def test_01_baseline_valid(self):
        self.assertEqual(cp.validate_pins(self.data, self.channel), [])

    def test_02_license_consistency_tamper_rejected(self):
        def m(d):
            next(p for p in d["pins"] if p["id"] == "pgen-rgx-gitlink-d9d41c28")["license_consistent"] = True
        joined = "\n".join(self.errs(m))
        self.assertIn("license_consistent=True disagrees", joined)

    def test_03_abbreviated_commit_rejected(self):
        def m(d):
            d["pins"][0]["commit"] = "5f12a381"
        self.assertIn("full 40-hex hashes", "\n".join(self.errs(m)))

    def test_04_gitlink_mismatch_rejected(self):
        def m(d):
            d["pins"][1]["commit"] = "69e3942085b09e7dbcd37cf2963dfbbcb2b47a03"
        self.assertIn("pgen gitlink pin commit", "\n".join(self.errs(m)))

    def test_05_absolute_machine_path_rejected(self):
        def m(d):
            d["repos"]["rgx"]["local_path"] = "/Users/example/rgx"
        self.assertIn("checkout/machine absolute path", "\n".join(self.errs(m)))

    def test_06_unlicensed_specforge_cannot_be_authorized_for_reuse(self):
        def m(d):
            d["pins"][3]["rights"]["source_code_reuse_authorized"] = True
        self.assertIn("without root licence and grant_record", "\n".join(self.errs(m)))

    def test_07_qualification_claim_rejected(self):
        def m(d):
            d["pins"][0]["qualification"] = "QUALIFIED"
        self.assertIn("qualification must be NOT_RUN or UNQUALIFIED", "\n".join(self.errs(m)))

    def test_08_msrv_drift_detected_and_sync_recomputes(self):
        def m(d):
            d["compatibility"]["msrv_met_by_current_toolchain"] = True
        self.assertIn("msrv_met_by_current_toolchain must be False", "\n".join(self.errs(m)))

        bumped = copy.deepcopy(self.data)
        cp.apply_toolchain_compatibility(bumped, "1.95.0")
        self.assertTrue(bumped["compatibility"]["msrv_met_by_current_toolchain"])
        self.assertEqual(cp.validate_pins(bumped, "1.95.0"), [])


if __name__ == "__main__":
    unittest.main()
