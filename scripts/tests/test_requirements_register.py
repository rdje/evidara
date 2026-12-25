#!/usr/bin/env python3
"""Negative and metamorphic controls for requirements_register.py."""

from __future__ import annotations

import copy
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import requirements_register as rr  # noqa: E402


class RequirementsRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
        cls.leaf_ids = rr.collect_leaf_ids(ROOT)
        cls.reg = rr.load_register(ROOT / rr.REGISTER_PATH)

    def errors_for(self, mutate) -> list[str]:
        candidate = copy.deepcopy(self.reg)
        mutate(candidate)
        return rr.validate_register(candidate, self.roadmap, self.leaf_ids)

    def assert_error_contains(self, errors: list[str], needle: str) -> None:
        self.assertTrue(errors, f"expected validation failure containing {needle!r}, got green")
        joined = "\n".join(errors)
        self.assertIn(needle, joined)

    def test_01_baseline_is_valid(self) -> None:
        self.assertEqual(rr.validate_register(self.reg, self.roadmap, self.leaf_ids), [])

    def test_02_input_array_order_does_not_change_generated_views(self) -> None:
        reordered = copy.deepcopy(self.reg)
        reordered["requirements"].reverse()
        reordered["profiles"].reverse()
        reordered["subcriteria"].reverse()
        self.assertEqual(rr.validate_register(reordered, self.roadmap, self.leaf_ids), [])
        self.assertEqual(rr.render_views(self.reg), rr.render_views(reordered))

    def test_03_duplicate_requirement_id_rejected(self) -> None:
        def m(r):
            r["requirements"][1]["id"] = r["requirements"][0]["id"]
        self.assert_error_contains(self.errors_for(m), "duplicate requirement IDs")

    def test_04_missing_ledger_requirement_rejected(self) -> None:
        def m(r):
            r["requirements"] = [x for x in r["requirements"] if x["id"] != "SD-01"]
        self.assert_error_contains(self.errors_for(m), "differ from ROADMAP 4.8.1")

    def test_05_unresolved_anchor_rejected(self) -> None:
        def m(r):
            r["requirements"][0]["anchor"]["section_heading"] = "## nonexistent heading"
        self.assert_error_contains(self.errors_for(m), "unresolved anchor")

    def test_06_wrong_text_hash_rejected(self) -> None:
        def m(r):
            r["requirements"][0]["text_sha256"] = "0" * 64
        self.assert_error_contains(self.errors_for(m), "text_sha256 mismatch")

    def test_07_subcriterion_cycle_rejected(self) -> None:
        def m(r):
            s = next(x for x in r["subcriteria"] if x["id"] == "SD-G0-CORE")
            s["requires"].append("SD-G1-CORE")
        self.assert_error_contains(self.errors_for(m), "subcriterion prerequisite cycle")

    def test_08_requirement_cycle_rejected(self) -> None:
        def m(r):
            a = r["requirements"][0]
            b = r["requirements"][1]
            a["requires"] = [b["id"]]
            b["requires"] = [a["id"]]
        self.assert_error_contains(self.errors_for(m), "requirement prerequisite cycle")

    def test_09_unknown_phase_subcriterion_and_union_mismatch(self) -> None:
        def m(r):
            r["requirements"][0]["phases"]["VERIFY"]["subcriteria"] = ["NO-SUCH-SUBCRIT"]
        errs = self.errors_for(m)
        self.assert_error_contains(errs, "unknown subcriterion NO-SUCH-SUBCRIT")
        self.assert_error_contains(errs, "union of phase subcriteria")

    def test_10_nonexistent_task_tree_leaf_rejected(self) -> None:
        def m(r):
            r["requirements"][0]["task_tree_nodes"].append("SD-G9.99")
        self.assert_error_contains(self.errors_for(m), "does not exist in docs/tasks/")

    def test_11_bare_passed_closure_rejected(self) -> None:
        def m(r):
            r["requirements"][0]["actual"]["status"] = "PASSED"
        errs = self.errors_for(m)
        self.assert_error_contains(errs, "unsupported PASSED closure: no evidence cited")
        self.assert_error_contains(errs, "artifact_configuration must be PINNED")
        self.assert_error_contains(errs, "concrete owner and independent reviewer must be assigned")

    def test_12_passed_closure_with_evidence_but_unassigned_reviewer_rejected(self) -> None:
        def m(r):
            r["requirements"][0]["actual"].update({
                "status": "PASSED", "disposition": "completed", "digest": "a" * 64,
                "evidence": ["requirements/views/phase-worklists.md"],
            })
            r["requirements"][0]["artifact_configuration"].update({"status": "PINNED", "pin": "sha256:" + "b" * 64})
        self.assert_error_contains(self.errors_for(m), "concrete owner and independent reviewer must be assigned")

    def test_13_na_without_review_rejected_and_with_review_accepted(self) -> None:
        def bad(r):
            r["requirements"][0]["actual"]["status"] = "N/A"
        self.assert_error_contains(self.errors_for(bad), "N/A requires reviewed na_review")

        def good(r):
            r["requirements"][0]["actual"]["status"] = "N/A"
            r["requirements"][0]["na_review"] = {
                "reason": "feature outside declared profile scope",
                "approver": "maintainer (explicit review record required)",
                "record": "docs/decisions/example-review-record.md",
            }
        self.assertEqual(self.errors_for(good), [])

    def test_14_ledger_parity_and_roadmap_digest_drift_rejected(self) -> None:
        def m(r):
            r["requirements"][0]["ledger"]["oracle"] = "tampered oracle"
            r["roadmap"]["sha256"] = "f" * 64
        errs = self.errors_for(m)
        self.assert_error_contains(errs, "ledger design fields diverge")
        self.assert_error_contains(errs, "roadmap.sha256 does not match")

    def test_15_duplicate_test_id_rejected(self) -> None:
        def m(r):
            r["requirements"][1]["test_id"] = r["requirements"][0]["test_id"]
        self.assert_error_contains(self.errors_for(m), "duplicate test_id")

    def test_16_cli_check_detects_tampered_generated_view(self) -> None:
        target_root = ROOT / "target"
        target_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="reg-check-", dir=target_root) as td:
            tmp = Path(td)
            (tmp / "requirements" / "views").mkdir(parents=True)
            shutil.copy2(ROOT / rr.REGISTER_PATH, tmp / rr.REGISTER_PATH)
            shutil.copy2(ROOT / "ROADMAP.md", tmp / "ROADMAP.md")
            for rel in rr.VIEW_PATHS:
                shutil.copy2(ROOT / rel, tmp / rel)
            shutil.copytree(ROOT / "docs" / "tasks", tmp / "docs" / "tasks")
            self.assertEqual(rr.check_all(tmp), 0)
            victim = tmp / "requirements" / "views" / "phase-worklists.md"
            victim.write_text(victim.read_text(encoding="utf-8") + "\nstale edit\n", encoding="utf-8")
            self.assertEqual(rr.check_all(tmp), 1)

    def test_17_sync_updates_hashes_but_never_ledger_fields(self) -> None:
        target_root = ROOT / "target"
        target_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="reg-sync-", dir=target_root) as td:
            tmp = Path(td)
            (tmp / "requirements" / "views").mkdir(parents=True)
            shutil.copy2(ROOT / rr.REGISTER_PATH, tmp / rr.REGISTER_PATH)
            shutil.copytree(ROOT / "docs" / "tasks", tmp / "docs" / "tasks")
            for rel in rr.VIEW_PATHS:
                shutil.copy2(ROOT / rel, tmp / rel)

            # Editorial whitespace-only change at EOF changes roadmap sha256 but not blocks.
            edited = self.roadmap.rstrip("\n") + "\n\n"
            (tmp / "ROADMAP.md").write_text(edited, encoding="utf-8")
            self.assertEqual(rr.check_all(tmp), 1)
            self.assertEqual(rr.sync_hashes(tmp), 0)
            self.assertEqual(rr.check_all(tmp), 0)

            # A change to a 4.8.1 parity cell is NOT auto-blessed by sync.
            edited2 = edited.replace("| G1, G3, G4 |", "| G1, G4 |", 1)
            if edited2 != edited:
                (tmp / "ROADMAP.md").write_text(edited2, encoding="utf-8")
                self.assertEqual(rr.sync_hashes(tmp), 1)


if __name__ == "__main__":
    unittest.main()
