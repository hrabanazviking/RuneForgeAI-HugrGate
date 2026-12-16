# 02 — Roadmap Crosswalk, HG-H006 Policy Amendment Draft, and Version Conflict

**Source:** Team T2 (crosswalk + policy), verified against the recon worktree at 4cfb31a and the live main ref (ls-remote) on 2026-12-16. Full evidence in hidden_files/recon-t2-crosswalk-policy.md. RECON record. §2 was RATIFIED by the owner on 2026-12-16 and enacted as Amendment A1 to CLEAN_ROOM.md (see docs/adr/ADR-002); the text below is preserved as ratified.

**Verdict vocabulary:** VERIFIED (artifact + execution evidence) · PARTIAL · NOT EXAMINED · BLOCKED · SUPERSEDED.

## 1. Crosswalk summary — 35 rows

**Totals: VERIFIED 24 · PARTIAL 6 · BLOCKED 1 · SUPERSEDED 2 · NOT EXAMINED 1 · PASS 1**

### Gjallarbrú (G1–G20) — selected rows; full table with per-row evidence in the T2 file
| Claim | Verdict | Key point |
|---|---|---|
| G1 500-slice completion | VERIFIED | 482 core modules on disk; 5,963 passed at aac7936, re-measured 5,962/23/5 at 4cfb31a |
| G2 CLI & docs (17 subcommands) | VERIFIED | 17 subcommands counted in cli.py; README help matches |
| G3 Protocol (JSON-RPC + REST) | VERIFIED | protocol.py frozen dataclasses; decision_server HTTP |
| G4 Local daemon | VERIFIED | daemon.py; deploy/systemd units |
| G5 Config (gen + explain + daemon) | VERIFIED (functionally) | configgen generates/explains; 9-key daemon config — see T5 for schema fragmentation |
| G6 Security (authz, replay, signing, SBOM…) | VERIFIED (as library) | 24 security modules present; **wiring into live servers is partial — see deliverable 01 §14** |
| G7 Backend breadth | **PARTIAL** | vLLM/MLX/TensorRT/OpenVINO are honest boundary adapters raising BackendUnavailable; only llama.cpp/Ollama/ONNX have live evidence |
| G8 Edge deployment | **PARTIAL** | rests on single-host harness evidence; no Pi/Jetson/NPU physical runs located |
| G9 Distributed/cluster | **PARTIAL** | no multi-node/LAN run evidence located |
| G10–G13, G15–G19 | VERIFIED | contract suite, plugin registry, calibration, observability/otel, privacy classes, benchmark registry, Python/C/Go/Rust/TS SDKs, conformance, spec-type declaration |
| G14 Mojo SDK | VERIFIED **as an explicitly unverified artifact** — roadmap text itself declares "design-complete but not compile-verified"; the crosswalk records the honest status, not completeness |
| **G20 Slice-500 "HugrGate 1.0" release decision** | **BLOCKED** | the release decision cannot currently hold: three-way version conflict (§3 below) + Windows/macOS/ARM64 matrix execution never examined |

### Ragnarök (R1–R3)
| Claim | Verdict | Key point |
|---|---|---|
| R1 Ragnarök audit | **NOT EXAMINED** | no Ragnarök audit artifacts in-repo; its executor was external. HG-H198 should execute it properly |
| R2 Sequencing ("no Jev comparison yet") | **SUPERSEDED** | replaced by Heimdallr §1 + the HG-H006 amendment draft (§2) |
| R3 Roadmap authority | **SUPERSEDED** | HugrGate_ROADMAP.md is now one of several overlapping roadmaps; canonical status needs an owner ruling (see §2.1, conflict 2) |

