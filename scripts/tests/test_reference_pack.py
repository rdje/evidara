#!/usr/bin/env python3
"""Unit, permutation and RED-control tests for EVD-PLAN-1 reference pack compiler."""

from __future__ import annotations

import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "conformance" / "pack"))
import reference_pack as rp  # noqa: E402


class ReferencePackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pp = rp.load_json(ROOT / rp.PROFILE_PATH)
        cls.vectors = rp.load_json(ROOT / rp.VECTORS_PATH)
        cls.codec_profile = rp.rc.load_profile(ROOT)

    def compile_case(self, name, **over):
        c = next(x for x in self.vectors["cases"] if x["name"] == name)
        m = over.get("manifest", copy.deepcopy(c["manifest"]))
        ast = over.get("ast", copy.deepcopy(c["ast"]))
        prof = over.get("profile", c["profile"])
        sv = over.get("session_validators", copy.deepcopy(c["session_validators"]))
        caps = over.get("session_capabilities", copy.deepcopy(c["session_capabilities"]))
        return rp.compile_pack(m, ast, prof, sv, caps, self.pp, self.codec_profile)

    def test_01_suite_exact_counts(self):
        self.assertEqual(rp.run_suite(), {"positive_cases": 3, "negative_cases": 28, "profiles_checked": 10, "operators_checked": 10})

    def test_02_node_array_permutation_invariant_pack_id(self):
        for c in self.vectors["cases"]:
            base = self.compile_case(c["name"])
            nodes = c["ast"]["nodes"]
            for perm in (list(reversed(nodes)), nodes[2:] + nodes[:2]):
                ast = {"nodes": copy.deepcopy(perm)}
                got = self.compile_case(c["name"], ast=ast)
                self.assertEqual(got["pack_id"], base["pack_id"], c["name"])
                self.assertEqual([n["id"] for n in got["plan"]["nodes"]], [n["id"] for n in base["plan"]["nodes"]])

    def test_03_map_charge_counts_convert_expressions(self):
        base = self.compile_case("neutral_schedule_REF")["plan"]
        map_node = next(n for n in base["nodes"] if n["op"] == "Map" and "code" in n["fields_out"] and n["charge"]["validator_calls"] == 1)
        self.assertEqual(map_node["charge"]["validator_calls"], 1)

        c = next(x for x in self.vectors["cases"] if x["name"] == "neutral_schedule_REF")
        ast = copy.deepcopy(c["ast"])
        mnode = next(n for n in ast["nodes"] if n["id"] == "n_map_code")
        mnode["assign"]["code2"] = copy.deepcopy(mnode["assign"]["code"])
        # Add schema optional field or check charge only (Emit field_map unchanged, assign extra field fine).
        plan = self.compile_case("neutral_schedule_REF", ast=ast)["plan"]
        mnode_out = next(n for n in plan["nodes"] if n["id"] == "n_map_code")
        self.assertEqual(mnode_out["charge"]["validator_calls"], 2)
        base_total = base["static_charge_upper_bound"]["validator_calls"]
        self.assertEqual(plan["static_charge_upper_bound"]["validator_calls"], base_total + mnode_out["max_card"])

    def test_04_omitted_binding_fields_explicitly_recorded(self):
        plan = self.compile_case("neutral_schedule_REF")["plan"]
        emit = next(n for n in plan["nodes"] if n["op"] == "Emit")
        self.assertIn("locator", emit["omitted_binding_fields"])
        self.assertIn("code_text", emit["omitted_binding_fields"])
        self.assertNotIn("code", emit["omitted_binding_fields"])
        self.assertNotIn("label", emit["omitted_binding_fields"])

    def test_05_pack_id_domain_and_canonical_stability(self):
        for c in self.vectors["cases"]:
            got = self.compile_case(c["name"])
            self.assertTrue(got["pack_id"].startswith("evidara:pack.v1:sha256:"))
            self.assertEqual(got, self.compile_case(c["name"]))

    def test_06_parse_never_claims_complete_and_observe_pure_gate(self):
        with self.assertRaises(rp.PlanError) as ctx:
            c = next(x for x in self.vectors["cases"] if x["name"] == "parse_union_REF_reference_binding")
            ast = copy.deepcopy(c["ast"])
            ast["nodes"][1]["completeness"] = "complete"
            self.compile_case(c["name"], ast=ast)
        self.assertEqual(ctx.exception.code, "COMPLETENESS_OVERCLAIM")

    def test_07_explicit_cross_product_still_never_flattens_locator_collision(self):
        c = next(x for x in self.vectors["cases"] if x["name"] == "neutral_schedule_REF")
        ast = copy.deepcopy(c["ast"])
        j = next(n for n in ast["nodes"] if n["id"] == "n_join")
        j["on"] = []
        j["allow_cross_product"] = True
        with self.assertRaises(rp.PlanError) as ctx:
            self.compile_case(c["name"], ast=ast)
        self.assertEqual(ctx.exception.code, "FIELD_COLLISION")

    def test_08_falsify_tampered_expected_pack_id_turns_red(self):
        target = ROOT / "target"
        target.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="pack-test-", dir=target) as td:
            tmp = Path(td)
            (tmp / "conformance" / "pack").mkdir(parents=True)
            (tmp / "conformance" / "codec").mkdir(parents=True)
            (tmp / "requirements").mkdir(parents=True)
            for src, rel in [
                (ROOT / "conformance" / "pack" / "plan_profile.json", "conformance/pack/plan_profile.json"),
                (ROOT / "conformance" / "codec" / "profile.json", "conformance/codec/profile.json"),
                (ROOT / "requirements" / "register.json", "requirements/register.json"),
            ]:
                shutil.copy2(src, tmp / rel)
            vectors = copy.deepcopy(self.vectors)
            vectors["cases"][0]["expected_pack_id"] = "evidara:pack.v1:sha256:" + "0" * 64
            (tmp / rp.VECTORS_PATH).write_text(json.dumps(vectors), encoding="utf-8")
            with self.assertRaises(AssertionError):
                rp.run_suite(tmp)

    def test_09_falsify_tampered_negative_expectation_turns_red(self):
        target = ROOT / "target"
        target.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="pack-test-", dir=target) as td:
            tmp = Path(td)
            (tmp / "conformance" / "pack").mkdir(parents=True)
            (tmp / "conformance" / "codec").mkdir(parents=True)
            (tmp / "requirements").mkdir(parents=True)
            for src, rel in [
                (ROOT / "conformance" / "pack" / "plan_profile.json", "conformance/pack/plan_profile.json"),
                (ROOT / "conformance" / "codec" / "profile.json", "conformance/codec/profile.json"),
                (ROOT / "requirements" / "register.json", "requirements/register.json"),
            ]:
                shutil.copy2(src, tmp / rel)
            vectors = copy.deepcopy(self.vectors)
            vectors["negative_cases"][0]["expected_error"] = "NO_SUCH_ERROR"
            (tmp / rp.VECTORS_PATH).write_text(json.dumps(vectors), encoding="utf-8")
            with self.assertRaises(AssertionError):
                rp.run_suite(tmp)


if __name__ == "__main__":
    unittest.main()
