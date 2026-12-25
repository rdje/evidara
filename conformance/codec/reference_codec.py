#!/usr/bin/env python3
"""Independent stdlib reference for EVIDARA canonical exact codec EVD-CJ1 and status algebra.

This is a G0 reference oracle and vector checker, not a production engine. The production Rust
implementation (SD-G1.2) must match the pinned canonical bytes and SHA-256 vectors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROFILE_PATH = "conformance/codec/profile.json"
VECTORS_PATH = "conformance/codec/vectors.json"

TAG_FIELDS = {
    "null": {"t"},
    "missing": {"t"},
    "unknown": {"t", "reason"},
    "bool": {"t", "v"},
    "str": {"t", "v"},
    "bytes": {"t", "v"},
    "int": {"t", "v"},
    "rat": {"t", "num", "den"},
    "dec": {"t", "coeff", "scale"},
    "qty": {"t", "value", "unit"},
    "list": {"t", "items"},
    "set": {"t", "items"},
    "map": {"t", "entries"},
    "rec": {"t", "name", "fields"},
}
CLAIM_KINDS = {
    "existential_witness",
    "checked_predicate_rejection",
    "scoped_exhaustive_absence",
    "exact_bound",
    "optimum",
    "uniqueness",
    "application_admission",
}
UNIVERSAL_CLAIMS = {"scoped_exhaustive_absence", "exact_bound", "optimum", "uniqueness"}


class CodecError(Exception):
    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code
        self.detail = detail


def check_scalars(s: str) -> None:
    for ch in s:
        o = ord(ch)
        if 0xD800 <= o <= 0xDFFF:
            raise CodecError("SURROGATE_FORBIDDEN", f"U+{o:04X}")


def canonical_int_str(raw: str, max_digits: int, strict: bool) -> str:
    if not isinstance(raw, str):
        raise CodecError("TYPE_ERROR", "integer must be a decimal string")
    if not (raw.isascii() and raw.lstrip("-").isdigit() and raw != "-" and not raw.startswith("--")):
        raise CodecError("INT_FORMAT", raw[:40])
    neg = raw.startswith("-")
    digits = raw[1:] if neg else raw
    digits = digits.lstrip("0") or "0"
    if digits == "0":
        out = "0"
    else:
        out = ("-" + digits) if neg else digits
    if len(digits) > max_digits:
        raise CodecError("LIMIT_INT_DIGITS", f"{len(digits)} > {max_digits}")
    if strict and raw != out:
        raise CodecError("NON_CANONICAL_VALUE", f"int {raw!r} != {out!r}")
    return out


def canonical_nonnegative_str(raw: str, max_digits: int, strict: bool, max_value: int | None = None) -> str:
    out = canonical_int_str(raw, max_digits, strict=False)
    if out.startswith("-"):
        raise CodecError("DECIMAL_SCALE_INVALID", raw)
    if max_value is not None and int(out) > max_value:
        raise CodecError("DECIMAL_SCALE_INVALID", f"scale {out} > {max_value}")
    if strict and raw != out:
        raise CodecError("NON_CANONICAL_VALUE", f"scale {raw!r} != {out!r}")
    return out


def emit_json_string(s: str) -> str:
    check_scalars(s)
    escapes = {'"': '\\"', "\\": "\\\\", "\b": "\\b", "\f": "\\f", "\n": "\\n", "\r": "\\r", "\t": "\\t"}
    parts = ['"']
    for ch in s:
        if ch in escapes:
            parts.append(escapes[ch])
        elif ord(ch) < 0x20:
            parts.append(f"\\u{ord(ch):04x}")
        else:
            parts.append(ch)
    parts.append('"')
    return "".join(parts)


def emit_json(obj) -> str:
    if obj is True:
        return "true"
    if obj is False:
        return "false"
    if obj is None:
        return "null"
    if isinstance(obj, str):
        return emit_json_string(obj)
    if isinstance(obj, list):
        return "[" + ",".join(emit_json(x) for x in obj) + "]"
    if isinstance(obj, dict):
        keys = sorted(obj.keys(), key=lambda k: k.encode("utf-8"))
        return "{" + ",".join(emit_json_string(k) + ":" + emit_json(obj[k]) for k in keys) + "}"
    raise CodecError("TYPE_ERROR", f"non-canonical JSON primitive {type(obj).__name__}")


def canonical_value_bytes(value: dict, profile: dict) -> bytes:
    norm = normalize_value(value, profile, strict=False)
    return emit_json(norm).encode("utf-8")


def normalize_value(value, profile: dict, strict: bool, depth: int = 1):
    if depth > profile["max_depth"]:
        raise CodecError("LIMIT_DEPTH", str(depth))
    if not isinstance(value, dict):
        raise CodecError("TYPE_ERROR", "every canonical value is a tagged object")
    t = value.get("t")
    if not isinstance(t, str) or t not in TAG_FIELDS:
        raise CodecError("UNKNOWN_TAG", str(t))
    if set(value.keys()) != TAG_FIELDS[t]:
        raise CodecError("UNKNOWN_FIELD" if set(value.keys()) - TAG_FIELDS[t] else "SCHEMA_MISMATCH",
                         f"{t}: fields {sorted(value.keys())} != {sorted(TAG_FIELDS[t])}")

    def rec_dict(d):
        if not isinstance(d, dict):
            raise CodecError("TYPE_ERROR", "expected object")
        out = {}
        for k, v in d.items():
            if not isinstance(k, str):
                raise CodecError("TYPE_ERROR", "field names must be strings")
            check_scalars(k)
            if len(k.encode("utf-8")) > profile["max_str_bytes"]:
                raise CodecError("LIMIT_STR_BYTES", "field name")
            out[k] = normalize_value(v, profile, strict, depth + 1)
        return dict(sorted(out.items(), key=lambda kv: kv[0].encode("utf-8")))

    if t == "null" or t == "missing":
        return {"t": t}
    if t == "unknown":
        r = value["reason"]
        if not isinstance(r, str) or not r:
            raise CodecError("SCHEMA_MISMATCH", "unknown reason must be non-empty string")
        check_scalars(r)
        return {"t": "unknown", "reason": r}
    if t == "bool":
        if not isinstance(value["v"], bool):
            raise CodecError("TYPE_ERROR", "bool v")
        return {"t": "bool", "v": value["v"]}
    if t == "str":
        v = value["v"]
        if not isinstance(v, str):
            raise CodecError("TYPE_ERROR", "str v")
        check_scalars(v)
        if len(v.encode("utf-8")) > profile["max_str_bytes"]:
            raise CodecError("LIMIT_STR_BYTES", str(len(v)))
        return {"t": "str", "v": v}
    if t == "bytes":
        v = value["v"]
        if not isinstance(v, str) or len(v) % 2 or any(c not in "0123456789abcdefABCDEF" for c in v):
            raise CodecError("BYTES_FORMAT", "expected even lowercase hex")
        if strict and v != v.lower():
            raise CodecError("NON_CANONICAL_VALUE", "uppercase hex")
        return {"t": "bytes", "v": v.lower()}
    if t == "int":
        return {"t": "int", "v": canonical_int_str(value["v"], profile["max_int_digits"], strict)}
    if t == "rat":
        n = canonical_int_str(value["num"], profile["max_int_digits"], False)
        d = canonical_int_str(value["den"], profile["max_int_digits"], False)
        ni, di = int(n), int(d)
        if di == 0:
            raise CodecError("RATIONAL_ZERO_DENOM", "denominator zero")
        g = math.gcd(abs(ni), di)
        ni, di = ni // g, di // g
        if di < 0:
            ni, di = -ni, -di
        if di <= 0 or math.gcd(abs(ni), di) != 1 or di < 1:
            raise CodecError("RATIONAL_INVALID", "non-positive denominator")
        cn, cd = str(ni), str(di)
        if strict and (value["num"] != cn or value["den"] != cd):
            raise CodecError("RATIONAL_NOT_REDUCED", f"{value['num']}/{value['den']}")
        return {"t": "rat", "num": cn, "den": cd}
    if t == "dec":
        coeff = canonical_int_str(value["coeff"], profile["max_int_digits"], strict)
        scale = canonical_nonnegative_str(value["scale"], profile["max_int_digits"], strict, profile["max_scale"])
        return {"t": "dec", "coeff": coeff, "scale": scale}
    if t == "qty":
        unit = value["unit"]
        if not isinstance(unit, str) or not unit:
            raise CodecError("SCHEMA_MISMATCH", "qty unit must be non-empty string")
        check_scalars(unit)
        return {"t": "qty", "value": normalize_value(value["value"], profile, strict, depth + 1), "unit": unit}
    if t in ("list", "set"):
        items = value["items"]
        if not isinstance(items, list):
            raise CodecError("TYPE_ERROR", f"{t} items list")
        norm_items = [normalize_value(x, profile, strict, depth + 1) for x in items]
        if t == "set":
            keyed = [(emit_json(x).encode("utf-8"), x) for x in norm_items]
            keyed.sort(key=lambda kv: kv[0])
            for i in range(1, len(keyed)):
                if keyed[i][0] == keyed[i - 1][0]:
                    raise CodecError("DUPLICATE_SET_MEMBER", "set contains duplicate canonical member")
            return {"t": "set", "items": [x for _, x in keyed]}
        return {"t": "list", "items": norm_items}
    if t == "map":
        entries = value["entries"]
        if not isinstance(entries, list):
            raise CodecError("TYPE_ERROR", "map entries list")
        norm_entries = []
        for pair in entries:
            if not isinstance(pair, list) or len(pair) != 2:
                raise CodecError("SCHEMA_MISMATCH", "map entry must be [key, value]")
            k = normalize_value(pair[0], profile, strict, depth + 1)
            v = normalize_value(pair[1], profile, strict, depth + 1)
            norm_entries.append((emit_json(k).encode("utf-8"), k, v))
        norm_entries.sort(key=lambda x: x[0])
        for i in range(1, len(norm_entries)):
            if norm_entries[i][0] == norm_entries[i - 1][0]:
                raise CodecError("DUPLICATE_MAP_KEY", "map contains duplicate canonical key")
        return {"t": "map", "entries": [[k, v] for _, k, v in norm_entries]}
    if t == "rec":
        name = value["name"]
        if not isinstance(name, str) or not name:
            raise CodecError("SCHEMA_MISMATCH", "rec name non-empty")
        return {"t": "rec", "name": name, "fields": rec_dict(value["fields"])}
    raise CodecError("UNKNOWN_TAG", str(t))


class NodeCounter:
    def __init__(self, max_nodes: int, max_depth: int) -> None:
        self.n = 0
        self.max_nodes = max_nodes
        self.max_depth = max_depth

    def walk(self, node, depth: int = 0) -> None:
        if depth > self.max_depth:
            raise CodecError("LIMIT_DEPTH", str(depth))
        self.n += 1
        if self.n > self.max_nodes:
            raise CodecError("LIMIT_NODES", str(self.n))
        if isinstance(node, dict):
            for k, v in node.items():
                check_scalars(k)
                self.walk(v, depth + 1)
        elif isinstance(node, list):
            for v in node:
                self.walk(v, depth + 1)
        elif isinstance(node, str):
            check_scalars(node)


def decode_canonical(data: bytes, profile: dict) -> tuple[dict, bytes]:
    if not isinstance(data, (bytes, bytearray)):
        raise CodecError("TYPE_ERROR", "wire input must be bytes")
    if len(data) > profile["max_bytes"]:
        raise CodecError("LIMIT_BYTES", f"{len(data)} > {profile['max_bytes']}")
    try:
        text = bytes(data).decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise CodecError("INVALID_UTF8", str(exc)) from exc

    def pairs_hook(pairs):
        d = {}
        for k, v in pairs:
            if k in d:
                raise CodecError("DUPLICATE_KEY", k)
            d[k] = v
        return d

    def reject_num(_):
        raise CodecError("BARE_NUMBER_FORBIDDEN", "bare JSON numbers are forbidden in EVD-CJ1")

    try:
        parsed = json.loads(text, object_pairs_hook=pairs_hook, parse_int=reject_num,
                            parse_float=reject_num, parse_constant=reject_num)
    except CodecError:
        raise
    except json.JSONDecodeError as exc:
        raise CodecError("JSON_SYNTAX", str(exc)) from exc

    NodeCounter(profile["max_nodes"], profile["max_depth"]).walk(parsed)
    norm = normalize_value(parsed, profile, strict=True)
    out = emit_json(norm).encode("utf-8")
    if out != bytes(data):
        raise CodecError("NON_CANONICAL_BYTES", "wire bytes differ from canonical encoding")
    return norm, out


def make_id(domain: str, canonical_bytes: bytes, profile: dict) -> str:
    if domain not in profile["id_domains"]:
        raise CodecError("INVALID_DOMAIN", domain)
    prefix = (profile["digest_domain_prefix"] + domain).encode("ascii") + b"\x00"
    return f"evidara:{domain}.v1:sha256:{hashlib.sha256(prefix + canonical_bytes).hexdigest()}"


def verify_id(expected: str, domain: str, canonical_bytes: bytes, profile: dict) -> None:
    if not isinstance(expected, str) or not expected.startswith(f"evidara:{domain}.v1:sha256:"):
        raise CodecError("DIGEST_DOMAIN_MISMATCH", domain)
    if expected != make_id(domain, canonical_bytes, profile):
        raise CodecError("DIGEST_MISMATCH", domain)


def decimal_to_rational(dec_val: dict) -> tuple[int, int]:
    coeff = int(dec_val["coeff"])
    scale = int(dec_val["scale"])
    den = 10 ** scale
    g = math.gcd(abs(coeff), den)
    return coeff // g, den // g


def check_locator(loc: dict, artifact_bytes: bytes, view_bytes: bytes | None, profile: dict) -> None:
    if loc.get("precision") not in profile["precisions"] or loc.get("relation") not in profile["relations"]:
        raise CodecError("SCHEMA_MISMATCH", "bad locator precision/relation")
    domain = loc.get("coordinate_domain")
    if domain == "original_bytes":
        n = len(artifact_bytes)
    elif domain == "view_bytes":
        if view_bytes is None:
            raise CodecError("COORDINATE_DOMAIN_MISMATCH", "no view supplied")
        n = len(view_bytes)
    else:
        raise CodecError("COORDINATE_DOMAIN_MISMATCH", str(domain))
    s, e = loc.get("start"), loc.get("end")
    if not isinstance(s, int) or not isinstance(e, int) or s < 0 or e < s or e > n or loc.get("container_bytes") != n:
        raise CodecError("LOCATOR_OUT_OF_BOUNDS", f"[{s},{e}) over {n}")
    if loc.get("utf8_char_boundary", False):
        container = artifact_bytes if domain == "original_bytes" else view_bytes
        for pos in (s, e):
            if pos < len(container) and (container[pos] & 0xC0) == 0x80:
                raise CodecError("UTF8_BOUNDARY", str(pos))


def build_view(raw: bytes, recipe: str, profile: dict) -> dict:
    if recipe == "identity.v1":
        try:
            raw.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            raise CodecError("INVALID_UTF8", str(exc)) from exc
        view = raw
        segments = [{"view_start": 0, "view_end": len(view), "orig_start": 0, "orig_end": len(raw),
                     "relation": "one_to_one"}] if view else []
        view_alone_invertible = True
        subspan_precision = "exact"
    elif recipe == "crlf_to_lf.v1":
        try:
            raw.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            raise CodecError("INVALID_UTF8", str(exc)) from exc
        view_parts: list[bytes] = []
        segments = []
        pos = 0
        out_pos = 0
        i = 0
        while i < len(raw):
            if raw[i:i+2] == b"\r\n":
                seg_start = i
                # flush preceding literal run
                if i > pos:
                    chunk = raw[pos:i]
                    view_parts.append(chunk)
                    segments.append({"view_start": out_pos, "view_end": out_pos + len(chunk),
                                     "orig_start": pos, "orig_end": i, "relation": "one_to_one"})
                    out_pos += len(chunk)
                view_parts.append(b"\n")
                segments.append({"view_start": out_pos, "view_end": out_pos + 1,
                                 "orig_start": seg_start, "orig_end": seg_start + 2, "relation": "many_to_one"})
                out_pos += 1
                i += 2
                pos = i
            else:
                i += 1
        if pos < len(raw):
            chunk = raw[pos:]
            view_parts.append(chunk)
            segments.append({"view_start": out_pos, "view_end": out_pos + len(chunk),
                             "orig_start": pos, "orig_end": len(raw), "relation": "one_to_one"})
        view = b"".join(view_parts)
        view_alone_invertible = False
        subspan_precision = "exact"
    elif recipe == "nfc.v1":
        text = raw.decode("utf-8", errors="strict")
        norm_text = unicodedata.normalize("NFC", text)
        view = norm_text.encode("utf-8")
        segments = [{"view_start": 0, "view_end": len(view), "orig_start": 0, "orig_end": len(raw),
                     "relation": "many_to_one"}] if view or raw else []
        view_alone_invertible = False
        subspan_precision = "uncertain"
    else:
        raise CodecError("UNKNOWN_OPERATOR", recipe)

    return {
        "recipe": recipe,
        "unicode_version": profile["unicode_version"],
        "view_bytes": view,
        "segments": segments,
        "view_alone_invertible": view_alone_invertible,
        "subspan_precision": subspan_precision,
    }


def map_view_range_to_original(view: dict, vstart: int, vend: int) -> dict:
    vb = view["view_bytes"]
    if vstart < 0 or vend < vstart or vend > len(vb):
        raise CodecError("LOCATOR_OUT_OF_BOUNDS", f"[{vstart},{vend}) over {len(vb)}")
    if view["subspan_precision"] != "exact":
        raise CodecError("UNRESOLVED_PRECISION", f"mapping precision {view['subspan_precision']} cannot return exact original span")
    if vstart == vend:
        if not view["view_alone_invertible"]:
            raise CodecError("UNRESOLVED_PRECISION", "zero-width inverse undefined on non-identity view")
        for s in view["segments"]:
            if s["view_start"] <= vstart <= s["view_end"]:
                p = s["orig_start"] + (vstart - s["view_start"])
                return {"spans": [[p, p]], "precision": "exact", "relation": "one_to_one", "view_alone_invertible": True}
        raise CodecError("UNRESOLVED_PRECISION", "position outside mapped segments")

    overlapping = [s for s in view["segments"] if s["view_start"] < vend and s["view_end"] > vstart]
    if not overlapping or overlapping[0]["view_start"] > vstart or overlapping[-1]["view_end"] < vend:
        raise CodecError("UNRESOLVED_PRECISION", "range crosses segment boundary gap")
    orig_spans: list[list[int]] = []
    for s in overlapping:
        if s["relation"] == "one_to_one":
            os_ = s["orig_start"] + max(0, vstart - s["view_start"])
            oe_ = s["orig_end"] - max(0, s["view_end"] - vend)
        else:
            os_, oe_ = s["orig_start"], s["orig_end"]
        orig_spans.append([os_, oe_])
    merged: list[list[int]] = []
    for a, b in orig_spans:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    if len(merged) == 1 and view["view_alone_invertible"]:
        relation = "one_to_one"
    elif len(merged) > 1:
        relation = "discontinuous"
    else:
        relation = "many_to_one"
    return {"spans": merged, "precision": "exact", "relation": relation, "view_alone_invertible": view["view_alone_invertible"]}


def evaluate_claim(spec: dict, profile: dict) -> dict:
    claim = spec["requested_claim"]
    if claim not in CLAIM_KINDS:
        raise CodecError("UNKNOWN_CLAIM", claim)
    disp = spec["disposition"]
    cov = spec["coverage"]
    if disp not in profile["dispositions"] or cov not in profile["coverage_values"]:
        raise CodecError("SCHEMA_MISMATCH", "bad disposition or coverage")

    if claim == "application_admission":
        ok = spec.get("verifier_kind") == "V3" and spec.get("application_authority") is True and spec.get("premises_resolved") is True and spec.get("identity_current") is True
        return {"allow": ok, "reason": "APPLICATION_V3_ADMISSION" if ok else "EVIDARA_NO_ADMISSION_AUTHORITY"}

    if not spec.get("identity_current", False):
        return {"allow": False, "reason": "STALE_OR_WRONG_IDENTITY"}

    if claim == "existential_witness":
        preserved = disp not in ("invalid",)
        if disp == "fault" and not spec.get("independent_preservation", False):
            preserved = False
        ok = bool(spec.get("witness_checked")) and preserved and spec.get("premises_resolved", False)
        return {"allow": ok, "reason": "CHECKED_SCOPED_WITNESS" if ok else "WITNESS_NOT_GROUNDED_OR_PRESERVED"}

    if claim == "checked_predicate_rejection":
        ok = spec.get("predicate_status") == "false" and disp == "completed" and spec.get("premises_resolved", False)
        return {"allow": ok, "reason": "CHECKED_PREDICATE_FALSE" if ok else "PREDICATE_NOT_CHECKED_FALSE"}

    # Universal / bound / uniqueness claims.
    ok = (
        disp == "completed"
        and cov == "complete"
        and spec.get("closure_attested") is True
        and spec.get("premises_resolved") is True
        and (spec.get("certificate_checked") is True or (claim == "scoped_exhaustive_absence" and spec.get("exclusion_checked") is True))
    )
    if claim == "uniqueness" and spec.get("solutions_found") != 1:
        ok = False
    if claim == "scoped_exhaustive_absence" and spec.get("exclusion_checked") is not True:
        ok = False
    return {"allow": ok, "reason": "SCOPED_CLOSURE_PROVED" if ok else "UNPROVEN_SCOPE_CLOSURE_OR_BUDGET"}


def _no_dup(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise CodecError("DUPLICATE_KEY", k)
        d[k] = v
    return d


def load_json_strict(path: Path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_no_dup)


def load_profile(root: Path = ROOT) -> dict:
    p = load_json_strict(root / PROFILE_PATH)
    if p["codec_id"] != "EVD-CJ1":
        raise CodecError("SCHEMA_MISMATCH", "profile codec_id must be EVD-CJ1")
    return p


def validate_schema_record(value: dict, schema: dict, profile: dict) -> None:
    norm = normalize_value(value, profile, strict=False)
    if norm["t"] != "rec":
        raise CodecError("SCHEMA_MISMATCH", "record must have tag rec")
    name = norm["name"]
    if name not in schema["records"]:
        raise CodecError("SCHEMA_MISMATCH", f"unknown record name {name}")
    spec = schema["records"][name]
    fields = norm["fields"]
    missing = [k for k in spec["required"] if k not in fields]
    if missing:
        raise CodecError("SCHEMA_MISMATCH", f"{name} missing required fields {missing}")
    allowed = set(spec["required"]) | set(spec.get("optional", {}))
    unknown = sorted(set(fields) - allowed)
    if unknown and profile["deny_unknown_fields"]:
        raise CodecError("UNKNOWN_FIELD", f"{name}: {unknown}")
    sv = fields.get("schema_version")
    if not isinstance(sv, dict) or sv.get("v") != schema["schema_version"]:
        raise CodecError("SCHEMA_MISMATCH", "record schema_version mismatch")

    for k, tag in {**spec["required"], **spec.get("optional", {})}.items():
        if k in fields:
            fv = fields[k]
            expected_tag = tag.get("tag") if isinstance(tag, dict) else tag
            if isinstance(expected_tag, list):
                if fv["t"] not in expected_tag:
                    raise CodecError("SCHEMA_MISMATCH", f"{name}.{k} expected tags {expected_tag}, got {fv['t']}")
            elif fv["t"] != expected_tag:
                raise CodecError("SCHEMA_MISMATCH", f"{name}.{k} expected tag {expected_tag}, got {fv['t']}")
            if isinstance(tag, dict) and tag.get("domain"):
                prefix = f"evidara:{tag['domain']}.v1:sha256:"
                if not isinstance(fv.get("v"), str) or not fv["v"].startswith(prefix) or len(fv["v"]) != len(prefix) + 64:
                    raise CodecError("DIGEST_DOMAIN_MISMATCH", f"{name}.{k} expected domain {tag['domain']}")


def run_vector_suite(root: Path = ROOT) -> tuple[int, int]:
    profile = load_profile(root)
    vectors = load_json_strict(root / VECTORS_PATH)
    # Vector file pins profile JSON sha256 for exact profile identity (limits/rounding/Unicode included).
    prof_file_sha = hashlib.sha256((root / PROFILE_PATH).read_bytes()).hexdigest()
    if vectors.get("profile_file_sha256") != prof_file_sha:
        raise CodecError("DIGEST_MISMATCH", "profile.json sha256 differs from vectors.json pin")
    schema = load_json_strict(root / "conformance" / "codec" / "schema.json")

    pos_count = 0
    for v in vectors["positive_values"]:
        data = canonical_value_bytes(v["value"], profile)
        expected_text = v["expected_canonical_utf8"]
        expected_bytes = expected_text.encode("utf-8")
        if data != expected_bytes:
            raise AssertionError(f"positive vector {v['name']}: canonical bytes mismatch\n got={data!r}\n exp={expected_bytes!r}")
        digest = hashlib.sha256(data).hexdigest()
        if digest != v["expected_canonical_sha256"]:
            raise AssertionError(f"positive vector {v['name']}: sha256 mismatch")
        dec, out = decode_canonical(data, profile)
        if out != data or canonical_value_bytes(dec, profile) != data:
            raise AssertionError(f"positive vector {v['name']}: decode roundtrip mismatch")
        pos_count += 1

    for r in vectors["schema_records"]:
        rec_bytes = canonical_value_bytes(r["value"], profile)
        if hashlib.sha256(rec_bytes).hexdigest() != r["expected_canonical_sha256"]:
            raise AssertionError(f"schema record {r['name']} hash mismatch")
        validate_schema_record(r["value"], schema, profile)
        dec, _ = decode_canonical(rec_bytes, profile)
        validate_schema_record(dec, schema, profile)
        pos_count += 1

    neg_wire = 0
    for n in vectors["negative_wire"]:
        data = bytes.fromhex(n["wire_hex"])
        try:
            decode_canonical(data, profile)
        except CodecError as exc:
            if exc.code != n["expected_error"]:
                raise AssertionError(f"negative wire {n['name']}: got {exc.code}, expected {n['expected_error']}") from exc
            neg_wire += 1
        else:
            raise AssertionError(f"negative wire {n['name']}: unexpectedly accepted")

    neg_val = 0
    for n in vectors["negative_values"]:
        try:
            run_negative_operation(n, profile, schema)
        except CodecError as exc:
            if exc.code != n["expected_error"]:
                raise AssertionError(f"negative value {n['name']}: got {exc.code}, expected {n['expected_error']}") from exc
            neg_val += 1
        else:
            raise AssertionError(f"negative value {n['name']}: unexpectedly accepted")

    claim_ok = 0
    for c in vectors["claim_cases"]:
        verdict = evaluate_claim(c["input"], profile)
        if verdict["allow"] != c["expect_allow"]:
            raise AssertionError(f"claim vector {c['name']}: got {verdict}, expected allow={c['expect_allow']}")
        claim_ok += 1

    # Exhaustive safety property over dispositions x coverage x closure/flags combinations:
    # no universal claim may pass unless disposition=completed, coverage=complete, closure_attested,
    # premises_resolved, identity_current and certificate/exclusion proof flags hold.
    dispositions = profile["dispositions"]
    coverages = profile["coverage_values"]
    checked_combos = 0
    for disp in dispositions:
        for cov in coverages:
            for closure in (False, True):
                for premises in (False, True):
                    for ident in (False, True):
                        base = {
                            "disposition": disp, "coverage": cov, "closure_attested": closure,
                            "premises_resolved": premises, "identity_current": ident,
                            "witness_checked": True, "predicate_status": "false",
                            "certificate_checked": True, "exclusion_checked": True, "solutions_found": 1,
                        }
                        for kind in ("scoped_exhaustive_absence", "exact_bound", "optimum", "uniqueness"):
                            got = evaluate_claim({**base, "requested_claim": kind}, profile)["allow"]
                            expected = disp == "completed" and cov == "complete" and closure and premises and ident
                            if got != expected:
                                raise AssertionError(f"property invariant violated for {kind} with {base}")
                        checked_combos += 1
    return pos_count, neg_wire + neg_val + claim_ok + checked_combos


def run_negative_operation(n: dict, profile: dict, schema: dict) -> None:
    op = n["op"]
    a = n.get("args", {})
    if op == "encode":
        canonical_value_bytes(a["value"], profile)
    elif op == "schema_record":
        validate_schema_record(a["value"], schema, profile)
    elif op == "digest_domain":
        make_id(a["domain"], b"{}", profile)
    elif op == "verify_digest":
        verify_id(a["expected"], a["domain"], bytes.fromhex(a["wire_hex"]), profile)
    elif op == "locator":
        check_locator(a["locator"], bytes.fromhex(a["artifact_hex"]), bytes.fromhex(a["view_hex"]) if "view_hex" in a else None, profile)
    elif op == "map_inverse":
        view = build_view(bytes.fromhex(a["raw_hex"]), a["recipe"], profile)
        map_view_range_to_original(view, a["vstart"], a["vend"])
    elif op == "stale_binding":
        for key in ("artifact", "pack", "context"):
            if a["recorded"][key] != a["current"][key]:
                raise CodecError("STALE_IDENTITY", key)
    elif op == "bundle":
        validate_bundle(a["bundle"], profile)
    elif op == "claim":
        verdict = evaluate_claim(a["input"], profile)
        if not verdict["allow"]:
            raise CodecError("CLAIM_FORBIDDEN", a["input"]["requested_claim"])
    else:
        raise CodecError("UNKNOWN_OPERATOR", op)


def validate_bundle(bundle: dict, profile: dict) -> None:
    """Minimal referential and tuple-membership integrity check for V17-SD-02 graphs."""
    obs = {o["observation_id"] for o in bundle.get("observations", [])}
    cands = {c["candidate_id"] for c in bundle.get("candidates", [])}
    cand_derivs = {}
    for c in bundle.get("candidates", []):
        refs = c.get("observation_refs", [])
        if not refs or any(r not in obs for r in refs):
            raise CodecError("DANGLING_REF", f"candidate {c['candidate_id']} observation refs")
        cand_derivs[c["candidate_id"]] = set(c.get("derivation_ids", []))
    for g in bundle.get("relations", []):
        universe = set(g.get("candidate_ids", []))
        if not universe.issubset(cands):
            raise CodecError("DANGLING_REF", "relation candidate universe")
        for tup in g.get("allowed_tuples", []):
            if not set(tup).issubset(universe):
                raise CodecError("TUPLE_MEMBER_MISMATCH", "tuple member outside declared group universe")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", choices=("check", "self-test"))
    args = ap.parse_args(argv)
    try:
        pos, neg = run_vector_suite()
        if args.command == "self-test":
            # Run unittest module for codec behavior and negative-control falsification.
            import unittest
            suite = unittest.defaultTestLoader.discover(str(ROOT / "scripts" / "tests"), pattern="test_reference_codec.py")
            result = unittest.TextTestRunner(verbosity=2).run(suite)
            if not result.wasSuccessful():
                return 1
        print(f"codec-reference: OK positive={pos} negative_and_property={neg} unicode={unicodedata.unidata_version}")
        return 0
    except (CodecError, AssertionError, OSError, json.JSONDecodeError) as exc:
        print(f"codec-reference: FAIL {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
