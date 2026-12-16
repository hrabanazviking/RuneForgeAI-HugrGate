# Clean-Room Policy — RuneForgeAI-HugrGate

HugrGate is developed as an **independent implementation of general
decision-inference concepts**, not as a reconstruction of any proprietary service.

> **AMENDED — 2026-12-16, by order of the owner (Volmarr Wyrd).**
> Amendment A1 (appended at the end of this document) is in force. The
> interoperability stance of `HUGRGATE_HEIMDALLR_UNIVERSAL_JUDGMENT_ROADMAP.md`
> §1 governs: lawful drop-in interoperability and migration from Jev and
> other decision engines is now an explicit project goal, with the
> independent clean-room core retained. The earlier blanket prohibition
> on API compatibility is superseded as specified in Amendment A1; the
> original text below is preserved, and the amendment's hard boundaries
> stand absolute.

## Hard Rules

Contributors must not:

- use proprietary model outputs to train, distill, or tune HugrGate
- reverse engineer proprietary decision services
- attempt to infer proprietary model architecture
- copy proprietary SDK implementations or API schemas
- copy proprietary examples, documentation, or benchmarks
- reproduce proprietary benchmarks verbatim
- use confidential or leaked technical material
- submit code derived from non-compatible-licensed sources
- describe the project as a drop-in clone of a proprietary product

## Proprietary-Service Firewall

Developers implementing the core must **not use proprietary decision
services as behavioral oracles**. Testing uses independently constructed
datasets and open models.

## Research Sources (preferred)

- textbooks and academic papers
- public standards
- open-source implementations with compatible licenses
- public-domain mathematical methods
- independently developed benchmarks
- well-established machine-learning techniques

## Architecture Decision Records

Important choices are documented in `docs/adr/` with: problem, public
references used, alternatives considered, independent rationale, license
info for dependencies.

## Amendment A1 — Interoperability and Compatibility (Heimdallr's Watch)

**Ratified:** 2026-12-16, by order of the owner, Volmarr Wyrd — in his
words, the policy becomes what the newest document
(`HUGRGATE_HEIMDALLR_UNIVERSAL_JUDGMENT_ROADMAP.md` §1) says, and the old
stance is stale. Recorded as `docs/adr/ADR-002-heimdallr-interoperability-amendment.md`.

**1. Supersession.** This amendment replaces the following clauses of
this policy insofar as they conflict with it:

- "copy proprietary SDK implementations or API schemas" — **superseded
  in part**: implementing published API *interfaces* for interoperability
  is permitted under §§2–4 below. Copying SDK *implementation code*
  remains barred.
- "describe the project as a drop-in clone of a proprietary product" —
  **superseded in part**: accurate, non-affiliating compatibility
  statements are permitted and required under §5. Claiming to *be* the
  other product remains barred.
- The Proprietary-Service Firewall ("must not use proprietary decision
  services as behavioral oracles") — **narrowed**: gated black-box
  interoperability testing is in scope under the §4 gate. The firewall
  otherwise stands; core development never tunes itself against a
  proprietary oracle outside that gate.

The same supersession governs conflicting language in earlier roadmaps,
including `HugrGate_ROADMAP.md` Phase 0.1/1.1 and the Ragnarök roadmap's
Phase 18 "no Jev comparison" sequencing (crosswalk items R2/R3).

**2. What is permitted.** HugrGate may implement interfaces that are
*interoperable* with external judgment systems — including
request/response shapes, wire formats, error taxonomies, and
client-visible behaviour of published APIs (beginning with the
Jev / System One family) — where the interface facts used are drawn
from (a) publicly published documentation, (b) permissively licensed
open-source implementations, or (c) the project's own black-box
observations under §3. The HugrGate core remains an **independent
clean-room implementation**: compatibility lives at the edge
(compatibility adapters), never by importing another system's
internals.

**3. Hard boundaries (unchanged, absolute).**

- No reconstructing, decompiling, or inferring another system's
  *internal* implementation (weights, training data, algorithms,
  infrastructure) for the purpose of copying it.
- No proprietary model outputs used as training targets — for any
  HugrGate or Viking model. This boundary is absolute and survives any
  future amendment unless the owner revokes it explicitly.
- No use of confidential, leaked, or access-controlled material. No
  interrogation of a service beyond its published terms. No
  credentials, accounts, or access the project is not lawfully
  entitled to.
- No misrepresentation: HugrGate is not Jev, is not affiliated with
  TypeSafe or any other vendor, and compatibility claims must name the
  exact API version tested.

**4. Per-API-version gate.** Exact compatibility with a specific
external API version may be claimed only after all of the following are
recorded for that version: (a) the published version identifier; (b) a
terms/license/patent review note; (c) the source boundaries used
(which of §2(a)/(b)/(c) supplied each interface fact); (d) owner
approval. Until then, work is described as *interface research* or
*partial compatibility*, never exact compatibility.

**5. Language.** Permitted: "implements an interface interoperable
with <API> version <X> as tested on <date>", "migration path from
<system>". Prohibited: any wording implying endorsement, affiliation,
or identity with the external system or its vendor.

**6. Assets.** Per-revision permissive-asset verification for every
external asset HugrGate ships or depends on, with **code, weights, and
data rights recorded separately** (a permissive code license never
implies permissive weights). Unclear provenance is blocked from
distribution (the HG-H013 standard).

**7. Record.** Each ratified compatibility target is recorded as an
ADR in `docs/adr/` naming the §4 gate evidence.
