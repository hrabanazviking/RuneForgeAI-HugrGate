# Recon T3 — Competitive Research (Deliverable 03)

**Campaign:** Heimdallr's Watch — HugrGate Universal Judgment (HG-H011–H020, Campaign 02)
**Team:** T3 — Competitive Research · **Mode:** RECON ONLY — no code changed anywhere
**Date accessed (all sources):** 2026-12-16
**HugrGate reference snapshot:** repo `hrabanazviking/RuneForgeAI-HugrGate`, worktree on purpleraider at
`~/hugrgate-recon-wt`, HEAD `4cfb31a56d79e7c4591b909cccb206d2c97e1b77` (2026-12-16 04:09:04 -0500,
"docs: add Heimdallr's Watch 200-slice universal judgment roadmap"). HugrGate code license on disk: Apache-2.0 (`LICENSE`).
**Evidence classes:** OBSERVED IN SOURCE = a primary artifact (source tree / README / model card / test files)
directly shows it · DOCUMENTED = vendor's own public docs state it · VENDOR CLAIM = vendor marketing/benchmark
figure, not independently reproduced here · NOT EXAMINED = no public primary evidence obtained in this pass.
**Vendor figures are never upgraded to OBSERVED.** No competitor was executed in this pass; every performance
number below is a VENDOR CLAIM unless it is a number committed in the project's own repo artifacts, in which
case it is still the project's own reported result (labeled as such).

---

## 1. Competitor registry (HG-H011)

### 1.1 TypeSafe Jev — proprietary hosted service + model
- **What it is:** Hosted **service / closed model** ("System One model"). Not a framework, not open weights.
- **Maintainer:** TypeSafe AI (typesafe.ai).
- **Pinned revision:** No source revision exists publicly. Public docs snapshot: docs home updated
  2026-11-12, Quick Start updated 2026-12-13, API reference updated 2026-10-27, Python SDK usage updated
  2026-11-23 (page "Additional Details" stamps on docs.typesafe.ai). Model versions named in third-party
  reporting of the vendor docs: `jev-1.13.0`, `jev-1.14.0` (alias `jev-latest`); the vendor docs themselves
  use `jev-latest` and `GET /v1/models` for enumeration — exact current version pinning from primary docs
  alone: **NOT EXAMINED** (models page not fetched in this pass).
- **Artifacts:** API only. No code, no weights, no data published. SDKs: Python (`typesafe-sdk`),
  JavaScript/TypeScript, Vercel AI SDK integration, and an "Agent Skill" for coding agents (all DOCUMENTED
  on docs.typesafe.ai).
- **Maturity signals:** Early access / waitlist via console.typesafe.ai (per vendor site + secondary
  reporting); production-style docs, OpenAPI spec at api.typesafe.ai, versioned model names.

### 1.2 jevos (feder-cr/jev) — open-source local decision runtime + model
- **What it is:** **Model + native runtime** — "an open-source alternative to Jev and Microsoft-Decision-1";
  a single C++ CPU binary serving Jev's wire format, plus its own trained checkpoint.
- **Maintainer:** feder-cr (Federico …; built "together with Loris Salsi (@LosaLosSantos)" per README).
- **Pinned revision:** `main` @ `2383312e05b4379aee3432140f44b06eaa53dddd`, accessed 2026-12-16.
  Repo created 2024-08-15; 70 commits; 942 stars; 155 forks; **4 releases / 4 tags** (tag names NOT EXAMINED
  individually; quickstart references a `jevos-v5-openvino-int8.zip` model archive and model id `jevos-v5`).
- **Artifacts (OBSERVED IN SOURCE — root tree):** `src/` (C++, `src/main.cpp` holds all options),
  `CMakeLists.txt`, `tests/` (`tests/check.py`), `scripts/build.py`, `export/`, `third_party/`,
  `THIRD_PARTY_NOTICES.md`, `wiki/`, `LICENSE`. Weights distributed via GitHub releases and Hugging Face
  `feder-cr/jev` (OpenVINO INT8 archive + GGUF for llama.cpp).
- **Maturity signals:** Release binaries for Linux x64 / Windows x64; committed benchmark chart vs Jev,
  Qwen3.5-4B, Laya; active wiki. Small-team project (2 named contributors).

### 1.3 AnyJev (nokia-applied-research/AnyJev) — framework / library + self-distilled model family
- **What it is:** **Framework (library) + models.** Two ways in: `Decider` — training-free logit readout that
  turns any open causal LM into a Jev-style decision model; `Tacit` — self-distilled checkpoints (1.7B–9B)
  plus a 31B "Tacitus" fine-tune. Research prototype graduating to a packaged library (PyPI `anyjev`).
- **Maintainer:** Nokia Applied Research (Nokia, Sunnyvale) — authors Jiamu Zhang, Tianze Yang, Yucheng Shi
  (Tencent Hunyuan), Evan Chen, Zixiang Nie, Kelly Wan, Liangjie Hong, Ninghao Liu (HK PolyU), Liang Wu.
  Technical report arXiv:2610.00831 (2026).
- **Pinned revision:** `main` @ `35311c58955716cb8955ce1368a665988bc63735`, accessed 2026-12-16.
  Repo created 2026-09-21; 57 commits; 1,740 stars; 192 forks; **4 releases / 4 tags**; library version
  referenced in Decision Index runs: anyjev 0.3.0.
- **Artifacts (OBSERVED IN SOURCE):** `anyjev/` package (backends: HF, vLLM in-process, vLLM server,
  SGLang, llama.cpp), `tests/`, `bench/` with committed result JSONs (e.g.
  `bench/results_v01/2026-09-22/Qwen__Qwen3-8B.json`, `bench/results_tacit/2026-10-06/`,
  `bench/results_decision_index/2026-10-21/…`), `docs/` (incl. `docs/rotation_budget.md`,
  `docs/limitations.md`), `examples/decision_index/`, `space/`, `THIRD_PARTY.md`, `CREDITS.md`, `ROADMAP.md`.
  Weights on Hugging Face under `morriszjm/` (Tacit-1.7B/2B/4B/8B/9B, Tacitus 31B).
