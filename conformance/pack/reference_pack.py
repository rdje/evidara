#!/usr/bin/env python3
"""Independent G0 reference compiler/typechecker for EVD-PLAN-1 declarative pack plans.

Design-time plan checker and vector oracle (SD-G0.5), not the G1 Rust production compiler.
Subcriterion DAG edges are NOT duplicated here: they stay in requirements/register.json.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "conformance" / "codec"))
import reference_codec as rc  # noqa: E402

PROFILE_PATH = "conformance/pack/plan_profile.json"
VECTORS_PATH = "conformance/pack/plan_vectors.json"

MANIFEST_KEYS = {
    "namespace", "version", "trust_tier", "validator_refs", "source_bounds", "patterns",
    "grammars", "observation_providers", "candidate_schemas", "equivalence_policies",
    "ceilings", "budget_defaults", "source_map",
}
CAP_KIND_FOR_FIELD = {"Match": ("pattern", "pattern_capability_status"), "Parse": ("grammar", "parse_capability_status"), "Observe": ("observation", "observation_capability_status")}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


class PlanError(Exception):
    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code
        self.detail = detail


def is_posint(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def to_tagged(v):
    if v is True or v is False:
        return {"t": "bool", "v": v}
    if isinstance(v, int) and not isinstance(v, bool):
        return {"t": "int", "v": str(v)}
    if isinstance(v, str):
        return {"t": "str", "v": v}
    if isinstance(v, list):
        return {"t": "list", "items": [to_tagged(x) for x in v]}
    if isinstance(v, dict):
        return {"t": "map", "entries": [[{"t": "str", "v": str(k)}, to_tagged(val)] for k, val in v.items()]}
    if v is None:
        return {"t": "null"}
    raise PlanError("TYPE_ERROR", f"unsupported compiled value type {type(v).__name__}")


def canonical_tagged_bytes(v, codec_profile: dict) -> bytes:
    return rc.canonical_value_bytes(to_tagged(v), codec_profile)


def check_types_map(d, valid_types, err_code="TYPE_MISMATCH"):
    if not isinstance(d, dict) or not d:
        raise PlanError(err_code, "expected non-empty field/type map")
    for k, t in d.items():
        if not isinstance(k, str) or not k:
            raise PlanError(err_code, "field names must be non-empty strings")
        if t not in valid_types:
            raise PlanError(err_code, f"field {k} has unknown type {t}")


def validator_lookup(vid, vver, manifest, session_validators):
    refs = manifest["validator_refs"]
    if vid not in refs:
        raise PlanError("VALIDATOR_UNDECLARED", vid)
    if refs[vid] != vver:
        raise PlanError("VALIDATOR_VERSION_MISMATCH", f"{vid}: manifest {refs[vid]} != node {vver}")
    if vid not in session_validators:
        raise PlanError("VALIDATOR_NOT_REGISTERED", vid)
    sv = session_validators[vid]
    if sv.get("version") != vver:
        raise PlanError("VALIDATOR_VERSION_MISMATCH", f"session version {sv.get('version')} != {vver}")
    if sv.get("pure") is not True:
        raise PlanError("IMPURE_VALIDATOR", vid)
    return sv


def capability_check(cid, expected_kind, status_allowed, session_capabilities):
    if cid not in session_capabilities:
        raise PlanError("CAPABILITY_NOT_REGISTERED", cid)
    cap = session_capabilities[cid]
    if cap.get("kind") != expected_kind:
        raise PlanError("CAPABILITY_KIND_MISMATCH", f"{cid}: {cap.get('kind')} != {expected_kind}")
    st = cap.get("status")
    if st in ("unsupported", "absent"):
        raise PlanError("CAPABILITY_UNAVAILABLE", f"{cid} status={st}")
    if st not in status_allowed:
        raise PlanError("CAPABILITY_NOT_QUALIFIED", f"{cid} status={st} not in {status_allowed}")
    return st


def compile_pack(manifest: dict, ast: dict, profile_id: str, session_validators: dict, session_capabilities: dict, plan_profile: dict, codec_profile: dict) -> dict:
    if not isinstance(manifest, dict) or set(manifest.keys()) != MANIFEST_KEYS:
        raise PlanError("MANIFEST_SCHEMA", f"manifest keys differ: {sorted(set(manifest or {}) ^ MANIFEST_KEYS) if isinstance(manifest, dict) else type(manifest)}")
    if manifest["trust_tier"] != plan_profile["trust_tier_required"]:
        raise PlanError("UNTRUSTED_EXTENSION_EXCLUDED", str(manifest["trust_tier"]))
    for k in ("namespace", "version"):
        if not isinstance(manifest[k], str) or not manifest[k]:
            raise PlanError("MANIFEST_SCHEMA", f"{k} non-empty string")
    if profile_id not in plan_profile["profiles"]:
        raise PlanError("UNKNOWN_PROFILE", profile_id)
    pprof = plan_profile["profiles"][profile_id]
    valid_types = set(plan_profile["field_types"])
    budget_dims = plan_profile["budget_dimensions"]
    ceiling_keys = set(budget_dims) | set(plan_profile["structural_ceiling_keys"])
    for ck_name in ("ceilings", "budget_defaults"):
        table = manifest[ck_name]
        if not isinstance(table, dict) or set(table.keys()) != ceiling_keys:
            raise PlanError("BUDGET_INVALID", f"{ck_name} must have exact keys {sorted(ceiling_keys)}")
        for k, v in table.items():
            if not is_posint(v):
                raise PlanError("BUDGET_INVALID", f"{ck_name}.{k} must be positive int")
    for k in budget_dims + plan_profile["structural_ceiling_keys"]:
        if manifest["budget_defaults"][k] > manifest["ceilings"][k]:
            raise PlanError("BUDGET_INVALID", f"budget_defaults.{k} exceeds ceilings.{k}")

    if not isinstance(manifest["validator_refs"], dict):
        raise PlanError("MANIFEST_SCHEMA", "validator_refs dict")
    for ref_dict, label in ((manifest["patterns"], "patterns"), (manifest["grammars"], "grammars")):
        if not isinstance(ref_dict, dict):
            raise PlanError("MANIFEST_SCHEMA", f"{label} dict")
        for k, h in ref_dict.items():
            if not HEX64.match(str(h)):
                raise PlanError("PIN_FORMAT", f"{label}.{k} must be 64 lowercase hex")
    for sel, sb in manifest["source_bounds"].items():
        if not isinstance(sb, dict) or not is_posint(sb.get("max_items")):
            raise PlanError("BUDGET_INVALID", f"source_bounds.{sel}.max_items")
    for oid, op_spec in manifest["observation_providers"].items():
        if not is_posint(op_spec.get("max_reply_bytes")):
            raise PlanError("BUDGET_INVALID", f"observation_providers.{oid}.max_reply_bytes")
    for sid, cs in manifest["candidate_schemas"].items():
        if not isinstance(cs, dict) or set(cs.keys()) != {"required", "optional"}:
            raise PlanError("MANIFEST_SCHEMA", f"candidate_schemas.{sid} keys")
        for part in ("required", "optional"):
            for fname, ftype in cs[part].items():
                if ftype not in valid_types:
                    raise PlanError("TYPE_MISMATCH", f"schema {sid}.{part}.{fname} type {ftype}")
    for eid, eq in manifest["equivalence_policies"].items():
        if not isinstance(eq, dict) or not (eq.get("preserves_constraints") is True and eq.get("preserves_evidence_refs") is True):
            raise PlanError("EQUIVALENCE_UNSAFE", eid)
    for sm_id, sm_ref in manifest["source_map"].items():
        if not isinstance(sm_ref, str) or not sm_ref:
            raise PlanError("MANIFEST_SCHEMA", "source_map values non-empty strings")

    nodes_list = ast.get("nodes") if isinstance(ast, dict) else None
    if set(ast.keys()) != {"nodes"} or not isinstance(nodes_list, list) or not nodes_list:
        raise PlanError("AST_SCHEMA", "ast must be {nodes: [non-empty list]}")

    by_id = {}
    for node in nodes_list:
        if not isinstance(node, dict) or not isinstance(node.get("id"), str) or not node["id"]:
            raise PlanError("AST_SCHEMA", "node needs non-empty id")
        nid = node["id"]
        if nid in by_id:
            raise PlanError("DUPLICATE_NODE_ID", nid)
        op = node.get("op")
        if op not in plan_profile["operators"]:
            raise PlanError("UNKNOWN_OPERATOR", str(op))
        if op not in pprof["allowed_operators"]:
            raise PlanError("PROFILE_OPERATOR_DISABLED", f"{profile_id} forbids {op} (node {nid})")
        expected_keys = {"op", "id", "inputs"} | set(plan_profile["operators"][op]["required_fields"])
        if set(node.keys()) != expected_keys:
            raise PlanError("NODE_SCHEMA", f"{nid} ({op}) keys mismatch: extra={sorted(set(node)-expected_keys)} missing={sorted(expected_keys-set(node))}")
        if not isinstance(node["inputs"], list) or any(not isinstance(x, str) for x in node["inputs"]):
            raise PlanError("AST_SCHEMA", f"{nid} inputs must be ID strings")
        lo, hi = plan_profile["operators"][op]["arity"]
        if not (lo <= len(node["inputs"]) <= hi):
            raise PlanError("ARITY_MISMATCH", f"{nid} {op} arity {len(node['inputs'])} not in [{lo},{hi}]")
        by_id[nid] = node

    for nid, node in by_id.items():
        for inp in node["inputs"]:
            if inp not in by_id:
                raise PlanError("UNKNOWN_NODE_REF", f"{nid} references missing {inp}")

    # Deterministic Kahn topological order: always choose lexicographically smallest ready node id.
    indeg = {nid: len(set(n["inputs"])) for nid, n in by_id.items()}
    consumers: dict[str, list[str]] = {nid: [] for nid in by_id}
    for nid, n in by_id.items():
        for dep in set(n["inputs"]):
            consumers[dep].append(nid)
    ready = sorted([nid for nid, d in indeg.items() if d == 0])
    topo: list[str] = []
    while ready:
        cur = ready.pop(0)
        topo.append(cur)
        for nxt in sorted(consumers[cur]):
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                ready.append(nxt)
                ready.sort()
    if len(topo) != len(by_id):
        raise PlanError("PLAN_CYCLE", "plan graph contains a cycle")

    ceil = manifest["ceilings"]
    max_card_bound = ceil["max_cardinality_bound"]
    ctx: dict[str, dict] = {}
    compiled_nodes = []
    engine_binding = "qualified"

    def cap_status_for(node, op):
        nonlocal engine_binding
        cid = node["capability_id"] if op in ("Match", "Parse") else node["provider_capability_id"]
        kind, status_key = CAP_KIND_FOR_FIELD[op]
        st = capability_check(cid, kind, pprof[status_key], session_capabilities)
        if st in ("reference", "experimental"):
            engine_binding = "reference"

    def map_expr_type(expr, in_fields, depth=0):
        if depth > 8 or not isinstance(expr, dict):
            raise PlanError("TYPE_MISMATCH", "map expr depth/type")
        kind = expr.get("expr")
        if kind == "field":
            if set(expr.keys()) != {"expr", "field"} or expr["field"] not in in_fields:
                raise PlanError("UNKNOWN_FIELD", str(expr.get("field")))
            return in_fields[expr["field"]], 0
        if kind == "const":
            if set(expr.keys()) != {"expr", "type", "value"} or expr["type"] not in valid_types or expr["type"] == "locator":
                raise PlanError("INVALID_CONST_TYPE", str(expr.get("type")))
            t, val = expr["type"], expr["value"]
            if t in ("int", "dec", "rat") and not isinstance(val, str):
                raise PlanError("TYPE_MISMATCH", "exact numeric consts must be strings")
            if t in ("str", "bytes") and not isinstance(val, str):
                raise PlanError("TYPE_MISMATCH", f"{t} const must be string")
            if t == "bool" and not isinstance(val, bool):
                raise PlanError("TYPE_MISMATCH", "bool const must be bool")
            return t, 0
        if kind == "convert":
            if set(expr.keys()) != {"expr", "validator_id", "validator_version", "value"}:
                raise PlanError("NODE_SCHEMA", "convert expr keys")
            vid, vv = expr["validator_id"], expr["validator_version"]
            sv = validator_lookup(vid, vv, manifest, session_validators)
            if sv.get("kind") != "pure_converter" or len(sv.get("input_types", [])) != 1:
                raise PlanError("VALIDATOR_KIND_MISMATCH", vid)
            it, convs = map_expr_type(expr["value"], in_fields, depth + 1)
            if sv["input_types"][0] != it or sv.get("output_type") not in valid_types or sv.get("output_type") == "locator":
                raise PlanError("TYPE_MISMATCH", f"converter {vid} input/output type")
            return sv["output_type"], convs + 1
        raise PlanError("UNKNOWN_OPERATOR", f"map expr kind {kind}")

    for nid in topo:
        n = by_id[nid]
        op = n["op"]
        in_fields: dict[str, str] = {}
        in_cards: list[int] = []
        in_conds: list[bool] = []
        for inp in n["inputs"]:
            in_fields.update(ctx[inp]["fields"])
            in_cards.append(ctx[inp]["max_card"])
            in_conds.append(ctx[inp]["conditional"])

        charge = dict(plan_profile["operators"][op]["charge"])
        extra_compiled = {}

        if op == "Region":
            if n["coordinate_domain"] not in ("original_bytes", "view_bytes"):
                raise PlanError("SCHEMA_MISMATCH", "coordinate_domain")
            sel = n["selector_id"]
            if sel not in manifest["source_bounds"]:
                raise PlanError("SELECTOR_UNBOUNDED", sel)
            if not is_posint(n["max_items"]) or n["max_items"] > manifest["source_bounds"][sel]["max_items"]:
                raise PlanError("BUDGET_EXCEEDS_MANIFEST", f"{nid} max_items exceeds source bound")
            out_fields = {"locator": "locator"}
            max_card = n["max_items"]
            mult = max_card
            cond = False

        elif op in ("Match", "Parse"):
            cap_status_for(n, op)
            fkey = "captures" if op == "Match" else "fields"
            check_types_map(n[fkey], valid_types)
            overlap = set(n[fkey]) & set(in_fields)
            if overlap:
                raise PlanError("FIELD_COLLISION", f"{nid}: {sorted(overlap)}")
            if op == "Match":
                if n["context_mode"] != "original_view":
                    raise PlanError("CONTEXT_SLICE_FORBIDDEN", n["context_mode"])
                if n["pattern_ref"] not in manifest["patterns"]:
                    raise PlanError("PATTERN_UNPINNED", n["pattern_ref"])
            else:
                if n["completeness"] != "ordered_choice":
                    raise PlanError("COMPLETENESS_OVERCLAIM", str(n["completeness"]))
                if n["grammar_ref"] not in manifest["grammars"]:
                    raise PlanError("GRAMMAR_UNPINNED", n["grammar_ref"])
            if not is_posint(n["max_expansion"]) or n["max_expansion"] > ceil["max_expansion_per_input"]:
                raise PlanError("BUDGET_EXCEEDS_MANIFEST", f"{nid} max_expansion")
            out_fields = {**in_fields, **n[fkey]}
            max_card = in_cards[0] * n["max_expansion"]
            mult = max_card
            cond = in_conds[0]

        elif op == "Map":
            if not isinstance(n["assign"], dict) or not n["assign"]:
                raise PlanError("SCHEMA_MISMATCH", "assign non-empty map")
            out_fields = dict(in_fields)
            conv_total = 0
            for fname, expr in n["assign"].items():
                t, c = map_expr_type(expr, in_fields)
                out_fields[fname] = t
                conv_total += c
            charge["validator_calls"] = conv_total
            max_card = in_cards[0]
            mult = max_card
            cond = in_conds[0]

        elif op == "Union":
            first_fields = ctx[n["inputs"][0]]["fields"]
            for inp in n["inputs"][1:]:
                if ctx[inp]["fields"] != first_fields:
                    raise PlanError("UNION_SCHEMA_MISMATCH", f"{inp} schema differs from {n['inputs'][0]}")
            out_fields = dict(first_fields)
            max_card = sum(in_cards)
            mult = max_card
            cond = any(in_conds)

        elif op == "Join":
            lfields = ctx[n["inputs"][0]]["fields"]
            rfields = ctx[n["inputs"][1]]["fields"]
            if not isinstance(n["allow_cross_product"], bool):
                raise PlanError("SCHEMA_MISMATCH", "allow_cross_product bool")
            on = n["on"]
            if not isinstance(on, list):
                raise PlanError("SCHEMA_MISMATCH", "on list")
            if not on and not n["allow_cross_product"]:
                raise PlanError("JOIN_WITHOUT_PREDICATE", nid)
            same_named_keys = {e.get("left") for e in on if isinstance(e, dict) and e.get("left") == e.get("right") and e.get("op") == "eq"}
            bad_overlap = (set(lfields) & set(rfields)) - same_named_keys
            if bad_overlap:
                raise PlanError("FIELD_COLLISION", f"join non-key overlapping fields {sorted(bad_overlap)}")
            for entry in on:
                if not isinstance(entry, dict) or set(entry.keys()) != {"left", "right", "op"}:
                    raise PlanError("NODE_SCHEMA", "join on entry keys")
                if entry["op"] != "eq":
                    raise PlanError("JOIN_OP_UNSUPPORTED", str(entry["op"]))
                if entry["left"] not in lfields or entry["right"] not in rfields:
                    raise PlanError("UNKNOWN_FIELD", "join key missing")
                if lfields[entry["left"]] != rfields[entry["right"]]:
                    raise PlanError("TYPE_MISMATCH", "join key types differ")
            out_fields = {**lfields, **rfields}
            max_card = in_cards[0] * in_cards[1]
            mult = max_card
            charge["work_steps"] = 1
            extra_compiled["static_relation_checks"] = mult
            cond = any(in_conds)

        elif op == "Filter":
            vid, vv = n["validator_id"], n["validator_version"]
            sv = validator_lookup(vid, vv, manifest, session_validators)
            if sv.get("kind") != "pure_predicate" or sv.get("output_type") != "predicate":
                raise PlanError("VALIDATOR_KIND_MISMATCH", vid)
            if not isinstance(n["args"], list) or not n["args"]:
                raise PlanError("TYPE_MISMATCH", "filter args non-empty list")
            if len(n["args"]) != len(sv["input_types"]):
                raise PlanError("TYPE_MISMATCH", "filter arg count")
            for fname, expected_t in zip(n["args"], sv["input_types"]):
                if fname not in in_fields:
                    raise PlanError("UNKNOWN_FIELD", str(fname))
                if in_fields[fname] != expected_t:
                    raise PlanError("TYPE_MISMATCH", f"filter arg {fname} type")
            if n["on_unknown"] not in ("keep_conditional", "residual"):
                raise PlanError("SCHEMA_MISMATCH", "on_unknown policy")
            if n["on_fault"] != "record_fault":
                raise PlanError("FAULT_COERCION_FORBIDDEN", str(n["on_fault"]))
            out_fields = dict(in_fields)
            max_card = in_cards[0]
            mult = max_card
            cond = in_conds[0] or n["on_unknown"] == "keep_conditional"

        elif op == "Emit":
            ct = n["candidate_type"]
            if ct not in manifest["candidate_schemas"]:
                raise PlanError("SCHEMA_UNKNOWN", ct)
            cs = manifest["candidate_schemas"][ct]
            all_schema = {**cs["required"], **cs["optional"]}
            fm = n["field_map"]
            if not isinstance(fm, dict):
                raise PlanError("SCHEMA_MISMATCH", "field_map dict")
            for req in cs["required"]:
                if req not in fm:
                    raise PlanError("SCHEMA_MISSING_FIELD", req)
            for sf, bf in fm.items():
                if sf not in all_schema:
                    raise PlanError("UNKNOWN_FIELD", f"schema field {sf}")
                if bf not in in_fields:
                    raise PlanError("UNKNOWN_FIELD", f"binding field {bf}")
                if in_fields[bf] != all_schema[sf]:
                    raise PlanError("TYPE_MISMATCH", f"emit {sf} type {in_fields[bf]} != {all_schema[sf]}")
            out_fields = dict(in_fields)
            max_card = in_cards[0]
            mult = max_card
            cond = in_conds[0]
            extra_compiled["omitted_binding_fields"] = sorted(set(in_fields) - set(fm.values()))

        elif op == "Distinct":
            keys = n["keys"]
            if not isinstance(keys, list) or not keys:
                raise PlanError("SCHEMA_MISMATCH", "distinct keys non-empty list")
            for k in keys:
                if k not in in_fields:
                    raise PlanError("UNKNOWN_FIELD", str(k))
            if n["equivalence_id"] not in manifest["equivalence_policies"]:
                raise PlanError("EQUIVALENCE_UNSAFE", n["equivalence_id"])
            if n["status_policy"] != "include_predicate_status":
                raise PlanError("DISTINCT_STATUS_COLLAPSE", str(n["status_policy"]))
            out_fields = dict(in_fields)
            max_card = in_cards[0]
            mult = max_card
            cond = in_conds[0]

        elif op == "Observe":
            pid = n["provider_capability_id"]
            if pid not in manifest["observation_providers"]:
                raise PlanError("PROVIDER_UNDECLARED", pid)
            cap_status_for(n, op)
            req_schema = n["request_schema"]
            if not isinstance(req_schema, dict) or not req_schema:
                raise PlanError("SCHEMA_MISMATCH", "request_schema non-empty")
            for _, bf in req_schema.items():
                if bf not in in_fields:
                    raise PlanError("UNKNOWN_FIELD", str(bf))
            if n["reply_type"] not in valid_types:
                raise PlanError("TYPE_MISMATCH", "reply_type")
            if not isinstance(n["purpose"], str) or not n["purpose"]:
                raise PlanError("SCHEMA_MISMATCH", "purpose non-empty")
            if n["data_policy"] != "minimized_authorized":
                raise PlanError("DATA_POLICY_INVALID", str(n["data_policy"]))
            if not is_posint(n["max_reply_bytes"]) or n["max_reply_bytes"] > manifest["observation_providers"][pid]["max_reply_bytes"]:
                raise PlanError("BUDGET_EXCEEDS_MANIFEST", "max_reply_bytes")
            if "observation_value" in in_fields:
                raise PlanError("FIELD_COLLISION", "observation_value")
            out_fields = {**in_fields, "observation_value": n["reply_type"]}
            max_card = in_cards[0]
            mult = max_card
            cond = in_conds[0]

        else:
            raise PlanError("UNKNOWN_OPERATOR", op)

        if max_card <= 0 or max_card > max_card_bound:
            raise PlanError("CARDINALITY_OVERFLOW", f"{nid} max_card {max_card} > {max_card_bound}")

        # Validate charge table keys belong to budget dimensions and weights are non-negative ints.
        for dk, dw in charge.items():
            if dk not in budget_dims or not isinstance(dw, int) or isinstance(dw, bool) or dw < 0:
                raise PlanError("BUDGET_INVALID", f"{op} charge {dk}={dw}")

        ctx[nid] = {"fields": out_fields, "max_card": max_card, "conditional": cond}
        compiled_node = {
            "id": nid,
            "op": op,
            "inputs": list(n["inputs"]),
            "fields_out": dict(sorted(out_fields.items())),
            "max_card": max_card,
            "conditional": cond,
            "charge": {k: charge[k] for k in sorted(charge)},
            "source_ref": manifest["source_map"].get(nid, f"{manifest['namespace']}@{manifest['version']}#{nid}"),
        }
        compiled_node.update(extra_compiled)
        compiled_nodes.append(compiled_node)

    # Static worst-case budget upper bound by node multiplier (per-output/pair). Runtime budgets may be smaller
    # to exercise truthful `limited` truncation, never silent claim promotion.
    static_charge = {d: 0 for d in budget_dims}
    for cn in compiled_nodes:
        mult = cn["max_card"]
        # Node's own base work_steps for non-per-item node is still bounded by multiplier per-item charge units.
        for d, w in cn["charge"].items():
            static_charge[d] += w * mult

    manifest_digest = hashlib.sha256(canonical_tagged_bytes(manifest, codec_profile)).hexdigest()
    plan_body = {
        "plan_version": plan_profile["plan_version"],
        "profile": profile_id,
        "namespace": manifest["namespace"],
        "version": manifest["version"],
        "manifest_digest": manifest_digest,
        "engine_binding": engine_binding,
        "budget_defaults": {k: manifest["budget_defaults"][k] for k in sorted(manifest["budget_defaults"])},
        "ceilings": {k: ceil[k] for k in sorted(ceil)},
        "static_charge_upper_bound": static_charge,
        "nodes": compiled_nodes,
    }
    plan_bytes = canonical_tagged_bytes(plan_body, codec_profile)
    pack_id = rc.make_id("pack", plan_bytes, codec_profile)
    return {"pack_id": pack_id, "plan": plan_body}


def apply_edits(case: dict, edits: list) -> dict:
    m = copy.deepcopy(case["manifest"])
    ast = copy.deepcopy(case["ast"])
    for e in edits:
        cur = m if e["target"] == "manifest" else ast
        path = e["path"]
        for p in path[:-1]:
            cur = cur[p]
        if e["action"] == "set":
            cur[path[-1]] = e["value"]
        elif e["action"] == "del":
            del cur[path[-1]]
        elif e["action"] == "append":
            cur[path[-1]].append(e["value"])
        else:
            raise AssertionError(f"bad edit action {e['action']}")
    return {"manifest": m, "ast": ast}


def run_suite(root: Path = ROOT) -> dict:
    plan_profile = load_json(root / PROFILE_PATH)
    vectors = load_json(root / VECTORS_PATH)
    codec_profile = rc.load_profile(root)

    # Single-source check: profile catalogue must match requirements/register.json exactly (DAG not duplicated).
    reg = load_json(root / "requirements" / "register.json")
    reg_profiles = {p["id"] for p in reg["profiles"]}
    if set(plan_profile["profiles"].keys()) != reg_profiles:
        raise AssertionError(f"profile matrix keys differ from register profiles: {set(plan_profile['profiles']) ^ reg_profiles}")
    expected_ops = {"Region", "Match", "Parse", "Map", "Union", "Join", "Filter", "Emit", "Distinct", "Observe"}
    if set(plan_profile["operators"].keys()) != expected_ops:
        raise AssertionError(f"operator set drifted: {set(plan_profile['operators']) ^ expected_ops}")
    for op, spec in plan_profile["operators"].items():
        for dk in spec["charge"]:
            if dk not in plan_profile["budget_dimensions"]:
                raise AssertionError(f"charge key {dk} not a budget dimension")

    cases = {c["name"]: c for c in vectors["cases"]}
    pos_ok = 0
    for c in vectors["cases"]:
        res = compile_pack(c["manifest"], c["ast"], c["profile"], c["session_validators"], c["session_capabilities"], plan_profile, codec_profile)
        if res["pack_id"] != c["expected_pack_id"]:
            raise AssertionError(f"case {c['name']} pack_id mismatch: {res['pack_id']} != {c['expected_pack_id']}")
        if res["plan"]["engine_binding"] != c["expected_engine_binding"]:
            raise AssertionError(f"case {c['name']} engine_binding mismatch")
        got_order = [n["id"] for n in res["plan"]["nodes"]]
        if got_order != c["expected_order"]:
            raise AssertionError(f"case {c['name']} topo order {got_order} != {c['expected_order']}")
        pos_ok += 1

    neg_ok = 0
    for n in vectors["negative_cases"]:
        base = cases[n["case"]]
        edited = apply_edits(base, list(n.get("edits", [])))
        manifest = edited["manifest"]
        ast_obj = edited["ast"]
        sv = copy.deepcopy(base["session_validators"])
        for k, v in n.get("session_validators_update", {}).items():
            sv[k] = v
        caps = copy.deepcopy(base["session_capabilities"])
        for k, v in n.get("session_capabilities_update", {}).items():
            caps[k] = v
        prof = n.get("profile", base["profile"])
        try:
            compile_pack(manifest, ast_obj, prof, sv, caps, plan_profile, codec_profile)
        except PlanError as exc:
            if exc.code != n["expected_error"]:
                raise AssertionError(f"negative {n['name']}: got {exc.code} ({exc}), expected {n['expected_error']}") from exc
            neg_ok += 1
        else:
            raise AssertionError(f"negative {n['name']}: unexpectedly compiled successfully")

    return {"positive_cases": pos_ok, "negative_cases": neg_ok, "profiles_checked": len(reg_profiles), "operators_checked": len(plan_profile["operators"])}


def self_test(root: Path = ROOT) -> int:
    import unittest

    suite = unittest.defaultTestLoader.discover(str(root / "scripts" / "tests"), pattern="test_reference_pack.py")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", choices=("check", "self-test"))
    args = ap.parse_args(argv)
    try:
        stats = run_suite()
        if args.command == "self-test":
            rc_code = self_test()
            if rc_code != 0:
                return rc_code
        print(f"pack-plan-reference: OK positive_cases={stats['positive_cases']} negative_cases={stats['negative_cases']} profiles={stats['profiles_checked']} operators={stats['operators_checked']}")
        return 0
    except (PlanError, AssertionError, OSError, json.JSONDecodeError) as exc:
        print(f"pack-plan-reference: FAIL {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
