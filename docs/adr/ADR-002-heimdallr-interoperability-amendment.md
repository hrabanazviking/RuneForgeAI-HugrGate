# ADR-002: Interoperability Amendment (Heimdallr's Watch)

**Date:** 2026-12-16
**Status:** Accepted — ratified by the owner

## Problem

HugrGate's clean-room policy prohibited compatibility with proprietary
decision APIs. The owner has directed a change of mission:
`HUGRGATE_HEIMDALLR_UNIVERSAL_JUDGMENT_ROADMAP.md` §1 makes HugrGate a
universal, local-first, model-agnostic machine-judgment platform and
directs lawful drop-in interoperability and easy migration from Jev and
other decision engines, while retaining the independently engineered
core and clean-room provenance. The old prohibition and the new mission
cannot both stand.

## Decision

Amendment A1 to `CLEAN_ROOM.md` is ratified and in force (full text
appended to `CLEAN_ROOM.md`). The governing statement of the new policy
is the Heimdallr roadmap §1, per the owner's ruling of 2026-12-16: "the
policy amendment becomes what this newest document says. I ordered this
and I said the old stance is now stale."

In substance:

- Published-interface interoperability is permitted from public
  documentation, permissively licensed open-source implementations, or
  gated black-box observation; compatibility lives at the edge, never
  in the core.
- Superseded in part: the "API schemas" copying bar (interfaces yes,
  implementation code no), the "drop-in clone" description bar
  (accurate compatibility language yes, identity claims no), and the
  oracle firewall (narrowed by the per-version gate below). Conflicting
  language in `HugrGate_ROADMAP.md` Phase 0.1/1.1 and the Ragnarök
  roadmap Phase 18 is governed by the amendment.
- Hard boundaries stand absolute: no reconstruction of internals, no
  proprietary outputs as training targets, no confidential material, no
  misrepresentation of affiliation.
- Exact compatibility with any specific API version requires the
  Amendment A1 §4 gate: version identifier, terms/license/patent
  review note, source boundaries, and owner approval — recorded per
  target as its own ADR.

## Rationale

Public-interface interoperability is distinct from reconstructing
proprietary internals. Judgment should belong to the beings and systems
that use it; a migration path off a vendor is part of that ownership.
The per-version gate keeps every compatibility claim an evidence claim,
and the preserved original policy text keeps the change explicit rather
than silent.