- **Maturity signals:** CI badge, PyPI package with extras (`[hf]`, `[vllm]`, `[client]`), external
  leaderboard placements (Decision Index — see §2), explicit "Not affiliated with TypeSafe AI or Jev" notice.

### 1.4 NeoHorse / NeoHorse-Jev-4B (TokenRhythm/NeoHorse) — open-weight decision model family
- **What it is:** **Model family + inference source.** NeoHorse-1 (4B/9B agent LLMs, post-trained from
  Qwen3.5) and NeoHorse-Jev-4B, a prefill-only structured-decision model built on NeoHorse-1-4B with a
  **separate pointer/decision head** (`pointer_head.safetensors`).
- **Maintainer:** TokenRhythm (tokenrhythm.ai). Technical report on arXiv (2026-09-09, per repo News).
- **Pinned revisions:** GitHub `main` @ `c494069accfc2d08839675961c1fdfcc54ba0b92`, accessed 2026-12-16
  (repo created 2026-09-04; 13 commits; 1,681 stars; **0 releases / 0 tags** — distribution is via HF /
  ModelScope, not GitHub releases). HF model card `TokenRhythm/NeoHorse-Jev-4B` crawled copy dated
  2026-11-23; results updated 2026-09-24; NeoHorse-Jev-4B released 2026-09-24. **Exact HF model revision
  SHA: NOT EXAMINED** (not shown in fetched card text).
- **Artifacts (OBSERVED IN SOURCE):** repo root has `jev/` (inference source: vLLM/SGLang launchers under
  `jev/infer/…`, native `neohorse_decision` runtime), `examples/`, `TechnicalReport_NeoHorse_v1.pdf`,
  `LICENSE`. HF bundle: `backbone/` (unified multimodal safetensors, ≈9.08 GB), `tokenizer/`,
  `pointer_head.safetensors`, `model_manifest.json` (composition + provenance), `dist/` runtime wheel
  (`neohorse_decision-1.0.0`), `vision/`, `example_request.json`. GGUF + MLX builds exist for NeoHorse-1
  (not stated for the Jev variant — NOT EXAMINED for Jev-4B).
- **Maturity signals:** Very low commit count (13) against very large claim surface; no GitHub releases;
  extensive self-run evaluation tables on the card (VENDOR CLAIM class, see §2).

### 1.5 AgentJev (malevrigns/agent-jev) — small-agent decision model + loopback service
- **What it is:** **Model + service/runtime + client + agent hook.** AgentJev-0.6B: Qwen3-0.6B backbone with
  the LM head removed and a permutation-equivariant candidate head; served as a loopback HTTP service with a
  stdlib-only Python client and a Claude Code `PreToolUse` gate hook.
- **Maintainer:** malevrigns (single named author; citation `@misc{agentjev2026, author={malevrigns}}`).
- **Pinned revisions:** GitHub `main` @ `fbe1bc97c76873d08f0820adf0dead55e95d5fc6`, accessed 2026-12-16
  (repo created 2026-09-21; 47 commits; 378 stars; 42 forks; **2 releases / 2 tags**).
  **Weights pinned:** HF `aimeigaoshou/agent-jev` revision `7d433994fbde17a3f0993c2f2b02fe8ca1370db1`
  (OBSERVED IN SOURCE — `fetch_v1_weights.py` pins revision, size and SHA-256 of all 7 release files;
  343 BF16 tensors, 1,196,881,242 bytes, 598,418,689 params). Evaluation dataset revision
  `ea9306458d6e9563628369a3d1e72e362fb381d2` (Typed Decisions, OBSERVED IN SOURCE).
