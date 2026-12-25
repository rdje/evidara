# ADR — Canonical exact codec `EVD-CJ1` and V17-SD-02 proposal contract

- **Type:** `decision`
- **Date:** `2026-12-26`
- **Status:** `active`
- **Owner / source:** `SD-G0.4` (`V15-P-01`..`P-05`, `V15-SD-R01`..`R03`, `V17-SD-02`, `V19-SD-02`, `V19-P-03`)

## Context

EVIDARA exchanges content-addressed source/view identities, typed observations, candidate and
derivation records, correlated relations, coverage/disposition state and claims with itself,
independent checkers and optional downstream consumers (CONSILIX, applications). Ordinary JSON
canonicalization (such as RFC 8785) cannot represent arbitrary exact integers, rationals or
explicit decimal scale without binary-float coercion, and default JSON parsers silently accept
duplicate keys (last value wins) or non-canonical escapes/whitespace. Specifying one canonical
grammar before exchanging digests prevents cross-implementation drift and hash ambiguity.

## Decision

### 1. Canonical grammar `EVD-CJ1`

1. **UTF-8 and strings:** canonical wire is strict UTF-8 (RFC 8259) with no byte-order mark. Every
   value is a tagged object. Strings retain their **exact Unicode scalar sequence**: the codec
   applies **no NFC/NFD normalization**. Strings and field names reject surrogate code points
   (`U+D800`–`U+DFFF`) and values exceeding `max_str_bytes` (65,536 bytes).
