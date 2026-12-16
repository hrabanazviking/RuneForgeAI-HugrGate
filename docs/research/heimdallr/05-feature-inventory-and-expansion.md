# 05 — Feature Inventory & Expansion — Heimdallr's Watch Recon

**Basis:** recon worktree at 4cfb31a; team files T1–T6. Classification per roadmap §4 evidence contract: **EXISTS** (present + execution evidence), **IMPROVE** (present but partial/unwired/unproven), **NEW** (absent; roadmap slice exists), **EXPANSION** (beyond the 200 slices). Vendor figures are labeled VENDOR CLAIM wherever used.

## 1. Capability classification by campaign

| Campaign | EXISTS | IMPROVE | NEW (roadmap slice) |
|---|---|---|---|
| 01 Truth & contracts | census, dep graph (0 cycles), gate-meta tests | error `__all__` (95 defined/64 exported), outcome algebra (no enum in DecisionResult), version constants (sdk.py hardcodes protocol string), path-independent inventory (D2) | HG-H001 re-runnable manifests; HG-H008 workload baseline; HG-H010 pinned-env gate |
| 02 Policy & research | CLEAN_ROOM, RULES.AI | roadmap authority overlap (3 roadmaps + Ragnarök) | HG-H006 amendment (DRAFT written, deliverable 02); HG-H013/H014 legal reviews; HG-H015 canonical Jev contract spec |
| 03 Interoperability | internal compat.py (schema migration only) | — | **Everything Jev-facing is NEW**: systemone surface (zero `jev`/`systemone` hits in package), Choice/Score/Noul/Box primitives, error taxonomy mapping, migration tooling |
| 04 Configuration | daemon YAML + configgen explain (library) | 3 unrelated loaders; defaults duplicated ×3; flag/file precedence bug-class (D8) | central schema, layered precedence, profiles, migrations, hot reload, keyring, `config explain` CLI (HG-H032–H039) |
| 05 Resilience | circuit breaker (library), chaos harness, retry budget | circuit/fallback/health not wired into decide path; deadline = per-backend thread only; no idempotency keys | supervision + scheduler are **built but dead in production** — wiring is IMPROVE, not NEW; end-to-end deadline propagation (HG-H043) is NEW |
| 06 Security | serde guards, secrets handling, STRIDE model, authz engine (library) | security/ is 24 modules of which **2 are live**; servers unauthenticated; ledger has no retention API | egress control (HG-H056) NEW; auth/TLS wiring (HG-H052/53) IMPROVE-by-wiring |
| 07 Doctor | 4 live-service checks | doctor fails against the house's own resident (D5); no offline checks despite docs claiming them | pluggable checks, profiles, JSON schema, check IDs, repair plans, support bundles (HG-H061+) — all NEW |
| 08 Plugins | entry-point discovery, validate on load | discovery imports+instantiates (docstring claims otherwise); constructor outside containment (D1) | metadata-only discovery, trust tiers, sandboxing (HG-H071–H072) |
| 09 Calibration | post-hoc calibration suite | tests don't skip without ml extra (D4) | **bias-corrected logit readout (AnyJev L0-style) NEW**; order-flip metric NEW |
| 10 Research (NeoHorse/AgentJev/AnyJev methods) | — | ladder exists but is bypassed by core.decide | method-strength `level` in results NEW; capped audited escalation NEW; shared-prefix multi-question encoding NEW |
| 11 Viking family | serving patterns (OllamaEngine, FlmEngine, SelectiveModelBackend); 24-case eval set; FLM tiny-model candidates | Viking default dangling (D6); baseline = one blob, one machine, no card/license | training corpus (HG-H103), training pipeline (HG-H104), registry (HG-H109) — all NEW; see deliverable 04 |
| 12 Multimodal | FLM Gemma4 packages carry vision+audio weights on disk | resident decision path is text-only | Box-style image grounding, visual judgment spec/ingestion/eval — NEW |
| 14 Agents/reflex | agents/ (28 modules), escalation | **reflex_api never reaches the canonical core** (pure pattern matching); rag/ has zero in-package consumers | canonical-core integration or explicit separate-contract ruling — decision needed, then NEW wiring |
| 17 Linux/deploy | hardened systemd unit; pip install | XDG absent (hardcoded ~/.config path); resident unit minimal | XDG paths (HG-H162), pipx/uv/distro evidence, macOS/Windows real-OS verification |
| SDKs | Python/C/Go/Rust/TS complete-looking | Mojo PARTIAL (self-declared not compile-verified); SDK suites not executed in recon | SDK conformance runs per release; Mojo compile verification |