### Tvíheimr (T1–T7)
T1–T6 **VERIFIED** (HG-T1 resident protocol; HG-T2 selective backend; HG-T3 RAG decisions; HG-T4 memory/routing with the 2026-11-20 correction showing its first gate missed the consumer's real pattern needs; T5 includes a genuine live Aurelia binding re-proof; HG-T6 gauntlet). **T7 "Ready" gate: PARTIAL** — honestly ledgered 5,904 passed / 23 failed with zero campaign-only failures vs pristine main, but the "admission harness" is a fixture consumer in-repo and the suite was never fully green anywhere.

### Original / cross-cutting (O1–O5)
| Claim | Verdict | Key point |
|---|---|---|
| O1 Legal review (patent/FTO/trademark) | **PARTIAL** | **no recorded patent/FTO or trademark review located**, despite original Phase 0 requiring it — load-bearing now that interoperability is the mission |
| O2 Stub scan | **PASS** | only 10 TODO/NotImplemented hits in 9 files across 482 modules |
| O3–O5 | VERIFIED/PARTIAL per T2 file | duplication map: 13 Heimdallr slice groups map onto existing systems (contracts, routing, chaos/resilience, security/privacy, doctor, plugins, config, autotune, observability, evlab, memory/RAG/ledger, agents/reflex/server, SDKs). `compat.py` is internal-only; `grep -rli 'jev'` returns **zero files** — Jev interoperability work is genuinely new, not duplication |

## 2. HG-H006 — Policy Amendment A1 (ratified and enacted 2026-12-16)

> ### AMENDMENT A1 — RATIFIED 2026-12-16 BY OWNER ORDER — IN FORCE (enacted in CLEAN_ROOM.md)
>
> **Amendment A1 to CLEAN_ROOM.md — Interoperability and Compatibility (Heimdallr's Watch, 2026-12-16)**
>
> **1. Supersession.** This amendment replaces the following clauses of CLEAN_ROOM.md insofar as they conflict with it:
> - "Do not copy proprietary API schemas, message formats, error payloads, or client behaviour from Jev, TypeSafe, OpenAI, or any other vendor's documentation or service." — **struck and replaced by §§2–4 below.**
> - "Do not describe the project as a 'Jev clone', 'drop-in replacement', or 'compatible implementation'…" — **struck insofar as it bars accurate compatibility statements**; replaced by §5 (accurate, non-affiliating compatibility language is permitted and required).
> - "Oracle firewall: black-box testing against proprietary services is out of scope." — **narrowed by §3**: gated black-box interoperability testing is in scope under the §4 gate; the firewall otherwise stands.
>
> **2. What is permitted.** HugrGate may implement interfaces that are *interoperable* with external judgment systems — including request/response shapes, wire formats, error taxonomies, and client-visible behaviour of published APIs (beginning with the Jev / System One family) — where the interface facts used are drawn from (a) publicly published documentation, (b) permissively licensed open-source implementations, or (c) the project's own black-box observations under §3. The HugrGate core remains an **independent clean-room implementation**: compatibility lives at the edge (Campaign 03 adapters), never by importing another system's internals.
>
> **3. Hard boundaries (unchanged, absolute).**
> - No reconstructing, decompiling, or inferring another system's *internal* implementation (weights, training data, algorithms, infrastructure) for the purpose of copying it.
> - No proprietary model outputs used as training targets — for any HugrGate or Viking model. This boundary is absolute and survives any future amendment unless the owner revokes it explicitly.
> - No use of confidential, leaked, or access-controlled material. No interrogation of a service beyond its published terms. No credentials, accounts, or access the project is not lawfully entitled to.
> - No misrepresentation: HugrGate is not Jev, is not affiliated with TypeSafe or any other vendor, and compatibility claims must name the exact API version tested.
>
> **4. Per-API-version gate.** Exact compatibility with a specific external API version may be claimed only after all of the following are recorded for that version: (a) the published version identifier; (b) a terms/license/patent review note; (c) the source boundaries used (which of §2(a)/(b)/(c) supplied each interface fact); (d) owner approval. Until then, work is described as *interface research* or *partial compatibility*, never exact compatibility.
>
> **5. Language.** Permitted: "implements an interface interoperable with <API> version <X> as tested on <date>", "migration path from <system>". Prohibited: any wording implying endorsement, affiliation, or identity with the external system or its vendor.
>
> **6. Assets.** Per-revision permissive-asset verification for every external asset HugrGate ships or depends on, with **code, weights, and data rights recorded separately** (a permissive code license never implies permissive weights). Unclear provenance is blocked from distribution (HG-H013 standard).
>
> **7. Record.** Each ratified compatibility target is recorded as an ADR in `docs/adr/` naming the §4 gate evidence. This amendment itself, once ratified, is recorded the same way.

### 2.1 Ratification conflicts the owner must see (T2 §2.1)
1. **CLEAN_ROOM.md itself** — the amendment strikes two clauses and narrows a third (text above).
2. **HugrGate_ROADMAP.md Phase 0.1/1.1** — contains "imitate proprietary API signatures" language that is *easily missed*; the amendment must explicitly govern it or the old roadmap and CLEAN_ROOM will contradict each other.
3. **RULES.AI.md** — no direct conflict; its MD-first / owner-gate workflow aligns with ratification by ADR.
4. **AI.FOLLOW.THIS.NUMBER.ONE.RULE.md** — no conflict; ratification does **not** authorize any README edit.
5. **Ragnarök Phase 18** — its "no Jev comparison" sequencing is superseded by this amendment; record the supersession (crosswalk R2).

## 3. README / version conflict — proposal only (no README edit made or proposed for agent execution)

**Three-way conflict, verified from disk:**
- `pyproject.toml`: version `1.0.0`, classifier "Development Status :: 3 - Alpha"
- `hugrgate/__init__.py:31`: `__version__ = "1.0.0"`
- `release/freeze.toml:2`: `1.0.0rc1`
- `README.md:13-14, 687-688`: "Active Alpha / Version: 0.1.0"; README:741 "should still be treated as alpha software"; Alpha Reality Check section at README:781ff
- `CHANGELOG`: release structure stops at 0.1.0; everything since is Unreleased
- Prohibition files present: `EDITING_README.md_FILE_FORBIDDEN.txt`, `AI.FOLLOW.THIS.NUMBER.ONE.RULE.md`

**Owner options:**
- **A.** Code steps back to the alpha lineage (pyproject/__init__/freeze aligned to 0.1.x).
- **B.** Owner updates the README himself to 1.0 — asserts the Alpha Reality Check bar is met, which the G20 evidence does **not** currently establish.
- **C. (recon advisory recommendation)** Split the meanings: `1.0.0` denotes **API/contract stability**; the product remains alpha. Only option needing no README edit and no overstatement.
- **D.** Defer, with the discrepancy recorded in the HG-H009 debt ledger.

## 4. Crosswalk caveats
- Tvíheimr T7's honesty cuts both ways: its ledger is a model of the §4 evidence contract, but "Ready" was declared on a never-fully-green suite — the campaign should not repeat that pattern at its own release gates.
- G7's boundary adapters are *honest* (they raise BackendUnavailable rather than faking support) — the campaign's job is live evidence per backend, not new adapter code.
- O1 (no recorded legal review) becomes load-bearing the moment HG-H006 is ratified; the per-version gate in §4 of the draft is the mechanism that keeps it honest.
