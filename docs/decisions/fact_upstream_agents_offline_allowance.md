# Upstream PGEN and RGX agent availability (offline — lack of allowance)

- **Type:** `reference`
- **Date:** `2026-12-26`
- **Status:** `active`
- **Owner / source:** Maintainer statement in EVIDARA session (`2026-12-26`): "PGEN and RGX are offline due to lack of allowance."

## The fact / decision

The PGEN and RGX upstream agents/peers are **offline due to lack of allowance**. On this ReasonBraid tenant no upstream RGX, PGEN or SpecForge peers are enrolled (confirmed earlier by `bedrock-ttys018`), and `bedrock-a` had already signed off. EVIDARA therefore must not expect upstream peer replies or upstream commits/pushes to arrive from peer agents while this state holds.

## Consequences and how to apply

- **Strict read-only stays absolute:** PGEN/RGX offline agents do **not** grant EVIDARA permission to edit their checkouts, commit in their repos, push for them or send patches into their `.git`. Any upstream change still belongs to upstream's own agent/maintainer when capacity returns (`§21`, `V17-P-01`).
- **Upstream requests route through the maintainer:** new upstream defect/capability needs or publication requests are recorded in `upstream/issues/ledger.json` and `upstream/requests/` and surfaced to the maintainer rather than messaged into an unenrolled/offline peer void. Our adopted 13-item ledger and 36 original report files remain the durable handoff for when allowance returns.
- **Unaffected EVIDARA G0 work continues (roadmap `V19-SD-05` surviving scope):** canonical codec/schema vectors, pack/validator/operator ADRs, source mapping, threat/rights and evaluation design, and pure bounded reference/spike code proceed without upstream agents. `PURE-RGX`, `EFFECT-RGX`, `F05` completeness and public reproducible release profiles stay explicitly unqualified/blocked where their upstream prerequisites are unverified.
- **Local candidate objects are read-only evidence only:** immutable commits already in local upstream object stores (such as RGX `439b37f8…` and PGEN `69e39420…`) remain referenceable for design and, only in EVIDARA-owned isolated same-volume scratch with explicit authorization/scope, experimental candidate probes. They are never public release pins and never Cargo path dependencies committed to EVIDARA.

## Re-opening rule

Re-open upstream communication when the maintainer reports allowance restored or supplies a fresh onboarding link to an upstream peer/tenant, or when upstream commits appear on public GitHub remotes. Until then do not poll offline peers or fabricate acknowledgements.
