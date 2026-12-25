# Canonical codec `EVD-CJ1` and status algebra

EVIDARA content-addresses identities and verifies cross-implementation equivalence only over a
pinned canonical byte encoding — never over ordinary pretty-printed JSON. G0 pins that encoding
as **`EVD-CJ1`** in `docs/decisions/decision_canonical_codec_and_proposal_contract.md`, with
machine-checked profile, schemas and vectors under `conformance/codec/`.

## Why tagged canonical JSON (not RFC 8785 numbers)

- Every value is a tagged object (`t`), so domain maps or user strings can never be mistaken for
  an engine tag. The tag set is closed (`null`, `missing`, `unknown`, `bool`, `str`, `bytes`,
  `int`, `rat`, `dec`, `qty`, `list`, `set`, `map`, `rec`); unknown tags or extra fields fail.
- **Bare JSON numbers are forbidden** at parse time. Exact integers are base-10 strings (`0` or
  `-?[1-9][0-9]*`, max 256 digits). Rationals carry `num`/`den` reduced to lowest terms with
  positive denominator. Decimals carry `coeff` and `scale` — trailing zeros are preserved for
  value identity (`1.20` is byte-distinct from `1.2`), and rounding policy belongs to the pack
  context, not hidden in a float.
- `null`, `missing` and `unknown(reason)` are three different tags; none ever coerces to `false`
  or `0`.
- Strings keep exact Unicode scalar sequences (no implicit NFC normalization, no surrogate code
  points). Non-control characters — including supplementary characters — are raw UTF-8 on the
  wire; `/` is unescaped and control escapes are lowercase.
- Object keys sort by UTF-8 bytes; map and set elements sort by **canonical key/member JSON
  bytes**. Duplicate raw JSON keys (`DUPLICATE_KEY`) and duplicate canonical map/set keys after
  normalization (`DUPLICATE_MAP_KEY`, `DUPLICATE_SET_MEMBER`) are rejected.

## Strict decoding and explicit limits

Decoding checks byte size, strict UTF-8, duplicate-free JSON parsing, node/depth limits and tag
schema, then re-encodes and requires **byte-for-byte equality with the input**. Spaces, unsorted
keys, `\u0061` or `\/` escapes and `-0` therefore fail (`NON_CANONICAL_BYTES` or specific value
codes). Limits (`max_bytes`, `max_depth=32`, `max_nodes=10000`, `max_int_digits=256`,
`max_str_bytes=65536`, `max_scale=100000`) raise explicit `LIMIT_*` errors rather than truncating.

Opaque IDs are strings `evidara:<domain>.v1:sha256:<hex>` computed over domain prefix + NUL +
canonical bytes. Domains are separated (`artifact` ≠ `view` ≠ `candidate` …); record schemas
check `schema_version`, required/optional field sets and ID domain prefixes.

## Source precision and locators

Raw artifact bytes are hashed before any transform. Text views use strict UTF-8 and half-open
byte ranges with an explicit `coordinate_domain` (`original_bytes` vs `view_bytes`), `precision`
(`exact`/`approximate`/`uncertain`) and `relation` (`one_to_one`/`many_to_one`/`one_to_many`/
`discontinuous`), plus `view_alone_invertible`. Non-injective views (such as NFC normalization or
CRLF collapse) never pretend to reconstruct original bytes from the view alone, and coarse or
unproven alignment returns `UNRESOLVED_PRECISION` rather than guessed offsets. Locator validity,
capture correspondence, derivation checks and semantic support are separate checks.

## Outcome, coverage and claims stay orthogonal

Disposition (`completed`, `pending`, `limited`, `cancelled`, `unsupported`, `invalid`, `fault`)
is independent of scope coverage (`complete`, `incomplete`, `unverified`, `unavailable`) and
claims:

- An independently checked existential witness with grounded premises and current identity can
  survive a limited run (and survives a fault run only with explicit independent preservation).
- Predicate rejection requires a checked `false` predicate whose own work completed.
- Exhaustive absence, bound, optimum and uniqueness require completed work, `complete` coverage
  for the named universe, attested closure, resolved premises, current identity and the
  applicable checked proof/exclusion flag (uniqueness also requires `solutions_found == 1`).
- `application_admission` belongs only to an external V3 authority; EVIDARA never issues it.

The independent Python reference (`conformance/codec/reference_codec.py`) and pinned vectors
(`vectors.json`) run in `scripts/run check`; the Rust core (`SD-G1.2`) must pass these exact
vectors before native codec conformance can be claimed.
