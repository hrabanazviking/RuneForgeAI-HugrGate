# 06 — Implementation Plan — Heimdallr's Watch (HG-H001–HG-H200)

**Status:** PROPOSAL. No code changes until Volmarr approves the recon report (his instruction 10). No cron is created by this plan — §6 is a schedule *shape* for ratification only.
**Grounding:** roadmap §3 (seven planes), §5 (Campaigns 01–20), §6 (Waves A–E + stop rules); recon deliverables 01–05 at 4cfb31a.

## 1. Architecture — the seven planes mapped to what exists

| Plane (roadmap §3) | Current state (recon) | Build posture |
|---|---|---|
| **Stable kernel** (contracts, core.decide, policy, errors) | Real and proven (5,962 passing tests); gaps: no outcome enum, error `__all__` incomplete, ladder bypassed | Freeze first (HG-H004), change only through the single integration owner (§5) |
| **Runtime packs** (backends, calibration, resilience) | Backends broad but unevenly evidenced (G7 PARTIAL); calibration post-hoc only; resilience library-rich, path-poor | Evidence per backend; wire circuit/fallback/health into the decide path; add bias-corrected readout |
| **Compatibility edge** (Jev/systemone, migration) | **Does not exist** (`jev` grep = 0 files) | Greenfield adapters at the edge only; core stays clean-room; per-version gate (amendment §4) before any "exact compatibility" claim |
| **Agent/protocol edge** (MCP/A2A/OpenAPI, reflex, agents) | agents/ substantial; **reflex_api disconnected from core**; rag/ unwired | Early architectural ruling: reflex either joins the canonical contract or is documented as a separate judgment form with its own contract — no silent third semantics |
| **Extension plane** (plugins, SDKs) | Plugins load in-process with D1 containment defect; SDKs complete-looking except Mojo | Fix D1 + metadata-only discovery before any plugin-ecosystem growth; SDK conformance runs per release |
| **Operations plane** (config, doctor, deploy, observability) | Config fragmented (3 loaders); doctor is a 4-check live probe that fails on the resident; systemd unit strong; XDG absent | Central schema + `config explain` CLI; doctor rebuilt as pluggable/offline-capable; XDG paths |
| **Knowledge plane** (RAG, memory, ledger, provenance) | RAG read-only and unwired; ledger append-only with no retention API; provenance/memory have purge machinery | Wire RAG evidence into decisions with freshness owned by the plane; owner ruling on ledger retention (X12) |

**Canonical result invariants (roadmap §3, to be made real in HG-H023):** UNKNOWN / ABSTAIN / UNSUPPORTED / DENIED / UNAVAILABLE / DEADLINE_EXCEEDED as distinct, typed outcomes — today they exist only as error classes and verdict strings. Fail closed for authorization consumers.

## 2. Dependency ordering — Waves A–E with serialized decisions

**Wave A (H001–H030) — Truth, contracts, policy.** Serialized gates:
1. **S-A1: HG-H006 ratification** (Decision D1) — blocks all Campaign 03 implementation, not research.
2. **S-A2: Baseline re-measurement under a pinned environment** (ml extra installed, supported Python, Ollama state declared) — the 4cfb31a baseline (5,962/23/5) is archived as FAIL; §7 target ratification happens *after* this re-baseline (Decision D2).
3. **S-A3: Contract freeze (HG-H004)** — outcome enum, error `__all__`, version constants — single integration owner only; every later wave builds on this freeze.
4. **S-A4: D1 plugin containment fix + D2 inventory path fix** — small, early, high-signal; D1 before any plugin work anywhere.

**Wave B (H031–H080) — Config, resilience wiring, security wiring, doctor, plugins.** Parallelizable across teams once A3 lands. Serialized: **S-B1: auth model for exposed servers** (HG-H052/53) must land before any non-loopback exposure work or compatibility-edge hosting. Doctor rebuild (incl. X6 resident compatibility) can start immediately after A3.

**Wave C (H081–H120) — Interoperability + Viking.** Serialized gates:
1. **S-C1: per-API-version gate** (amendment §4) for the first Jev target version — terms/patent note + source boundaries + owner approval — before "exact compatibility" language anywhere.
2. **S-C2: Viking identity decision** (Decision D4) before Campaign 11 spends anything: preserved artifact / role / future trained line. **HG-H101 preservation (copy the purplelongship blob + both manifests + Modelfile with the deliverable-04 hashes) should be Wave A work regardless** — the artifact is one disk failure from gone.
3. **S-C3: corpus before variants** (HG-H103 → HG-H104 → variants). Without corpus+pipeline, Campaign 11 produces renames, not a family — recon's central Viking finding.

**Wave D (H121–H170) — Agents/protocols, multimodal, platforms.** Serialized: reflex-canonical ruling (from Wave A architecture work) before Campaign 14 builds on it; multimodal judgment spec before Vision variant (shares HG-H108 with Campaign 11/12).

**Wave E (H171–H200) — Hardening, release, audit.** Includes executing the Ragnarök audit properly (R1 is NOT EXAMINED; HG-H198-class), the G20 release decision re-run (only after the version conflict is resolved — Decision D3), and Decision Index submission (X1) if the owner wants external standing.

**Stop rules (roadmap §6, carried):** no release gate passes on a skipped mandatory test; a FAIL is archived as a failure, never re-labeled; BLOCKED is a work state, never a pass.

## 3. Coexistence with the two daily HugrGate crons (flagged, not merged)