## 2. The five P0 gaps vs the field (from deliverable 03)

1. **No Jev/systemone surface at all** — the mission's centrepiece is greenfield. HG-H015 must specify from canonical contracts and published docs, never by probing the live service (score indexing diverges across implementations: NeoHorse from 0, AnyJev from 1, Jev docs example 0–2 rubric).
2. **No bias-corrected logit readout** — AnyJev's L0 (rotation averaging + label-prior division, zero labels) raised auto-decidable share 7.7%→46.3% *in its own committed artifacts*; HugrGate calibration is post-hoc only.
3. **No method-strength `level`** in DecisionResult/provenance — consumers cannot require a minimum method strength.
4. **No capped, audited escalation** — AnyJev caps chain-of-thought share and mandates route reporting; HugrGate's escalation/ladder is unbudgeted.
5. **No candidate-head small model + no external leaderboard presence** — HugrGate/Viking appear on no Decision Index board.

## 3. Expansion candidates beyond the 200 slices

| # | Candidate | Value | Cost | Depends on |
|---|---|---|---|---|
| X1 | **Decision Index submission** (external validation of the best HugrGate/Viking configuration) | Independent standing; the field's scoreboard | Low–medium: eval harness + submission | Campaign 09/11 maturity; §4 gate evidence |
| X2 | **Jev error-taxonomy & terms fetch review** (TypeSafe ToS/pricing/Models/Confidence/Errors pages — NOT EXAMINED in recon) | Closes HG-H014 honestly; de-risks HG-H006 ratification | Low: reading + legal note | Owner approval of review scope (Decision D6) |
| X3 | **jevos weights license resolution** (HF card fetch failed HTTP 429 in recon, not retried) | Unblocks a wire-compatible reference implementation's reuse disposition | Low | One follow-up fetch; HG-H013 standard |
| X4 | **Chain-of-license verification** before any distribution of NeoHorse-Jev-derived (Qwen3.5 root) or Tacitus-derived (Gemma-4-31B-it root) artifacts | Prevents shipping blocked assets | Low | HG-H013 |
| X5 | **ARM/edge device lab** (Pi/Jetson-class physical runs for G8 + Viking Edge) | Converts PARTIAL claims to VERIFIED; NPU numbers do not transfer to ARM CPU | Medium: hardware time on Mimir + one x86 control | Device survey first |
| X6 | **Resident–doctor compatibility fix as an early slice** (D5) | The house's own doctor should diagnose the house's own resident before Campaign 07 generalizes | Low | None — small, high-signal |
| X7 | **`config explain` CLI surfacing** (library function exists) | Immediate usability win; proves the config plane early | Low | Campaign 04 schema decision |
| X8 | **Ragnarök audit execution** (R1 is NOT EXAMINED; executor was external) | Closes the oldest open audit honestly | Medium | Owner chooses executor (Decision D9) |
| X9 | **OPA / NeMo Guardrails design study** for the policy plane (mature references, Apache-2.0) | Avoids reinventing policy-as-code semantics | Low | None |
| X10 | **Laya / Kev / Open-Jev-9B primary-source reads** (vetted as real in recon, REFERENCE ONLY so far) | Completes the competitive registry | Low | None |
| X11 | **Model-hash attesting health endpoint** (jevos `/health` returns model-file SHA-256 — a pattern worth adopting) | Cheap trust signal for every deployment | Low | Contracts plane (HG-H023) |
| X12 | **Judgment-ledger retention ruling + API** (ledger is append-only, no deletion path; HG-H059) | Privacy completeness; needs owner ruling, not silent engineering | Low | Owner ruling |

## 4. Honesty notes
- No competitor was executed in recon; every performance figure in deliverable 03 is a vendor claim or the project's own committed artifact, labeled as such.
- "COMPLETE-LOOKING" SDK verdicts mean source-complete on read; only Python's suite was executed.
- The 118 importer-less modules are *unwired surface*, not proven dead code — classification at slice time must check tools/ and end-user entry points before any removal is proposed.
