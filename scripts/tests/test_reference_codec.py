#!/usr/bin/env python3
"""Behavior, metamorphic and falsification tests for EVD-CJ1 reference codec."""

from __future__ import annotations

import copy
import json
import shutil
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "conformance" / "codec"))
import reference_codec as rc  # noqa: E402


class ReferenceCodecTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.profile = rc.load_profile()

    def test_01_vector_suite_exact_counts(self):
        self.assertEqual(rc.run_vector_suite(ROOT), (28, 279))

    def temp_corpus(self):
        target = ROOT / "target"
        target.mkdir(exist_ok=True)
        td = tempfile.TemporaryDirectory(prefix="codec-test-", dir=target)
        tmp = Path(td.name)
        (tmp / "conformance" / "codec").mkdir(parents=True)
        for name in ("profile.json", "vectors.json", "schema.json"):
            shutil.copy2(ROOT / "conformance" / "codec" / name, tmp / "conformance" / "codec" / name)
        self.addCleanup(td.cleanup)
        return tmp

    def test_02_falsify_tampered_expected_canonical_string_turns_red(self):
        tmp = self.temp_corpus()
        vp = tmp / rc.VECTORS_PATH
        data = json.loads(vp.read_text(encoding="utf-8"))
        data["positive_values"][0]["expected_canonical_utf8"] = '{"t":"missing"}'
        vp.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(AssertionError):
            rc.run_vector_suite(tmp)

    def test_03_falsify_tampered_expected_digest_turns_red(self):
        tmp = self.temp_corpus()
        vp = tmp / rc.VECTORS_PATH
        data = json.loads(vp.read_text(encoding="utf-8"))
        data["schema_records"][0]["expected_canonical_sha256"] = "0" * 64
        vp.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(AssertionError):
            rc.run_vector_suite(tmp)

    def test_04_falsify_profile_limit_change_breaks_pinned_profile_sha(self):
        tmp = self.temp_corpus()
        pp = tmp / rc.PROFILE_PATH
        prof = json.loads(pp.read_text(encoding="utf-8"))
        prof["max_int_digits"] = 512
        pp.write_text(json.dumps(prof), encoding="utf-8")
        with self.assertRaises(rc.CodecError) as ctx:
            rc.run_vector_suite(tmp)
        self.assertEqual(ctx.exception.code, "DIGEST_MISMATCH")

    def test_05_decimal_scale_identity_vs_numeric_equality(self):
        a = {"t": "dec", "coeff": "120", "scale": "2"}
        b = {"t": "dec", "coeff": "12", "scale": "1"}
        ba = rc.canonical_value_bytes(a, self.profile)
        bb = rc.canonical_value_bytes(b, self.profile)
        self.assertNotEqual(ba, bb)
        self.assertEqual(rc.decimal_to_rational(a), rc.decimal_to_rational(b))

    def test_06_non_ascii_digits_rejected(self):
        with self.assertRaises(rc.CodecError) as ctx:
            rc.canonical_value_bytes({"t": "int", "v": "٢"}, self.profile)
        self.assertEqual(ctx.exception.code, "INT_FORMAT")

    def test_07_unicode_normalization_not_implicit_and_domain_separated(self):
        nfd = {"t": "str", "v": "e\u0301"}
        nfc = {"t": "str", "v": "\xe9"}
        self.assertEqual(unicodedata.normalize("NFC", nfd["v"]), nfc["v"])
        ba = rc.canonical_value_bytes(nfd, self.profile)
        bb = rc.canonical_value_bytes(nfc, self.profile)
        self.assertNotEqual(ba, bb)
        id_a = rc.make_id("artifact", ba, self.profile)
        id_v = rc.make_id("view", ba, self.profile)
        self.assertNotEqual(id_a, id_v)
        rc.verify_id(id_a, "artifact", ba, self.profile)
        with self.assertRaises(rc.CodecError) as ctx:
            rc.verify_id(id_a, "view", ba, self.profile)
        self.assertEqual(ctx.exception.code, "DIGEST_DOMAIN_MISMATCH")

    def test_08_surrogate_pair_escape_on_wire_not_canonical(self):
        raw = b'{"t":"str","v":"\\ud83d\\ude00"}'
        with self.assertRaises(rc.CodecError) as ctx:
            rc.decode_canonical(raw, self.profile)
        self.assertEqual(ctx.exception.code, "NON_CANONICAL_BYTES")

    def test_09_identity_and_crlf_mappings_exact_intervals(self):
        raw = b"a\r\nb"
        idv = rc.build_view(raw, "identity.v1", self.profile)
        self.assertEqual(idv["view_bytes"], raw)
        self.assertEqual(rc.map_view_range_to_original(idv, 1, 3)["spans"], [[1, 3]])

        crlf = rc.build_view(raw, "crlf_to_lf.v1", self.profile)
        self.assertEqual(crlf["view_bytes"], b"a\nb")
        mapped = rc.map_view_range_to_original(crlf, 1, 2)
        self.assertEqual(mapped["spans"], [[1, 3]])
        self.assertFalse(mapped["view_alone_invertible"])
        self.assertEqual(mapped["relation"], "many_to_one")
        with self.assertRaises(rc.CodecError) as ctx:
            rc.map_view_range_to_original(crlf, 1, 1)
        self.assertEqual(ctx.exception.code, "UNRESOLVED_PRECISION")

    def test_10_bom_and_invalid_utf8_source_policy(self):
        bom_raw = b"\xef\xbb\xbfabc"
        v = rc.build_view(bom_raw, "identity.v1", self.profile)
        self.assertEqual(v["view_bytes"], bom_raw)
        self.assertEqual(len(v["view_bytes"]), 6)
        with self.assertRaises(rc.CodecError) as ctx:
            rc.build_view(b"\xff\xfe", "identity.v1", self.profile)
        self.assertEqual(ctx.exception.code, "INVALID_UTF8")

    def test_11_nfc_preserves_scalars_and_refuses_guessed_inverse(self):
        raw = "e\u0301".encode("utf-8")
        v = rc.build_view(raw, "nfc.v1", self.profile)
        self.assertEqual(v["view_bytes"], "\xe9".encode("utf-8"))
        with self.assertRaises(rc.CodecError) as ctx:
            rc.map_view_range_to_original(v, 0, 2)
        self.assertEqual(ctx.exception.code, "UNRESOLVED_PRECISION")

    def test_12_bundle_relation_integrity_and_tuple_membership(self):
        good = {
            "observations": [{"observation_id": "o1"}],
            "candidates": [
                {"candidate_id": "c1", "observation_refs": ["o1"], "derivation_ids": ["d1"]},
                {"candidate_id": "c2", "observation_refs": ["o1"], "derivation_ids": ["d2"]},
            ],
            "relations": [{"candidate_ids": ["c1", "c2"], "allowed_tuples": [["c1"], ["c2"]]}],
        }
        rc.validate_bundle(good, self.profile)
        bad = copy.deepcopy(good)
        bad["relations"][0]["allowed_tuples"] = [["c1", "c2"]]
        # Tuples can be multi-candidate when group allows them; test cross-group unknown ID instead.
        bad["relations"][0]["allowed_tuples"] = [["c3"]]
        with self.assertRaises(rc.CodecError) as ctx:
            rc.validate_bundle(bad, self.profile)
        self.assertEqual(ctx.exception.code, "TUPLE_MEMBER_MISMATCH")

    def test_13_claim_predicate_and_closure_axes(self):
        base = {"disposition": "completed", "coverage": "incomplete", "identity_current": True, "premises_resolved": True}
        ok = rc.evaluate_claim({**base, "requested_claim": "checked_predicate_rejection", "predicate_status": "false"}, self.profile)
        self.assertTrue(ok["allow"])
        no_cov = rc.evaluate_claim({**base, "coverage": "complete", "closure_attested": False,
                                    "requested_claim": "uniqueness", "certificate_checked": True, "solutions_found": 1}, self.profile)
        self.assertFalse(no_cov["allow"])
        pending = rc.evaluate_claim({**base, "disposition": "pending", "coverage": "complete", "closure_attested": True,
                                     "requested_claim": "scoped_exhaustive_absence", "exclusion_checked": True}, self.profile)
        self.assertFalse(pending["allow"])


if __name__ == "__main__":
    unittest.main()