2. **Escaping and key order:** object keys are sorted by their UTF-8 byte sequences
   (equivalently Unicode code point order). Strings escape only `"`, `\`, the five short escapes
   `\b \f \n \r \t`, and other U+0000–U+001F controls as lowercase `\u00xx`; `/` is never
   escaped, and all non-control characters (including supplementary characters such as U+1F600)
   are emitted as raw UTF-8, never `\u` escapes. Separators are `,` and `:` with no whitespace.
3. **No bare JSON numbers:** `parse_int`, `parse_float` and non-finite constants are rejected at
   the JSON layer (`BARE_NUMBER_FORBIDDEN`). Exact integers and scales travel as strings inside
   tags. This eliminates floating-point rounding and parser integer-overflow differences.
4. **Tag vocabulary (closed; exact key sets):**

   | Tag | Canonical fields (sorted on wire) | Normalization / validation rule |
   | --- | --- | --- |
   | `null` | `t` | Explicitly present null value. |
   | `missing` | `t` | Field/value explicitly absent (distinct from null). |
   | `unknown` | `reason`, `t` | Non-empty machine reason code; unresolved value (never coerced to null/false/0). |
   | `bool` | `t`, `v` | `v` is JSON `true`/`false` (never stringified). |
   | `str` | `t`, `v` | Exact scalar sequence, bounded UTF-8 byte length, no normalization. |
   | `bytes` | `t`, `v` | Lowercase even-length hex; encoder lowercases uppercase input, decoder rejects non-lowercase wire. |
   | `int` | `t`, `v` | Base-10 integer string `0` or `-?[1-9][0-9]*`: no `+`, no leading zeros, `-0` folds to `0` on encode and is rejected on canonical decode. Bounded by `max_int_digits` (256). |
   | `rat` | `den`, `num`, `t` | Exact reduced fraction `num/den`: denominator forced positive, divided by `gcd(abs(num), den)`; `0` is `num="0", den="1"`. Denominator zero rejected (`RATIONAL_ZERO_DENOM`); non-reduced wire rejected (`RATIONAL_NOT_REDUCED`). |
   | `dec` | `coeff`, `scale`, `t` | Exact decimal `coeff * 10^-scale`; `coeff` canonical integer string, `scale` canonical non-negative integer string `<= max_scale` (100,000). **Trailing zeros are preserved** (`120` at scale `2` differs in canonical bytes from `12` at scale `1`, though both denote the same rational). Rounding policy is **not** stored in the value: it belongs to the pack/profile arithmetic context (`profile.json` declares `half_even`). |
   | `qty` | `t`, `unit`, `value` | Dimensioned quantity: non-empty `unit` symbol plus a `dec` `value` (or other declared exact value tag in future schema revision). |
   | `list` | `items`, `t` | Ordered sequence of canonical values. |
   | `set` | `items`, `t` | Members canonicalized, sorted by their canonical JSON byte encodings; duplicate canonical members rejected (`DUPLICATE_SET_MEMBER`). |
   | `map` | `entries`, `t` | `entries` is a list of `[key, value]` pairs with arbitrary tagged value keys; sorted by the **canonical JSON bytes of the key** (so key `"10"` sorts before `"2"`), and duplicate canonical keys rejected (`DUPLICATE_MAP_KEY`) — including collisions after integer normalization such as `"01"` and `"1"`. |
   | `rec` | `fields`, `name`, `t` | Named logical record with `name` (non-empty string) and `fields` (object of canonical values, keys sorted by UTF-8 bytes, duplicate raw keys rejected). |

   `json.loads` runs with an `object_pairs_hook` that rejects duplicate keys **before** map
   overwrite (`DUPLICATE_KEY`), independent of tag location.
5. **Byte-exact decode invariant:** `decode_canonical(bytes)` performs: size check (`max_bytes`,
   1,048,576) -> strict UTF-8 decode (`INVALID_UTF8`) -> duplicate-safe JSON parse with bare-number
   rejection -> iterative node/depth/surrogate walk (`max_nodes=10,000`, `max_depth=32`) ->
   strict tag/value validation -> canonical re-encode -> **byte equality with input**
   (`NON_CANONICAL_BYTES` on any difference). Thus whitespace, key order, non-canonical escapes
   (including `\u0061`, `\/` or surrogate-pair escapes for emoji) and non-canonical `-0` cannot
   pass as canonical.
6. **Limits fail explicitly:** `LIMIT_BYTES`, `LIMIT_DEPTH`, `LIMIT_NODES`, `LIMIT_INT_DIGITS`,
   `LIMIT_STR_BYTES` and `DECIMAL_SCALE_INVALID` never truncate or saturate silently. Changing
   any limit, rounding context or Unicode version changes `profile.json`, whose SHA-256 is
   pinned in `vectors.json` (`DIGEST_MISMATCH` on mismatch).

### 2. Domain-separated identities

Opaque string IDs have form `evidara:<domain>.v1:sha256:<64 lowercase hex>` where:

```text
hex = SHA-256( ASCII("evidara.domain.v1." + domain) || 0x00 || canonical_bytes )
```

Allowed EVIDARA domains (`id_domains` in `profile.json`): `artifact`, `view`, `observation`,
`candidate`, `derivation`, `relation`, `run`, `review`, `schema`, `pack`, `context`, `policy`.
`model` is deliberately **not** an EVIDARA ID domain (CONSILIX owns model identities); `make_id`
rejects unknown domains (`INVALID_DOMAIN`). `verify_id` checks domain prefix and digest and
never accepts cross-domain reuse (`DIGEST_DOMAIN_MISMATCH`).

Record schemas in `conformance/codec/schema.json` (`evd.v17-sd-02.1`) cover the eight logical
families of `V17-SD-02` (`ArtifactView`, `LocatorMapping`, `Observation`, `CandidateDerivation`,
`CandidateRelation`, `RunCoverage`, `VerificationClaim`, `ReviewDecision`):

- Every record carries `schema_version` and rejects missing required fields, unknown extra
  fields (`deny_unknown_fields=true`, including unknown mandatory operators/fields) and wrong
  `schema_version` (`SCHEMA_MISMATCH`).
- ID-bearing fields declare their expected domain (`artifact_id` requires `artifact` prefix,
  etc.), catching swapped source/view/candidate references at validation time.
- Optional metadata is allowed **only** in fields explicitly declared in schema `optional`.
  Migrations create a new schema revision and new artifact IDs linked to the prior revision.
- `validate_bundle` additionally checks candidate observation references and relation tuple
  membership against the group's declared candidate universe (`DANGLING_REF`,
  `TUPLE_MEMBER_MISMATCH`) — correlated tuples are never flattened into independent columns.

### 3. Immutable source and locator profile (`V19-SD-02`, `V15-P-04`)

- Original `Artifact` is the exact byte sequence; its content digest hashes **raw bytes before
  any transform**. Text views validate strict UTF-8 on construction (`INVALID_UTF8` with decoder
  offset); invalid byte sequences are not silently replaced by U+FFFD in this profile.
- Half-open byte locators `[start, end)` carry an explicit `coordinate_domain`
  (`original_bytes` vs `view_bytes`), `container_bytes`, `artifact_id`/`view_id`, `precision`
  (`exact|approximate|uncertain`) and `relation`
  (`one_to_one|many_to_one|one_to_many|discontinuous`). Bounds and container lengths are checked
  (`LOCATOR_OUT_OF_BOUNDS`, `COORDINATE_DOMAIN_MISMATCH`), and optional `utf8_char_boundary`
  rejects offsets landing inside a multi-byte UTF-8 scalar (`UTF8_BOUNDARY`).
- Two orthogonal mapping properties are recorded:
  - `precision`: `exact` (position correspondence proven), `approximate`, `uncertain`;
  - `view_alone_invertible`: whether view alone reconstructs original bytes (`false` for every
    non-identity recipe, even exact-interval CRLF mapping — original artifact is always
    retained for replay).
- Initial recipes:
  - `identity.v1`: byte-identical view; per-range inverse exact, `one_to_one`, view-alone
    invertible. BOM (`EF BB BF`) is retained in bytes and recorded in recipe/artifact metadata
    (never silently stripped in `identity.v1`).
  - `crlf_to_lf.v1`: explicit CRLF-to-LF view (`\r\n` 2 original bytes -> 1 view byte). Segment
    map stores each literal run as `one_to_one` and each newline segment as `many_to_one` from
    original to view; inverse of a view LF segment returns original `[cr_start, cr_end)` with
    `precision=exact`, `view_alone_invertible=false`.
  - `nfc.v1`: `unicodedata.normalize("NFC", ...)` pinned to `unicode_version="16.0.0"` in the
    profile. Without a proven per-scalar alignment table, inverse range lookup returns
    `UNRESOLVED_PRECISION` instead of fabricating exact source offsets. Whole-view segment refs
    remain recorded on the view.
- Four checks stay separate: locator integrity (`check_locator` bounds/IDs/coordinate domain),
  captured content correspondence, derivation validity and reviewed semantic support.
  Passing locator checks never promotes an interpretation claim.

### 4. Outcome × coverage × claims algebra (`V15-P-01`, `V17-SD-02`)

Dispositions: `completed`, `pending`, `limited`, `cancelled`, `unsupported`, `invalid`, `fault`.
Coverage values for a named scope: `complete`, `incomplete`, `unverified`, `unavailable`.
Verification kinds `V1` (model/witness/local-constraint check), `V2` (supported certificate for
refutation/bound/optimality/uniqueness over stated domain) and `V3` (application semantic proof
and admission) are separate axes, not ranks.

| Claim kind | Reference decision rule (`evaluate_claim`) |
| --- | --- |
| `existential_witness` | Requires `identity_current`, `premises_resolved` and independent `witness_checked`; disposition may be `completed` or `limited`/`cancelled`/`pending`/`unsupported` where the scoped witness itself remains grounded, allowed in `fault` only with explicit `independent_preservation=true`; never in `invalid`. Coverage may be `incomplete`. |
| `checked_predicate_rejection` | Requires `identity_current`, `premises_resolved`, `predicate_status="false"` and disposition of that predicate's work `completed`. Provider error/limit/unknown never yields predicate rejection. |
| `scoped_exhaustive_absence`, `exact_bound`, `optimum`, `uniqueness` | Require `identity_current`, disposition `completed`, coverage `complete` for the named universe, `closure_attested=true`, `premises_resolved=true` and the relevant proof flag (`certificate_checked` or `exclusion_checked`); uniqueness additionally requires `solutions_found == 1`; absence requires `exclusion_checked`. |
| `application_admission` | Requires `identity_current`, `premises_resolved`, `verifier_kind="V3"` and `application_authority=true` (external consuming application context only; EVIDARA's own executor never asserts `application_authority`). |

Checked-unit verification enumerates **all 7×4×2×2×2 = 224** base combinations (7
dispositions × 4 coverage values × closure/premises/identity booleans) and tests all four
universal claim kinds on each (**896** claim assertions). It asserts that no universal claim
passes unless disposition is `completed`, coverage is `complete`, closure and premises are
attested/resolved and identity is current. `run_vector_suite` returns the exact case count
`negative_and_property = 22 + 23 + 10 + 224 = 279`.

## Consequences

- Canonical bytes and SHA-256 digests are stable across implementations and independent of
  input map/set ordering, while exact decimal scale and rational reduction rules are explicit.
- Requiring raw-UTF-8, no-bare-number tagged JSON is slightly more verbose than untagged JSON
  (human review uses separate diagnostic rendering, never canonical bytes for display).
- Schema ID and digest verification happen before semantic or model/proof checks. Rust
  implementation in `SD-G1.2` must pass `vectors.json` unmodified before any native codec claim
  is marked qualified; changing vectors requires an explicit codec/schema version change.

## Verification artifacts

- Profile and limits: `conformance/codec/profile.json`.
- Logical record schemas: `conformance/codec/schema.json` (schema version `evd.v17-sd-02.1`).
- Pinned golden and negative vectors: `conformance/codec/vectors.json` (20 hand-specified
  canonical strings + 8 schema records + 22 negative wire + 23 negative value/operation + 10
  claim cases, plus 256-combination × 4-claim property checks).
- Independent reference implementation: `conformance/codec/reference_codec.py`
  (`check`, `self-test`), exercised by unit tests in `scripts/tests/test_reference_codec.py`
  including RED-on-tamper controls. Wired into `scripts/run check` and CI.