- **Artifacts (OBSERVED IN SOURCE):** `agentjev/` (backbone, head, loss, training), `jev_service/`
  (loopback server, contract, prefix runtime, workbench), `agentjev_client.py`, `agentjev_hook.py`,
  `typed_decisions/` (protocol + comparison.json), `coding_gates/` (2,100 recorded real test-runner runs +
  1,800 summaries, splits, candidate fine-tune), `tests/`, live-demo scripts (`run_practical_test.py`,
  `test_coding_scenarios.py`, `test_game_suite.py` — explicitly "demonstrations against a live server, not
  an offline unit suite").
- **Maturity signals:** Hash-pinned weight fetch; held-out discipline documented in-repo (checkpoint and
  per-primitive temperatures selected on dev/calibration splits before the test split was opened); honest
  failure disclosure (README publishes a credential-exfiltration prompt the hook mis-rates as safe).

### 1.6 Discovery scan — vetted additions

Source: `andyrewlee/awesome-system-one` @ `2fc14b62b618bf42f0fca4a53abdde589c03a52b` (CC0-1.0 list,
136 commits, accessed 2026-12-16) and `github.com/topics/jev-model` (193 repos, accessed 2026-12-16).
The awesome list alone names 100+ decision models; the field is a Cambrian explosion of mostly
single-author fine-tunes. Only entries that (a) appear as comparators in ≥1 primary source above or
(b) are architecturally distinct are registered here; the rest are NOT EXAMINED individually.

| Project | What it is | Evidence | Relevance |
|---|---|---|---|
| **Laya** | Multilingual non-autoregressive typed-decision engine (choice/score/noul, 100+ languages); ModernBERT-based checkpoints ("Typed Decisions", "English") | Comparator in jevos, AnyJev-adjacent and AgentJev primary sources; AgentJev: Laya context ceiling 1,024 tokens, per-candidate full forward passes (no causal prefix seam) | Direct competitor class; AgentJev's 79.25% vs Laya 77.00% on Typed Decisions test is the cleanest head-to-head in the corpus |
| **Kev** | LoRA + pointer readout, 0.8B–27B, "calibrated drop-in for TypeSafe `/v1/systemone`", also on OpenRouter | NeoHorse card comparison table (Kev-4B AVG 74.25) | Proves third parties already ship systemone-compatible serving — compat surface is a contested, occupied space |
| **Open-Jev / Open-Jev-9B** | Open-weight decision model in NeoHorse's comparison (JevBench 77.13, best in table) | NeoHorse card (VENDOR CLAIM for its scores) | Strongest open text-decision scorer in the comparison set; repo/weights NOT EXAMINED in this pass |
| **Microsoft-Decision-1** | Referenced as a Jev-class target by jevos ("alternative to Jev and Microsoft-Decision-1") | jevos README only | Existence signal only; NOT EXAMINED |
| **Decision Index** | External decision-model leaderboard/benchmark (editions 0.3, 0.4.1; HF-hosted; private splits run by the board's maintainers) | AnyJev README + committed result JSONs | The de-facto neutral arena; HugrGate should target it for HG-H192 rather than vendor benches |
| **NVIDIA NeMo Guardrails** | **Framework** — programmable policy/guardrail library for LLM/agent apps (not a decision model) | GitHub `NVIDIA-NeMo/Guardrails`, default branch `develop` @ `6817d5319ff8011c437faa33176ee99c7b962513`, accessed 2026-12-16; 3,976 commits; 35 releases; created 2023-04-18 | The mature adjacent pattern for HugrGate's policy/authorization plane: check mode vs proxy mode, tool-call/tool-result rails, CEL + regex deterministic rules composed with model-backed checks, `POST /v1/checks`, hooks server for coding agents |
| **Open Policy Agent (OPA)** | **Framework** — general-purpose deterministic policy engine (Rego), CNCF graduated | Search-result capture of `open-policy-agent/opa` README, accessed 2026-12-16 (repo HEAD not pinned in this pass — NOT EXAMINED at commit level) | The deterministic pole of "deterministic where possible": policy-as-code, decision logs, bundle distribution. HugrGate's `policy.py` plane should be benchmarked against OPA's separation of decision vs enforcement |

---

## 2. Feature evidence matrix (HG-H012, HG-H016–H019)

HugrGate mapping cites modules actually present in the pinned tree (`hugrgate/` at 4cfb31a):
`core.py spec.py result.py contracts/ policy.py ladder.py calibration/{temperature,platt,isotonic,conformal,risk_coverage,selective,metrics,…}.py
ensemble/ backends/{llm,nli,logreg,forest,boosting,embedding,rules}.py runtimes/{gguf,llama_cpp,onnx,openvino,mlx,vllm,transformers_rt,ollama,…}.py
agents/{escalation,human_review,disagreement,…}.py server.py decision_server.py client.py sdk.py compat.py negotiate.py protocol.py sdks/{c,go,rust,typescript,mojo}`.
**Key negative finding (OBSERVED IN SOURCE): `grep -ri 'systemone|jev'` over `hugrgate/` returns no files —
HugrGate today has zero Jev/systemone compatibility surface; `compat.py` is internal schema migration only
(consistent with roadmap §2).**

| # | Project | Feature / capability | Source + revision | Evidence class | HugrGate mapping | Priority |
|---|---|---|---|---|---|---|
| F1 | TypeSafe Jev | Typed primitives Choice / Score / Noul returning typed value + probabilities + confidence (Choice/Score); Noul returns scalar 0–1 | docs.typesafe.ai home (upd. 2026-11-12) + /api (upd. 2026-10-27) | DOCUMENTED | Partial — canonical typed contracts exist (`core.py`, `spec.py`, `result.py`, `contracts/`); the Jev-shaped question taxonomy does not | **P0** — this taxonomy is the market's lingua franca; every competitor implements it |
| F2 | TypeSafe Jev | **Box** primitive: image grounding, returns `box{top,bottom,left,right}` + confidence; images via `assets` (base64 or multipart), gated by header `TypeSafe-Danger-Zone-Images: true` | docs.typesafe.ai /api @ 2026-10-27; SDK usage (upd. 2026-11-23) says images "only dreamer-ready" as of 2026-11-14 | DOCUMENTED (opt-in/beta semantics) | Absent — no vision/box decision type in core contracts | P1 — only Jev + NeoHorse-Jev do multimodal decisions; Box is Jev's differentiator |
| F3 | TypeSafe Jev | One request, many questions, evaluated in parallel/in isolation against one state; answers keyed by caller-chosen question names; response carries `model` + `usage{input_tokens,output_tokens}` | docs.typesafe.ai /api @ 2026-10-27 | DOCUMENTED | Partial — `decision_server.py`/`server.py` serve decisions; multi-question single-state batching with named answers NOT EXAMINED in HugrGate | **P0** — the core request shape every adapter must translate |
| F4 | TypeSafe Jev | Long-context opt-in header `TypeSafe-Danger-Zone-Long-Context: true` (secondary reporting: 64k→262k) | Header itself: docs /api @ 2026-10-27 (DOCUMENTED); numeric limits: secondary sources only | DOCUMENTED (header) / limits NOT EXAMINED from primary | Absent | P2 — opt-in degraded-mode pattern is worth copying natively |
| F5 | TypeSafe Jev | SDK behavior: `TYPESAFE_API_KEY/BASE_URL/DEFAULT_MODEL/LOG_LEVEL` env config; key validation before any request; `RetryPolicy` per-client/per-call; invalid keys raise `TypeSafeError` at client construction; base-URL override requires the alternative API to follow TypeSafe's OpenAPI spec (gateways: OpenRouter, Vercel, Pydantic AI) | docs.typesafe.ai/sdk/python/usage/basic (upd. 2026-11-23) | DOCUMENTED | Partial — `sdk.py`, `client.py`, `negotiate.py` exist; gateway-interop posture absent | P1 — HG-H015 migration surface: consumers expect exactly these env/retry semantics |
| F6 | TypeSafe Jev | Pricing: "$42 per billion input tokens" on the vendor homepage; output tokens "currently free of charge" (API ref) | typesafe.ai homepage + docs /api, accessed 2026-12-16 | VENDOR CLAIM (price is vendor-set fact, but no primary pricing page was fetched; per-token figures from secondary sources are NOT used) | n/a | P2 — sets the cost bar Viking/local inference must beat on total cost, not token price |
| F7 | TypeSafe Jev | RLCD training ("Reinforcement Learning for Calibrated Decisions"), "System One" architecture/sampler claims; "193.6x faster, 444.6x cheaper" | typesafe.ai homepage | VENDOR CLAIM | Partial — HugrGate `calibration/` is post-hoc (temperature/Platt/isotonic/conformal), no RL-calibrated native model evidence | P1 — calibration *by training* vs *post-hoc* is the deepest methodological gap (see AnyJev/AgentJev) |
| F8 | jevos | Single C++ binary, CPU-only, no Python; OpenVINO INT8 model; `jev serve` / `jev decide request.json`; `GET /health` returns readiness + **SHA-256 of model files** | github.com/feder-cr/jev @ 2383312 | OBSERVED IN SOURCE (README + tree) | Partial — HugrGate has `runtimes/openvino.py`, `runtimes/gguf.py`; no single-binary CPU distribution, no health-endpoint model-hash attestation | **P0** — proves the whole Jev surface runs in ~1 GB RAM on a laptop CPU; HugrGate's edge story must match |
| F9 | jevos | Wire-compatible `POST /v1/systemone` subset: `noul` full, `choice` full, `score` "early"; response `{model, answers, usage{input_tokens, output_tokens:0}}`; optional `JEV_API_KEY` Bearer auth on all but `/health`; `--threads/--host/--port(8017)/--model-dir` | jevos README @ 2383312 | OBSERVED IN SOURCE | Absent (see negative finding) | **P0** — the reference open implementation of the compat edge HG-H081+ must build |
| F10 | jevos | Latency 28–130 ms / benchmark chart (jevos-v5 30/132 ms vs Jev 311/314 ms short/long; accuracy across 7 policy tasks, jevos 0.36–0.92 vs Jev 0.59–1.00) on Intel Core Ultra 7 255H, median-of-10/40; checkpoint *selected on* the same 7 sets (disclosed in README) | jevos README @ 2383312 | VENDOR CLAIM (self-run, method disclosed; selection-bias caveat disclosed by the project itself) | Absent — no matched-hardware HugrGate numbers in tree | P1 — HG-H192 must reproduce this protocol, incl. the disclosure norm |
| F11 | jevos | GGUF export for llama.cpp alongside OpenVINO; 8,192-token context; ~1 GB RAM (1.4 GB with text cache full) | jevos README @ 2383312 | OBSERVED IN SOURCE (formats) / VENDOR CLAIM (memory) | Partial — `runtimes/gguf.py`, `runtimes/llama_cpp.py` exist | P1 |
| F12 | AnyJev | **L0 logit readout**: read decision from next-token label distribution over all K cyclic rotations of the options; average out position bias; divide out a label prior estimated *without labels*. Raw→L0 on Qwen3-8B/BANKING77-20 (300 items, committed JSON): order-flip 0.230→0.073, accuracy 0.747→0.803, ECE 0.240→0.184, auto-decidable @≤5% risk 7.7%→46.3% | AnyJev README @ 35311c5 + `bench/results_v01/2026-09-22/Qwen__Qwen3-8B.json` | OBSERVED IN SOURCE (method + committed result artifacts; numbers are the project's own runs) | **Absent** — HugrGate `backends/llm.py`/`backends/nli.py` exist but no rotation-averaged, prior-divided logit readout, and no order-flip metric anywhere | **P0** — cheapest large win available: training-free, label-free, applies to Viking LLM and every LLM backend HugrGate already wraps |
| F13 | AnyJev | **Rotation budget**: adaptive number of rotations; stopping threshold calibrated against the model's own full-cycle answer (no labels); certified 1% disagreement at 7.2 vs 18 rotations; 2.2× decisions/s (vLLM), 2.3–2.7× (transformers), accuracy unchanged | AnyJev README + `docs/rotation_budget.md` @ 35311c5 | OBSERVED IN SOURCE (docs) / VENDOR CLAIM (speedups) | Absent | P1 — pairs with HugrGate `autotune/` + `calibration/selective.py` |
| F14 | AnyJev | **Decision levels as a contract**: every `Decision` carries its `level`; `require="L0"` lets downstream code refuse weaker readouts (`raw` < `L0` < Tacit tiers) | AnyJev README @ 35311c5 | OBSERVED IN SOURCE | Partial — HugrGate `result.py`/`provenance.py` carry provenance, but no *method-strength* level a consumer can require | **P0** — directly strengthens HugrGate's canonical-result invariants (roadmap §3) |
| F15 | AnyJev | **Tacit self-distillation**: model trained (self-distillation, no human labels, no teacher model) to emit in one prefill what it reaches by reasoning; sizes 1.7B–9B from Qwen3/Qwen3.5 bases; Tacitus 31B from `google/gemma-4-31B-it` | AnyJev README @ 35311c5 | OBSERVED IN SOURCE (method + bases) / VENDOR CLAIM (scores) | Absent — Viking LLM training provenance NOT EXAMINED (roadmap HG-H007) | P1 — a concrete, license-clean recipe for a native Viking decision model |
| F16 | AnyJev | **Adaptive escalation with a hard cap**: low-confidence (top-2 logprob gap < `tau=0.5`) decisions re-answered with reasoning; ≤`max_cot_share=0.2` of last `cot_window=1000` may escalate; escalation always reported (`route="cot"`, first pass kept, `tacit.stats`) | AnyJev README @ 35311c5 | OBSERVED IN SOURCE | Partial — HugrGate `agents/escalation.py`, `ladder.py`, `adaptive/` exist; a *budgeted, capped, audited* escalation share is not evidenced | **P0** — the cap+reporting discipline is exactly HugrGate's "no invisible transfer of authority" principle, implemented |
| F17 | AnyJev | Serving tiers: in-process transformers / in-process vLLM / stock `vllm serve` client (tokenizer only) / HTTP gateway `python -m anyjev.serve` with `POST /v1/decide` (single or `{"items":[…]}`), `GET /v1/stats`; gateway binds 127.0.0.1, **no auth of its own** (disclosed) | AnyJev README @ 35311c5 | OBSERVED IN SOURCE | Partial — HugrGate `server.py`/`decision_server.py` + `runtimes/vllm.py` cover tiers; shared-cap multi-client gateway pattern absent | P1 |
| F18 | AnyJev | External validation: training-free L0 on unchanged Gemma-4-31B — Decision Index 0.3 Full 60.22, 5th/149 (2026-10-12); Tacitus 31B — Index 0.4.1 Full 66.47, tied 3rd (2026-10-21); private splits + latency run by the board's maintainers | AnyJev README + committed `bench/results_decision_index/…` JSONs @ 35311c5 | OBSERVED IN SOURCE (artifacts) — strongest evidence class any competitor offers short of our own reproduction | Absent — HugrGate/Viking appear on no external decision leaderboard | **P0** for HG-H192 credibility: enter the Index instead of only self-benchmarking |
| F19 | NeoHorse-Jev | Prefill-only Choice/Noul/Score via **separate decision head** over a unified multimodal backbone; bundle = backbone + tokenizer + `pointer_head.safetensors` + `model_manifest.json` (provenance) + bundled runtime wheel | HF card TokenRhythm/NeoHorse-Jev-4B (crawl 2026-11-23) + repo @ c494069 | OBSERVED IN SOURCE (card's bundle manifest) | Partial — HugrGate `models.py`/`loaders.py` have no separate-head decision bundle format or composition manifest | P1 — the manifest-as-provenance pattern is worth adopting for Viking |
| F20 | NeoHorse-Jev | **Vision decisions**: single image + text, all three types (image requests: one image, one question per request); Image-NLI 60.65% / 8,000 examples (vLLM), native 60.66% | HF card, results upd. 2026-09-24 | VENDOR CLAIM (self-run; honestly notes no comparator results exist) | Absent — no vision decision path in HugrGate core | P1 — with F2 (Jev Box), multimodal decision is a real frontier, not vapor |
| F21 | NeoHorse-Jev | **Game/environment decision interfaces**: Doom (text-state and image), Flappy, Tetris, Snake, Mahjong, bomb arena, autonomous driving, real + simulated Minecraft (success rates, 10 episodes, ≤60 steps; corrected action-cancellation/pathfinding handling disclosed) | HF card + repo README @ c494069 | VENDOR CLAIM (self-run, small-n episodes; card itself warns 5-episode outcomes "should not be read as a precise ranking") | Absent — HugrGate `agents/simulator.py` exists but no environment-decision benchmark harness | P2 — valuable as HG-H191 corpus diversity, not as a product feature |
| F22 | NeoHorse-Jev | `/v1/systemone`-shaped native HTTP service (127.0.0.1 default; Bearer via `NEOHORSE_API_KEY` + TLS gateway for external), vLLM 0.28.0 / SGLang 0.5.17 adapters, Python `DecisionEngine`/`VisionDecisionEngine`; Score levels indexed from 0, expected value fractional | HF card deployment section | OBSERVED IN SOURCE (card documents the interface) | Absent (compat) / Partial (runtimes exist) | P1 — note the score-indexing divergence (from 0) vs Jev docs example (Score rubric 0–2 in Quick Start; AnyJev defaults from 1 with `first_level=0` option) — **indexing is a real interop trap for HG-H015** |
| F23 | NeoHorse-1 | Routing harness for agentic post-training: assign tasks to heterogeneous model pool, record trajectories/outcomes, estimate capability demand, feed capability-level feedback into next training mixture (RSI loop prototype) | Repo README @ c494069 | DOCUMENTED (project's own description) / VENDOR CLAIM (effectiveness) | Partial — HugrGate `routing/`, `agents/dispatch.py`, `autotune/` route at inference; no trajectory→training-mixture feedback loop | P2 |
| F24 | AgentJev | **Permutation-equivariant candidate head** on Qwen3-0.6B (LM head removed): each candidate read at its last token; option order cannot smuggle a ranking; full distribution per question; zero decoded tokens | agent-jev README @ fbe1bc9 + HF card aimeigaoshou/agent-jev | OBSERVED IN SOURCE | Absent — no candidate-head backend in `backends/` | **P0** — architecturally the cleanest small-model design in the field; 0.6B class matches Viking's "mini decision model" slot |
| F25 | AgentJev | **Shared-prefix tree encoding**: one state encoded once for all questions/candidates via a token trie, ancestor-only attention, path-depth positions; serving P50 278.01→43.89 ms, backbone tokens/case 4,074→443, accuracy/Brier unchanged, 1,998/2,000 argmaxes identical (RTX 5060, project's own bench) | agent-jev README @ fbe1bc9 | OBSERVED IN SOURCE (method + disclosed protocol) / VENDOR CLAIM (timings) | Absent — HugrGate `cache.py`, `zerocopy.py`, `ensemble/batch.py` do not do cross-question prefix sharing | **P0** — 6–7× on the exact workload shape (many questions, one state) HugrGate serves |
| F26 | AgentJev | Typed Decisions evaluation discipline: 400 cases / 2,000 questions, teacher-distribution targets; per-primitive temperature calibration fit only on held-out calibration split; reports Top-1, soft-CE, Brier, ECE, Score-MAE + case-level bootstrap CIs; AgentJev 79.25% vs Laya 77.00% vs Jev 1.13.0 (zero-shot) 72.7% | agent-jev README + `typed_decisions/comparison.json` @ fbe1bc9 | OBSERVED IN SOURCE | Partial — HugrGate `calibration/metrics.py`, `evlab/` exist; bootstrap-CI + soft-CE reporting discipline not evidenced | P1 — adopt the reporting template wholesale for HG-H192 |
| F27 | AgentJev | **Coding gates**: 2,100 real runs (pytest/unittest/jest/mocha/vitest/node --test) with planted outcomes + 1,800 one-line summaries; v1 called 123/348 failing cases green → candidate fine-tune 0/348 (with disclosed regressions: 7/198 unseen-runner false-greens, weaker on terse wordings) | agent-jev README + `coding_gates/` @ fbe1bc9 | OBSERVED IN SOURCE | Absent — no code-judgment corpus in HugrGate | P1 — the single most RuneForgeAI-relevant corpus pattern (gate on real test output) |
| F28 | AgentJev | Loopback agent gate: `POST /api/evaluate`, `api_version: "agentjev.decision.v1"`, batch ≤32 states / 128 questions / 1,024 candidate paths / 1 MB body; over-length (>2,048 tok) **refused, never truncated**; Claude Code PreToolUse hook that can deny/ask but **never returns allow** (cannot bypass native permissions); fail-open to normal permission flow if server is down (disclosed) | agent-jev README @ fbe1bc9 | OBSERVED IN SOURCE | Partial — HugrGate `reflex_api.py`, `agents/*` exist; a versioned decision-API + non-authority-granting hook pattern is not present | **P0** — this is roadmap §3's "HugrGate judges; an authorized external consumer executes" as shipped code |
| F29 | AgentJev | Hash-pinned weight distribution: fetch script pins HF revision + size + SHA-256 for all 7 files, verifies BF16 tensor count from header; `/health` + `/api/info` return checkpoint + its SHA-256 | agent-jev README @ fbe1bc9 | OBSERVED IN SOURCE | Partial — HugrGate `judgment_ledger.py`/`provenance.py`; model-hash attestation at health time absent | P1 — combine with F8 (jevos does the same): hash-attesting health is becoming the field's norm |
| F30 | NeMo Guardrails | Rail architecture: input/dialog/retrieval/execution/output + tool-call/tool-result rails; check mode (`check_async()`, `POST /v1/checks`) vs proxy mode (`POST /v1/chat/completions`); deterministic CEL/regex rules composed with model-backed checks; policy in config files (Colang/YAML) | NVIDIA-NeMo/Guardrails README @ 6817d53 | OBSERVED IN SOURCE | Partial — HugrGate `policy.py` + `security/` are internal; no rail-typed external check API | P1 — reference architecture for HG-H051–H060 trust plane |
| F31 | OPA | Deterministic policy decision point decoupled from enforcement: Rego policies + JSON input → JSON decision; decision logs; bundle distribution; embed as library / sidecar / service | open-policy-agent/opa README (search capture, 2026-12-16) | DOCUMENTED (project README) | Partial — HugrGate `policy.py`, `ladder.py` | P2 — validates HugrGate's deterministic-first pole; no action needed beyond design comparison |

---

## 3. License & weight register (HG-H013)

Disposition key: **REUSE WITH ATTRIBUTION** (permissive, notices preserved) · **INDEPENDENT
IMPLEMENTATION ONLY** (ideas/methods may be re-implemented; no copying beyond license terms) ·
**REFERENCE ONLY** (study/compare; do not reuse artifacts) · **BLOCKED-UNCLEAR** (provenance/license not
established → blocked from distribution per HG-H013).

| Asset | Code license | Weights license | Data license | Trademark / notice notes | Disposition for HugrGate |
|---|---|---|---|---|---|
| TypeSafe Jev (service + SDKs) | No code published. SDK licenses: **NOT EXAMINED** (SDK package license files not fetched) | Closed; no weights | n/a | "Jev", "System One", "TypeSafe" are the vendor's product names; AnyJev's "Not affiliated with TypeSafe AI or Jev" disclaimer is the field's norm — HugrGate must likewise never imply affiliation/endorsement | **REFERENCE ONLY** — public docs may ground an independent spec (§4); no artifact reuse exists to license |
| jevos — code | **MIT** (GitHub license detection + `LICENSE` in tree) | — | — | `THIRD_PARTY_NOTICES.md` present — third-party components carry their own notices; preserve them | **REUSE WITH ATTRIBUTION** (MIT + third-party notices) |
| jevos — weights (`jevos-v5`, HF `feder-cr/jev`, OpenVINO INT8 + GGUF) | — | **NOT EXAMINED** — HF card fetch failed (HTTP 429) in this pass; repo README does not state a separate weights license, and MIT on code does **not** automatically cover weights (roadmap §1) | Training data: **NOT EXAMINED** (README discloses the 7 benchmark sets were used for checkpoint *selection*; training data not described in fetched text) | — | **BLOCKED-UNCLEAR** for the weights until the HF card license field is read; code reuse unaffected |
| AnyJev — code | **Apache-2.0** (`LICENSE`, badge, README) | — | — | Apache NOTICE/attribution duties apply; `CREDITS.md` + `THIRD_PARTY.md` maintained by upstream | **REUSE WITH ATTRIBUTION** |
| AnyJev — Tacit weights (1.7B–9B) + Tacitus 31B | — | README states: "The Tacit models carry their base models' Apache-2.0 license" (bases: Qwen3/Qwen3.5 family, `google/gemma-4-31B-it` for Tacitus). Per-model HF card license fields: **NOT EXAMINED** individually | Self-distillation: "No human labels and no other model are involved" (project statement). Benchmark datasets "keep their own licenses, see THIRD_PARTY.md" | Base-model Apache-2.0 terms flow through; Gemma-base terms should be re-verified on the Tacitus card before any distribution | **REUSE WITH ATTRIBUTION** for Tacit (subject to per-card verification); Tacitus: **BLOCKED-UNCLEAR** until its HF card is read |
| AnyJev — Decision Index / JevBench / bev-decision data | — | — | Datasets keep their own licenses per `THIRD_PARTY.md` (not itemized in this pass) | Private Index splits are the board's, not redistributable | **REFERENCE ONLY** for data; competing on the Index is use, not reuse |
| NeoHorse — code (`jev/`, runtimes, adapters) | **Apache-2.0** (repo `LICENSE` + badge) | — | — | "NeoHorse" is TokenRhythm's mark; repo carries no NOTICE file in the fetched root listing | **REUSE WITH ATTRIBUTION** |
| NeoHorse-Jev-4B — weights | — | **Apache-2.0** — HF card "Model details" table: `License: Apache-2.0`; repo News: NeoHorse-1 released "under the Apache 2.0 license" | Training data provenance: card ships `model_manifest.json` (composition/provenance) — its contents **NOT EXAMINED** in this pass | Provenance chain: Qwen3.5-4B → NeoHorse-1-4B → NeoHorse-Jev-4B; Qwen's own license terms for the root base should be confirmed at adoption time (chain-of-license check) | **REUSE WITH ATTRIBUTION**, conditional on (a) reading `model_manifest.json`, (b) confirming root-base (Qwen3.5) terms |
| NeoHorse-1 GGUF / MLX builds | — | Stated as released alongside the Apache-2.0 checkpoints (repo News, 2026-09-08); per-repo HF license fields NOT EXAMINED | — | — | **REFERENCE ONLY** until per-repo fields are checked (not needed for the Jev track) |
| AgentJev — code | **Apache-2.0** (`LICENSE`, citation block) | — | — | Single-author project; no NOTICE in fetched listing | **REUSE WITH ATTRIBUTION** |
| AgentJev — weights (HF `aimeigaoshou/agent-jev`) | — | **Apache-2.0** — HF card citation block: `license = {Apache-2.0}`; card describes the coding-completion checkpoint (FP32 file on the card vs BF16 pinned v1 in the repo — two distinct artifacts, both Apache-2.0 per their sources). Base: Qwen3-0.6B / Qwen3-0.6B-Base (Apache-2.0 family) | Typed Decisions dataset: targets are **teacher distributions incl. synthetic cases** (README disclosure); dataset revision pinned (`ea9306…`); the dataset's own license: **NOT EXAMINED** (hosted separately on HF). Coding-gates corpus: project's own recorded runs, in-repo | Teacher-distribution provenance is the one soft spot: the teacher that produced the target distributions is not named in the fetched text | Code + weights: **REUSE WITH ATTRIBUTION**. Typed Decisions **data: BLOCKED-UNCLEAR** until its dataset card license is read |
| Laya checkpoints | NOT EXAMINED (no primary repo fetched) | NOT EXAMINED | NOT EXAMINED | — | **REFERENCE ONLY** (benchmark comparator) |
| Kev / Open-Jev-9B | NOT EXAMINED | NOT EXAMINED | NOT EXAMINED | Kev advertises systemone drop-in compatibility — its compat claims are its own | **REFERENCE ONLY** |
| NeMo Guardrails | **Apache-2.0** (README states it; repo root carries `LICENSE-Apache-2.0.txt` + `LICENSE.md`; GitHub detection shows NOASSERTION because of the multi-license layout — the project's own text governs) | n/a (framework; optional guard models carry their own licenses) | n/a | NVIDIA marks; `LICENCES-3rd-party` file present | **REUSE WITH ATTRIBUTION** (as a design reference or dependency, with third-party notices) |
| OPA | **Apache-2.0** (search-captured repo metadata) | n/a | n/a | CNCF graduated project governance | **REUSE WITH ATTRIBUTION** (design reference) |
| awesome-system-one (list itself) | **CC0-1.0** | — | — | — | **REUSE** freely as a discovery index (facts, not endorsements) |

**License red flags (summary):**
1. **jevos weights license is unverified** — the most reusable runtime in the field ships weights whose
   license this pass could not read (HF 429). Do not distribute jevos weights with HugrGate until the
   `feder-cr/jev` card license field is confirmed.
2. **AgentJev's Typed Decisions data** rests on unnamed-teacher distributions; code/weights are clean
   Apache-2.0, the *data* is not yet cleared.
3. **Chain-of-license on fine-tunes** (NeoHorse-Jev ← NeoHorse-1 ← Qwen3.5; Tacitus ← Gemma-4-31B-it):
   the headline Apache-2.0 is upstream's assertion; HugrGate's register should record the root base's terms
   before shipping any of these as a bundled backend.
4. **Jev trademark posture:** "Jev"/"System One" compatibility claims by third parties (Kev, jevos,
   decider, jiwo…) are unlicensed uses tolerated so far, not granted rights. HugrGate wording must follow
   the roadmap §1 rule: no misrepresented affiliation or compatibility.

---

## 4. Jev public-interface notes for HG-H014 / HG-H015

Everything below is from TypeSafe's **public** documentation (docs.typesafe.ai), fetched 2026-12-16.
This is the lawful public record; nothing here came from service interrogation, leaked material, or
proprietary outputs.

### 4.1 What is publicly documented (DOCUMENTED)
- **Endpoint:** `POST https://api.typesafe.ai/v1/systemone`, Bearer auth; an OpenAPI spec is published
  (SDK docs: alternative base URLs must "follow the TypeSafe OpenAPI spec" at api.typesafe.ai).
  Model enumeration: `GET /v1/models`. Default model alias `jev-latest` (env `TYPESAFE_DEFAULT_MODEL`).
- **Request:** `{model, state, questions{<caller-name>: {type, instructions, criteria?}}, assets?}`.
  `state` is string | object | array. Question types: `noul` (criteria `{true, false}`), `choice`,
  `score`, `box`. Answers return under the same caller-chosen names; response = `{model, answers, usage}`.
- **Answer shapes:** Choice → `choice, probabilities, confidence`; Score → `score, probabilities,
  confidence`; Noul → `noul` (0–1 only, no confidence field documented); Box → `box{top,bottom,left,right},
  confidence`. Usage: `input_tokens` (billable), `output_tokens` ("currently free of charge").
- **Semantics:** questions in one request are evaluated in parallel and in isolation against the same
  state; vendor guidance is to decompose compound judgments into atomic questions and compose in code.
  Confidence is documented as the architectural signal for act-vs-escalate thresholds.
- **Opt-in headers:** `TypeSafe-Danger-Zone-Long-Context: true`; `TypeSafe-Danger-Zone-Images: true`
  (images otherwise unavailable; SDK docs call image support "dreamer-ready" as of 2026-11-14 — i.e.
  publicly documented as not-yet-stable).
- **SDK contracts:** Python + JS/TS SDKs; env vars `TYPESAFE_API_KEY` (required), `TYPESAFE_BASE_URL`
  (default `https://api.typesafe.ai`), `TYPESAFE_DEFAULT_MODEL`, `TYPESAFE_LOG_LEVEL`; API-key hygiene
  rules (whitespace stripping, rejection of empty/internal-whitespace/control/non-ASCII keys, no env
  fallback for an explicitly empty key); invalid keys raise `TypeSafeError` at client construction;
  configurable `RetryPolicy` per client or per call; typed response models may subclass
  `SystemOneResponse` or be fully custom; assets via automatic or named references, sent
  `multipart/form-data` when present.
- **Field-ecosystem corroboration (open implementations of the same wire shape, OBSERVED IN SOURCE):**
  jevos (`/v1/systemone`, port 8017, `usage.output_tokens: 0`), NeoHorse-Jev native service
  (`/v1/systemone`, port 8080), Kev and others advertise the same endpoint shape — the *de facto*
  interop surface is the request/response JSON, not the SDK.

### 4.2 What is NOT publicly evidenced in this pass (NOT EXAMINED from primary sources)
- Exact current model version list and per-version capability/limit tables (the vendor "Models" page was
  not fetched; version names `jev-1.13.0`/`jev-1.14.0`, 64k/32k token limits, 255-option Choice cap,
  2–10 Score levels, rate limits and the $0.042/Mtok figure circulating in secondary write-ups were
  **not** confirmed against a primary page in this pass — the homepage's "$42 per billion input tokens"
  is the only primary price datum obtained).
- The full HTTP error taxonomy (status codes, error body schema, `retry-after` behavior) — the docs link
  an "Errors and retries" page that was not fetched; only SDK-level behavior (§4.1) is documented here.
- **Terms of Service / acceptable-use / data-retention terms** — no terms page was fetched in this pass.
  Any clause bearing on compatibility, benchmarking, output use, or reverse engineering is therefore
  **NOT EXAMINED**, and no conclusion about it is drawn.
- Whether `confidence` is a calibrated probability, a margin, or another statistic — the Confidence page
  was not fetched; competitors treat it divergently (AgentJev exposes `margin` separately), so HugrGate
  must not assume equivalence.

### 4.3 Owner-approved review required before exact compatibility (HG-H014 gate)
Per roadmap §1 and HG-H014's acceptance gate, the following need the recorded legal/licensing review
*before* implementation, even though the interface facts above are public:
1. Shipping an endpoint that accepts Jev-shaped requests under the name/semantics "systemone" —
   trademark and implied-affiliation review (mitigation already proven in-field: jevos/NeoHorse ship the
   path with their own model names and explicit non-affiliation).
2. Any use of Jev **outputs** (e.g. as calibration targets, eval labels, or distillation teachers) —
   not licensed by anything examined here; roadmap §1 prohibits proprietary outputs as training targets.
3. Score-level indexing and `confidence` semantics in the adapter — must be specified from HugrGate's
   canonical contracts with explicit loss reporting (F22 shows real divergence: NeoHorse Score from 0,
   AnyJev from 1 by default), never by probing the live service.
4. Exact error-code mapping — adapters must map to HugrGate's typed errors from the *published* error
   documentation once fetched and reviewed; until then, mark Jev error semantics NOT EXAMINED and ship
   the neutral adapter (roadmap §1 fallback).
5. Pricing/terms change risk: early-access terms are mutable; the compatibility package must pin the
   docs version it was written against (this file pins docs pages by their 2026-10/27–2026-12-13 update
   stamps) and re-verify on change.

### 4.4 Migration requirements sketch (HG-H015, from lawful public sources only)
- **Tier 1 (wire):** a consumer pointing a Jev client at a new base URL (the SDK's own
  `TYPESAFE_BASE_URL` mechanism) needs: `/v1/systemone` request/response fidelity for noul/choice/score,
  caller-named answers, `usage` block. jevos proves this tier is achievable and sufficient for yes/no
  workloads ("code written for Jev's SDK works unchanged for yes/no questions" — jevos README).
- **Tier 2 (semantics):** confidence/margin behavior, score indexing, multi-question isolation,
  long-context and image opt-ins — each needs explicit adapter documentation of divergences.
- **Tier 3 (not migratable by wire):** RLCD-trained calibration quality itself; consumers' thresholds
  tuned on Jev confidences will drift on any substitute model — migration tooling should ship a
  recalibration step (HugrGate `calibration/` is well placed for this).

---

## 5. NOT EXAMINED register (explicit gaps in this pass)
1. TypeSafe: Terms of Service, pricing page, Models page, Confidence page, Errors-and-retries page,
   Box primitive page — none fetched; SDK package license files not read.
2. jevos: release tag names/dates; HF `feder-cr/jev` card (429) incl. weights license; `src/main.cpp`
   option list beyond README summary; wiki contents; training-data provenance.
3. AnyJev: per-model HF cards for Tacit/Tacitus (license fields, revisions); `docs/limitations.md`,
   levels doc, technical report body; `THIRD_PARTY.md` itemization.
4. NeoHorse: HF revision SHA for NeoHorse-Jev-4B; `model_manifest.json` contents; `jev/` source layout
   beyond the card's description; technical report body; ModelScope mirrors.
5. AgentJev: Typed Decisions dataset card license; the teacher behind its target distributions;
   `jev_service/README.md` serving notes; the `coding-gates` HF branch card.
6. Discovery: ~100+ awesome-system-one entries and 193 jev-model topic repos were **not** individually
   vetted; Laya/Kev/Open-Jev/Microsoft-Decision-1 have no primary repo reads in this pass; OPA repo HEAD
   not commit-pinned.
7. No competitor was built, run, or benchmarked in this pass — all performance figures are the projects'
   own reported results (VENDOR CLAIM / committed-artifact class as labeled), pending HG-H016–H019
   reproduction slices.
8. HugrGate mapping is from the module tree + roadmap §2, not from reading every mapped module's code;
   "Partial" mappings should be re-verified at HG-H001–H003 census depth.

*End of deliverable 03 — Recon T3, 2026-12-16.*
