# 13 — Wave A Completion Record (HG-H001–HG-H010) — Heimdallr's Watch

Campaign 01 formalized. Each section is the slice's gate verdict with its evidence, verified at the head named in the section. The wave's reference baseline is deliverable 10; the contract freeze is deliverable 11.

## HG-H001 — Repository census — **PASS**

Re-run at `1855a20` (the wave's baseline head) and matching the recon census at 4cfb31a exactly: **482 core modules, 103,883 core LOC, 511 Python files under tests/ (509 test_*.py), 77,519 test LOC**. Entry points audited: console scripts `hugrgate` (`hugrgate.cli:main`) and `hugrgate-server` (`hugrgate.daemon:main`) are the only declared entry points — no `[project.entry-points]` plugin table and no `__main__.py` exist. The module/public-name manifest is the generated inventory (`docs/campaign-i/003-public-api-inventory.md`, 482 modules / 2,849 public names), now reproducible in any checkout after the WA-D1 fix (deliverable 10 §5): re-running the census generator on the same revision yields a byte-identical manifest, verified in a differently-named copy of the tree. Dependency and public-API inventory: deliverables 10 §7 and 11.

## HG-H002 — Roadmap crosswalk — **PASS**

The 35-row crosswalk stands as deliverable 02 §1 (Gjallarbrú G1–G20, Ragnarök R1–R3, Tvíheimr T1–T7, original/cross-cutting O1–O5), each row carrying evidence or an explicit NOT EXAMINED — R1 (Ragnarök audit execution) is the standing NOT EXAMINED, assigned to an internal independent team in Wave E by the owner's D9 disposition. No duplicate planned subsystem was found: the Heimdallr roadmap is additive to Gjallarbrú, and deliverable 05's expansion candidates (X1–X12) were checked against the crosswalk rows before proposal. Verified present and current at this head; the G20 release row remains BLOCKED in substance until a future release gate re-runs it — recorded, not waved through.

## HG-H003 — Execution-path tracing — **PASS as an inventory; the traced divergences are FAIL-grade findings carried as debt**

Traces stand in deliverable 01 §4 and were re-verified at this head: the native library, CLI, daemon and SDK paths route through the canonical core (`core.decide`, which identifies policy, backend, output and provenance). Two paths still do not: **(1) `hugrgate/reflex_api.py` contains zero references to the canonical core, DecisionPolicy or DecisionResult** (grep-verified at this head) — it is pure pattern matching with no policy or provenance; **(2) the `rag/` package has no in-package consumers** (the single textual match in `edge/gate.py` is a comment fragment, not an import). `core.decide` also never references LadderRouter (grep-verified): routing lives in `routing/` while the core resolves a single backend, so failover semantics differ by entry point. Per the wave's scope these are **recorded as known debt for Campaign 03** (the reflex-canonical ruling precedes Campaign 14 per deliverable 06) — not redesigned here. The slice's gate — every trace identifies its route and disconnected code is flagged — is met.

## HG-H004 — Contract freeze — **PASS**

The freeze is deliverable 11, taken at main `df95d26` against the re-baseline: public surface (20 top-level exports; 482 modules / 2,849 names), DecisionResult exactly as it stands (no outcome enum — abstention is `value=None`), SPEC_TYPES with the numeric/multilabel capability gap stated, DecisionPolicy defaults, and the error taxonomy with its known `__all__` defect (95 classes defined, 64 exported, re-counted at this head). Accidental exports are identified there (the 31 unexported error classes are the inverse case: defined-but-unexported). Compatibility regression runs against this snapshot via the gate subset; proposed breaks require owner approval.

## HG-H005 — Dependency map — **PASS**

Deliverable 01 §6 stands (package layering, extras map, transitive-risk notes) and was re-proven at this head from the environment side: the wheel's sole hard dependency is `pyyaml>=6.0`; a clean venv installed from the wheel **imports with no optional ML/server packages present** (deliverable 10 §6) — the gate's base-install requirement holds. Zero circular imports (the import-cycle suite passes inside the re-baseline run). Import cost in the pinned env: `import hugrgate` ≈ 291 ms cumulative (Python 3.13.13, this machine — a measurement of this env, not a budget). Extras are platform-honest: mlx is Apple-only; tensorrt/npu target vendor hardware; neither is installable here and neither is silently required by the base.

## HG-H006 — Policy revision — **PASS (ratified and enacted before Wave A)**

Amendment A1 is in force in `CLEAN_ROOM.md` (original text preserved below the amendment) and recorded as `docs/adr/ADR-002-heimdallr-interoperability-amendment.md`, ratified by the owner's direct order of 2026-12-16 ("the policy amendment becomes what this newest document says"). The separate legal/licensing track is Decision D6 as ruled: Jev/System One first, house crews, per-API-version gates under A1 §4 — no exact-compatibility claim ships ahead of it. Both ADR files verified present at this head.

## HG-H007 — Viking inventory — **PASS with the reproduction leg recorded as BLOCKED**

Deliverable 04 is the inventory and stands: the incumbent "Viking LLM" is an Ollama rename of `tripolskypetr/gemma4-uncensored-aggressive` (Modelfile FROM + `num_ctx 16000`; no adapter, no training, no model card, no license record), weights blob sha256 `c9213a33b16d513482790bb7092243f783a450e35f7deca584a41e0470afdb97`, existing only in purplelongship's Ollama store. Integration code: `model_backend.py`'s Viking default is dangling; the live resident's judge is stock FLM `gemma4-it:e2b` (proven by a live call at recon). The gate's reproduction leg — reproduce the existing local Viking decision path — is **BLOCKED, recorded not waved**: at recon the purplelongship Ollama server was down and the artifact exists nowhere else; Wave A's work site is purpleraider and the resident tree is out of bounds. **Preservation (HG-H101) is therefore the wave's loudest open item**: deliverable 06 already assigns it to Wave A urgency — the artifact is one disk failure from gone — and it needs a purplelongship action outside this wave's site orders (see open items).

## HG-H009 — Maturity and debt ledger — **PASS**

The ledger is deliverable 01 §§3+7 as extended by this wave: recon defect ledger (plugins.py:125 constructor escape; discovery-imports-plugins; errors.py `__all__` — 31 of 95 unexported, re-counted; Doctor-vs-resident failure; unauthenticated servers; egress absent; ledger has no deletion API), the two decision-path divergences (HG-H003), and Wave A's own WA-D2…WA-D5 (deliverable 10 §4): ten environment-sensitive availability tests needing isolation, the environment-stamped deplat manifest, 94 ruff findings, 11 mypy errors in 6 files. Every entry carries an exact location and a repro or measurement. Priorities: (1) HG-H101 preservation; (2) plugin containment (S-A4 second half → HG-H072); (3) WA-D2 test isolation, which is what stands between the pinned env and a green suite; (4) ruff/mypy cleanup as ledger slices. Deletions are **not** approved by this ledger — the owner approves deletions separately (roadmap gate), and none was taken in Wave A.

## HG-H008 — Workload baseline — **PASS (synthetic leg); consented leg NOT EXAMINED**

Banked earlier in this wave: the versioned synthetic corpus v1 (44 cases; binary/categorical/ordinal/multilabel/numeric/uncertainty/failure; short and long contexts) with manifest and driver suite — see `tests/workloads/` and `tests/test_workloads_v1.py`. The gate's consented RuneForgeAI workload leg is **NOT EXAMINED**: no collection/sanitization mechanism for real decision workloads exists yet, and none was improvised from the resident's ledger (its contents are the owner's judgment data). Recorded as a Campaign 01 remainder for a later wave with an approved collection design.

## HG-H010 — Baseline release gate — **FAIL, archived as failure (deliverable 10)**

The pinned-environment re-baseline is deliverable 10: 5,967 passed / 13 failed / 2 skipped, every failure classified (WA-D1 fixed in-wave; WA-D2–D5 recorded). No roadmap work was credited against the old baseline; all Wave A verdicts above cite this re-baseline or evidence re-verified at the current head.

## Wave A open items (handed up, none blocking Wave B's start on the freeze)

1. **HG-H101 preservation (urgent)** — copy the purplelongship Viking blob + manifests + Modelfile with deliverable-04 hashes to durable storage. Needs a purplelongship action; outside Wave A's site orders.
2. **Plugin containment fix (S-A4 second half)** — deliverable 06 places it in Wave A's serialized gates; Wave A's executed orders covered H001–H010 + freeze, so it is recorded here as planned-but-not-executed rather than silently absorbed. It must land before any plugin work anywhere (HG-H072's precondition).
3. **WA-D2 test isolation** — the ten availability tests; the pinned env cannot go green until they are isolated or honestly skipped by install state.
4. **Consented workload collection design** (HG-H008 remainder).
