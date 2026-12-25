# EVIDARA

EVIDARA is a general-purpose, domain-neutral semantic interpretation engine written in Rust.
Its goal is to turn ambiguous document regions into **typed, source-grounded proposals** with
explicit alternatives, precision, coverage, completeness and provenance — not to assert
application facts on its own authority.

## Status today

The project is in **`SD-G0` (research design)**. The controlling design is `ROADMAP.md`
(standalone product **v1.7**, aligned to consolidated portfolio **v1.9**). All requirement and
gate rows in the roadmap are `PLANNED / NOT_RUN` until independently verified evidence closes
their named profile and subcriterion.

What exists in the repository right now:

- The `bedrock` discipline spine (task trees, durable memory, doctrine gates and CI).
- A minimal Rust workspace whose `evidara` binary in `crates/app` is still the starter
  placeholder; it is not an interpreter.
- Six gate task trees (`SD-G0` through `SD-G5`) plus `PROJECT-SETUP` under `docs/tasks/`.

What is **not** claimed: working extraction, qualified RGX limit or callback semantics,
SpecForge integration or admission, benchmark scores, SOTA superiority, exhaustive ambiguity
enumeration, or production readiness.

## Authority and system boundaries

| Participant | Owns | Never does for EVIDARA |
| --- | --- | --- |
| EVIDARA | Source/view mapping, typed candidates and derivations, validators, bounded evidence/status envelopes, local proposal lifecycle | Admit canonical application facts, invent complete enumeration, run general constraint search, forge proof witnesses |
| RGX (and optional PGEN) | Public pattern execution and grammar interfaces | Own document ontology or application proof |
| CONSILIX | Optional exact reconciliation over finite constrained models | Read raw text to guess meaning, decide source truth |
| SpecForge | SourceIR/EvidenceIR/SemanticIR/IntentIR pipeline, sealed proof and canonical admission | Treat an external proposal or solver witness as a substitute for registered proof |
| Domain packs and adapters | Versioned types, lexical/structural rules, validators and translation at real seams | Leak hardware or receipt semantics into the neutral core |

RGX is the primary pattern engine for RGX-backed profiles, but pure limit and effect status
reports (tracked under `LIMIT-STATUS`, `EFFECT-STATUS` and specific upstream issue records in
`ROADMAP.md` section 4.9) gate which operations may ship. Neutral schemas, source mapping,
codecs, validators, reference algorithms and local fixtures can advance independently.

## Profiles and gates

The six development gates (`SD-G0`–`SD-G5`) are logical dependency gates, not dates. Each
release profile declares a prerequisite DAG over **subcriteria** (`V16-P-A`):

- `REF`: internal schemas, codecs, finite reference algorithms and fixture outputs; never a
  production matcher or proof of RGX conformance.
- `PURE-RGX`: deterministic pure proposals through actual qualified RGX operations, including
  verified `LIMIT-STATUS` for used operations; no effects or exhaustive-alternative claim.
- `EFFECT-RGX`: adds selected qualified effect/continuation placements after `SD-G2` and
  verified `LIMIT-STATUS` plus `EFFECT-STATUS`.
- `PARTIAL` and `COMPLETE scoped producer`: neutral candidate-envelope interchange with
  `CONSILIX` or other consumers. Partial producers interoperate with explicit noncomplete
  status; exhaustive claims require `F05` or a separately proved domain-complete provider.
- `Receipt domain`: independent anti-specialization lane with exact decimal/currency policy
  and audited labels/rights.
- `SpecForge S1 / S2 / S3`: read-only shadow, owner-approved verified opt-in through a
  registered proof seam, and qualified deployment. Each is separately authorized; S1 or
  research route C never implies S2.

Two outcomes always stay orthogonal: **execution disposition** (completed, limited, pending,
cancelled, unsupported, invalid, fault, …) and **scoped coverage / claims**. A limit or fault is
never semantic rejection; a surviving independently checked witness does not become a
preferred, unique or exhaustive result; a valid locator does not prove semantic support.