The daily **minder** (currency/security sweep, ~05:56 EST) and daily **improvement forge** (≥1 h improvement coding, 16:15 EST) already operate on this repo. Proposed division, for Volmarr's ratification: **forge = small, self-contained, proven improvements** (its seeded backlog stands, with the calibration item re-scoped per deliverable 01 §1 — the defect is skip-behaviour, not calibration code); **campaign = the 200-slice road** with contract changes flowing only through the integration owner. The minder continues unchanged. Neither cron is modified by this plan.

## 4. Risks

| Risk | Mitigation |
|---|---|
| Baseline numbers not comparable across environments (19/23 failures are environmental) | Pinned-env gate (S-A2); environment declared in every slice record |
| Compatibility work outruns its legal basis (O1: no recorded patent/FTO/trademark review) | Amendment §4 per-version gate; X2 terms review early in Wave A |
| Viking baseline lost (single blob, server down, rights unrecorded) | HG-H101 preservation in Wave A; rights resolution before any redistribution |
| Contract churn breaks consumers (resident, NSE judge_client, Hermes plugin, SnowFall) | Single integration owner; freeze in Wave A; consumer contract tests in every gate |
| Security wiring changes live behaviour (auth on servers the resident depends on) | Loopback-first rollout; resident redeploy stays Volmarr's word (Decision D7) |
| Two daily crons + campaign collide on the same tree | §3 division; campaign work in per-slice worktrees; forge keeps its own worktree discipline |

## 5. Organization (proposal)

- **Six build teams** mirroring the recon workstreams (core/contracts; interop/policy; research/competitive; Viking/models; platforms/ops/doctor; security/plugins), each with per-worker worktrees and slice records per roadmap §4's evidence contract.
- **Two independent auditor seats** (not builders): one for contract/evidence-contract conformance, one for security/legal-gate conformance. No team certifies its own claims — the recon cross-verification pattern (four readers on plugins.py) becomes the standing pattern for load-bearing findings.
- **Single integration owner** for all kernel/contract changes (spec, result, errors, protocol): one named seat merges contract PRs; everyone else proposes.
- **Coordinator** keeps the campaign state board current and banks slices incrementally with ls-remote verification, per house git discipline.

## 6. Keeper / schedule shape — PROPOSAL ONLY (no cron created)

- One **campaign keeper** (10-minute ticks, house keeper law: restarts stopped slice work, continues slice by slice; stands down while a main-session writer is active — the SnowFall keeper pattern).
- Slice rhythm: build → own battery + neighbour suites → bank per slice; full suite once per wave of ten.
- Daily summary to the campaign board; auditor seats report per wave gate, not per slice.
- This shape takes effect only on Volmarr's word, alongside campaign approval.

## 7. DECISIONS FOR VOLMARR (numbered, ratifiable)

1. **D1 — HG-H006 policy amendment:** ratify Draft Amendment A1 (deliverable 02 §2) as written, amend it, or reject it. It strikes two CLEAN_ROOM clauses, narrows the oracle firewall, and installs the per-API-version gate. Nothing in Campaign 03 implements until this is decided.
2. **D2 — Baseline targets timing:** ratify roadmap §7's measurable targets *after* the pinned-environment re-baseline (recon recommendation), or set interim targets now against the archived-FAIL 4cfb31a baseline (5,962/23/5).
3. **D3 — README/version reconciliation:** choose Option A (code steps back to alpha lineage), B (you update the README to 1.0 yourself), **C (recon recommendation: 1.0.0 = API/contract stability, product remains alpha; no README edit)**, or D (defer, recorded in the HG-H009 ledger). The G20 release decision stays BLOCKED until this is resolved.
4. **D4 — Viking identity:** rule what "Viking LLM" means going forward — (i) the preserved Ollama artifact (`gemma4viking4b`, sha256 c9213a33…), (ii) the decision-model *role* (today played by FLM `gemma4-it:e2b`), or (iii) a future trained line under Campaign 11. Recon recommends: preserve (i) now (Wave A), build (iii) under Campaign 11, and stop using the name for (ii).
5. **D5 — Spend gates:** set the approval thresholds for Campaign 11 training compute (e.g. Runpod) and for model/dataset downloads — per-item, per-wave cap, or blanket-with-reporting.
6. **D6 — Exact-compatibility legal review scope:** which API versions get the §4 gate review first (Jev/System One first, recon recommends), who performs the terms/patent review, and whether the still-unread TypeSafe ToS/pricing/Models/Confidence/Errors pages are fetched as part of it (X2).
7. **D7 — Resident redeploy policy during the campaign:** the live resident keeps running its frozen pre-consolidation checkout until you say otherwise (current standing practice), or it tracks main at wave gates. Recon recommends frozen-until-ordered, with doctor-compatibility (X6/D5) fixed in the *doctor*, not by redeploying the resident.
8. **D8 — License follow-ups:** authorize the small verification fetches left open by recon — jevos weights card (X3), AgentJev dataset license, NeoHorse/Tacitus chain-of-license (X4) — under the HG-H013 standard.
9. **D9 — Ragnarök audit (R1):** it was never examined (executor was external; no artifacts in-repo). Commission its proper execution in Wave E (HG-H198-class), and name the executor: an internal independent team or an external auditor.
10. **D10 — Docker assets:** the repo ships Docker packaging assets; house law forbids *running* Docker on your machines. Confirm packaging-for-others may remain in the repo (recon's reading), or rule it removed.
