# Recon T4 — Viking LLM Inventory (HG-H007 / Campaign 11 scoping)

Team: T4 — Viking LLM Inventory, Heimdallr's Watch recon for HugrGate
(`hrabanazviking/RuneForgeAI-HugrGate`). RECON ONLY — no code changes, no
commits, no edits in any repo, no restarts, no config changes.
Date: 2026-12-16 (America/Indiana/Indianapolis). Machines: purpleraider
(homelink-775910), purplelongship (homelink-61753c), via `device.invoke
system.run`, read-only commands only. `~/hugrgate-resident` was inspected
read-only and never modified (the one live call in §5 appends to its ledger
by the resident's own normal operation — that is the resident working as
designed, not an edit by this team).

Roadmap grounding (read first, per brief):
`~/hugrgate-recon-wt/HUGRGATE_HEIMDALLR_UNIVERSAL_JUDGMENT_ROADMAP.md`
- HG-H007 (line 75): "Viking inventory: Locate existing model artifacts,
  model card, serving endpoint, quantization, data provenance and
  integration code." Acceptance: "Hashes and rights recorded; reproduce
  existing local decision path or record blocker."
- Roadmap line 33, verbatim: "Viking LLM, reported by Volmarr as the native
  mini decision model used with HugrGate | Preserve existing deployment;
  obtain canonical weights/model card/license and reproduce its actual
  performance before claims. Exact model architecture and training
  provenance not inspected here." — i.e. the roadmap itself flags the
  identity as *reported, not inspected*. This report is that inspection.
- Campaign 11 (lines 252–268), HG-H101–H110: Viking baseline, family
  design (Nano, General, Code, Memory, Vision, Edge, Multilingual),
  independent training corpus, training/eval pipeline, Nano/Edge, Code/
  Memory, General/Multilingual, Vision, registry/deployment, release gate.
  Dependency (line 254): "Requires 01 model inventory, 02 provenance and
  10 research."

---

## 1. Identity determination

**"Viking LLM" is (b) — a renamed/served configuration of a third-party
base model — with a second, distinct usage (c) in the current live
resident. It is NOT (a) a distinct trained/fine-tuned house model, and it
is not (d) wholly non-existent: a concrete artifact exists, but only on
purplelongship and only inside Ollama's blob store.**

Two different things carry the "Viking" decision-model role, at two
different times/places, and they must not be conflated:

### 1a. The artifact named Viking: `gemma4viking4b:latest` / `gemma4viking:latest`

Evidence chain, all on purplelongship:

1. Creation commands, in the user's own shell history
   (`~/.bash_history` on purplelongship, grep `ollama create`):
   ```
   ollama create gemma4viking -f Modelfile
   ollama create gemma4viking4b -f Modelfile
   ```
2. The Modelfile used, still on disk at `/home/volmarr/Modelfile`
   (72 bytes, mtime Aug 14 00:00), verbatim:
   ```
   FROM tripolskypetr/gemma4-uncensored-aggressive
   PARAMETER num_ctx 16000
   ```
   That is the *entire* customization: a rename of one upstream Ollama
   model plus a context-length parameter. No `SYSTEM` prompt layer, no
   adapter/LoRA layer, no training data, no fine-tune directive.
   (The neighbouring `/home/volmarr/Modelfile2`, 64 B, Aug 14 01:01 —
   `FROM igorls/gemma-4-E4B-it-heretic-GGUF` + `num_ctx 32000` — is a
   different model's file; its weights do NOT match the Viking manifests,
   see §2.)
3. Both Viking manifests are byte-equivalent in content: same config
   digest, same model layer, same template, same params (see §2 table).
   `gemma4viking` and `gemma4viking4b` are two names for *one* artifact.
4. The model layer's own provenance field in the Viking manifest says
   `"from":"tripolskypetr/gemma4-uncensored-aggressive:latest"`, and the
   upstream manifest on the same machine
   (`~/.ollama/models/manifests/registry.ollama.ai/tripolskypetr/gemma4-uncensored-aggressive/latest`)
   carries the identical model-layer digest — the weights were not
   modified at all in the rename.
5. Config blob for the artifact: `model_format gguf, model_family gemma4,
   model_type 4.6B, file_type Q2_K`. So the base is a Gemma-4 4.6B-class
   model, Q2_K-quantized GGUF, as repackaged by the third-party Ollama
   account `tripolskypetr` under the name `gemma4-uncensored-aggressive`.
   What that upstream account itself did to Google's Gemma weights
   (the "uncensored" claim) is **NOT EXAMINED** — no model card, README,
   or license file for it exists beside the artifact on either machine
   (searched; §2), and this recon did not fetch upstream pages.

Conclusion for 1a: no house training, fine-tuning, distillation, or even
prompt customization is evidenced. "Viking LLM" as an artifact =
Ollama rename (`ollama create`) of `tripolskypetr/gemma4-uncensored-aggressive`,
`num_ctx 16000`, served via Ollama, used as HugrGate's HG-T2 judge pick.

### 1b. The role in the live resident: played by `gemma4-it:e2b` via FLM (option c)

The currently running HugrGate resident on purpleraider does **not** use
the Viking artifact at all. Its judge is the stock FastFlowLM model
`gemma4-it:e2b` on the XDNA2 NPU (see §4, §5). The HG-NPU benchmark report
explicitly frames this as a *replacement* of the Viking pick:
`campaign/hg_npu_benchmark_report.json` — "gemma4-it:e2b wins on accuracy
(0.9583 / hard 0.9167) and beats the incumbent GPU pick gemma4viking4b
(0.8333 / 0.6667, model median 1016.2 ms) on both axes."

So, precisely: historically "Viking LLM" = (b) the renamed Ollama model;
in the live deployment today, the *decision-model role* it used to fill
is (c) played by `gemma4-it:e2b` via FLM. Anyone reading "the house's
native mini decision model" as a trained house model would be wrong on
the evidence.

### License / provenance summary
- HugrGate repo itself: `LICENSE` file present in repo root (Apache-2.0
  per repo materials, e.g. `Apache2License_RuneForgeAI.jpg`); that covers
  the *code*, not the model weights.
- Viking artifact weights: provenance = Ollama registry account
  `tripolskypetr`, model `gemma4-uncensored-aggressive`; ultimate base =
  Gemma 4 (config blob family `gemma4`). **License for the weights: NOT
  FOUND on either machine** — no license file, model card, or README
  beside the blob, in the manifests, or in the HugrGate repo. Rights are
  therefore **unrecorded/unknown**, which under HG-H013's standard
  ("unclear provenance is blocked from distribution") blocks any
  redistribution of this artifact until resolved. Gemma's upstream terms
  were NOT EXAMINED in this recon.
- Training-data provenance: not applicable / none — no training occurred
  in the rename (Modelfile evidence above). Upstream training data:
  NOT EXAMINED.

---

## 2. Artifact table

### 2a. Viking artifacts (purplelongship only)

| Item | Evidence |
|---|---|
| Ollama manifest `gemma4viking:latest` | `/home/volmarr/.ollama/models/manifests/registry.ollama.ai/library/gemma4viking/latest` (826 B, Aug 14 00:08) |
| Ollama manifest `gemma4viking4b:latest` | `…/library/gemma4viking4b/latest` (826 B, Aug 14 01:02) — identical layer digests to `gemma4viking` |
| Model weights blob (shared by both names + upstream) | `/home/volmarr/.ollama/models/blobs/sha256-c9213a33b16d513482790bb7092243f783a450e35f7deca584a41e0470afdb97`, **3,009,448,896 bytes**, GGUF, Q2_K, family gemma4, type 4.6B. **sha256 COMPUTED and verified 2026-12-16: `c9213a33b16d513482790bb7092243f783a450e35f7deca584a41e0470afdb97`** (matches manifest digest exactly) |
| Config blob | `sha256:eb9e8d860224c41b074411103f4de5bb76e4a76516b57f89f331a0dee8d5fb0c` (189 B): `{"model_format":"gguf","model_family":"gemma4","model_type":"4.6B","file_type":"Q2_K","renderer":"gemma4","parser":"gemma4"}` |
| Params blob | `sha256:7d77aba819e590a7039d4e53452f41423aa418556b18924c3eb2a27ca2ebcd1a` (81 B): `{"num_ctx":16000,"presence_penalty":1.5,"temperature":1,"top_k":20,"top_p":0.95}` |
| Template blob | `sha256:b507b9c2f6ca642bffcd06665ea7c91f235fd32daeefdf875a0f938db05fb315` (13 B): `{{ .Prompt }}` — inherited unchanged from upstream |
| Upstream manifest | `…/manifests/registry.ollama.ai/tripolskypetr/gemma4-uncensored-aggressive/latest` — same model-layer digest `c9213a33…`; its own params blob differs (`sha256:9371364b…`, 65 B), i.e. the Viking params layer is the only layer-level difference besides the name |
| Creation recipe | `/home/volmarr/Modelfile` (72 B): `FROM tripolskypetr/gemma4-uncensored-aggressive` + `PARAMETER num_ctx 16000`; commands in `~/.bash_history` |
| Model card / README / license beside artifact | **NONE FOUND** — no card in the Ollama store, home dir, or HugrGate repo for this model |
| Present on purpleraider? | **NO.** `ollama list` on purpleraider shows 5 models, none Viking; `ollama show gemma4viking4b:latest` → "Error: model 'gemma4viking4b:latest' not found" (same for `gemma4viking:latest`); full-filesystem `find / -iname '*gemma4viking*'` (sudo) returned nothing; `/mnt/vault/models/ollama/manifests/…/library/` contains only `qwen2.5` |
| Currently servable? | **NO — not live anywhere.** On purplelongship, `ollama list` → "Error: could not connect to ollama server" (Ollama not running there at recon time). The artifact exists on disk in the blob store only. This recon did not start Ollama (recon rules: no service starts) |

### 2b. Negative / near-miss results (searched, not Viking)

- `find ~ /mnt/vault -iname '*viking*'` on purpleraider and `find ~` on
  purplelongship: every hit is artwork, docs, icon-theme files
  (`org.viking.Viking.svg` — the unrelated GPS app), `vikingdb.py` in
  langchain site-packages, or Cyber-Viking design documents. **No model
  file, directory, or dataset named Viking exists on either machine**
  outside the Ollama store entries above.
- Repo grep (`grep -ri viking` over the whole recon worktree): the only
  model-relevant hits are the identifier `gemma4viking4b` /
  `gemma4viking` in `hugrgate/model_backend.py`,
  `benchmarks/hg_t2_benchmark.py`, `campaign/hg_t2_benchmark_report.json`,
  `campaign/hg_npu_benchmark_report.json`,
  `campaign/READINESS_PROGRESS.md`, and the generated API inventory
  (`docs/campaign-i/003-public-api-inventory.md`,
  `docs/gauntlet/api-baseline-1.0.json`). There is **no viking-specific
  module** anywhere in the repo. All other hits are cultural/persona
  uses of "Viking".
- HuggingFace caches: purplelongship `~/.cache/huggingface/hub` holds
  voice/whisper models and `models--google--gemma-4-E4B-it` (a base
  Gemma-4 E4B cache — relevant to §6, not a Viking artifact).
  Purpleraider `~/.cache/huggingface/hub` holds only
  `models--Qwen--Qwen2.5-0.5B-Instruct` blobs. No Viking-named HF repo
  in either cache.
- `~/models` purpleraider: only `gufo/`, `gufo-e4b/`, `gufo-speed/`,
  `gufo-vision/` (Ugla/Gufo trees — NOT EXAMINED in depth, out of scope).
  `/mnt/vault/models/gguf/` holds Gemma-4 heretic GGUFs (26B-A4B, E4B,
  E2B) — none named or configured as Viking.

### 2c. The model actually serving today (purpleraider, FLM)

| Item | Evidence |
|---|---|
| FLM model store | `~/.config/flm/models/` — 9 NPU2 model dirs: D3-Lite, Gemma3-1B, Gemma4-E2B-IT, Gemma4-E2B-IT-Heretic, Gemma4-E4B-IT, Gemma4-E4B-IT-Heretic, Phi4-mini-Instruct, Qwen3-0.6B, Qwen3-1.7B (sizes 664 MB–8.5 GB each, `model.q4nx` + tokenizer + config) |
| Live judge weights | `~/.config/flm/models/Gemma4-E2B-IT-NPU2/` (5.6 GB total; `model.q4nx` 4.4 GB, Nov 19) — the stock FLM packaging of `gemma4-it:e2b`. Hash NOT COMPUTED (multi-GB q4nx; size + path recorded per brief's honesty rule) |
| `flm list` (purpleraider) | Downloaded (✅): `d3:lite`, `gemma3:1b`, `gemma4-it:e2b`, `gemma4-it:e4b`, `gemma4e-flash:e2b`, `gemma4e-flash:e4b`, `phi4-mini-it:4b`, `qwen3:0.6b`, `qwen3:1.7b`. No Viking entry exists in the FLM catalogue listing at all |
| Ollama on purpleraider (running, user `ollama`, pid 563197) | `ollama list`: `qwen3.8-27b-heretic-q4` (16 GB), `qwen3.8-27b-heretic` (28 GB), `qwen3.8-40b-heretic` (41 GB), `qwen2.5:7b-instruct-q4_K_M` (4.7 GB), `qwen2.5:0.5b` (397 MB) — digests via `/api/tags`. Not part of the HugrGate resident path |

---

## 3. Measured performance on record (from repo reports, not re-measured)

- HG-T2 benchmark (`campaign/hg_t2_benchmark_report.json`, run against
  live Ollama **on purplelongship** per `campaign/READINESS_PROGRESS.md`
  lines 48–54): `gemma4viking4b:latest` health `model_present: True`
  alongside 7 other models incl. `gemma4viking:latest`; selective
  accuracy **0.8333** (clear 1.0, hard 0.6667) on the frozen 24-case set
  (`benchmarks/hg_t2_cases.py`), model invoked on exactly the 12 hard
  cases, model median latency **1016.2 ms**, cold warmup **25,310.9 ms**.
  It was the HG-T2 **PICK** over `b1olmoe:latest` (0.7083).
- HG-NPU benchmark (`campaign/hg_npu_benchmark_report.json`): same case
  set via FLM; `gemma4-it:e2b` selective accuracy **0.9583** (hard
  0.9167) — beat the Viking pick on accuracy and latency; `d3:lite`
  recorded as latency winner (115.8 ms median) and "the only candidate
  returning native calibrated probabilities". This report is the recorded
  basis for the resident's current judge choice.
- No other evaluation, calibration, or model-card document for the Viking
  artifact exists in the repo (campaign dir listing checked: only the
  HG-T2/HG-NPU reports and READINESS_PROGRESS mention it).

---

## 4. Serving + integration

### Live resident (purpleraider) — read-only process/unit evidence
- Process (ps, 2026-12-16): pid 3503675
  `/usr/bin/python3 /home/volmarr/hugrgate-resident/tools/hugrgate_resident.py --judge-model gemma4-it:e2b --ledger /home/volmarr/hugrgate-resident/ledger.jsonl`
  (running since Nov 20), owning child pid 3503708
  `/usr/bin/flm serve gemma4-it:e2b --host 127.0.0.1 -p 52625`.
- Unit template: `deploy/systemd/hugrgate-resident.service` (recon
  worktree) — systemd *user* unit, `ExecStart=/usr/bin/python3
  %h/hugrgate-resident/tools/hugrgate_resident.py --judge-model
  gemma4-it:e2b --ledger %h/hugrgate-resident/ledger.jsonl`,
  `LimitMEMLOCK=infinity`. (Querying the live user unit from this
  session failed with a session-bus error — `$DBUS_SESSION_BUS_ADDRESS
  and $XDG_RUNTIME_DIR not defined` — so the unit file + live process
  line are the evidence; the process line matches the unit's ExecStart.)
- Endpoints (all loopback, `ss -ltnp`): decision server
  `127.0.0.1:8387` (resident python3), FLM `127.0.0.1:52625`, Ollama
  `127.0.0.1:11434`. A forwarder on the tailnet address port 18387
  (`~/nse-p1/hugrgate_fwd.py`, pid 3792205) also exists — NOT EXAMINED
  beyond its process line.
- `GET http://127.0.0.1:8387/health` → `{"status":"ok","service":
  "hugrgate-decision-server","slice":"HG-T1","judgments":1149,
  "ledger_entries":1156,…}`; `GET /backends` → model-assisted backend
  reports `"model_engine":"flm:gemma4-it:e2b"`, primary `keyword`,
  selective thresholds 0.55 / 0.20, `confidence_calibrated:false`.
- `GET http://127.0.0.1:52625/v1/models` (FLM) → OpenAI-shaped model
  list owned by "FastFlowLM", including `gemma4-it:e2b`.

### Integration code path (repo, recon worktree = resident tree)
- `tools/hugrgate_resident.py` — supervisor: spawns the single
  `flm serve` child, hosts the HG-T1 `DecisionServer` in-process on
  8387, builds the gate via `build_resident_gate()` =
  Uniform + Keyword + `SelectiveModelBackend(model_backend=
  build_flm_backend(model, flm_base_url))`.
- `hugrgate/flm_backend.py` — `FlmEngine` (default model `qwen3:0.6b`,
  default base `http://127.0.0.1:52625`): `generate()` POSTs
  `/v1/chat/completions`; `health()` GETs `/v1/models`;
  `build_flm_backend()` wraps it in `LLMBackend`.
- `hugrgate/model_backend.py` — the Viking-era path: `DEFAULT_MODEL =
  "gemma4viking4b:latest"` (line 68), `DEFAULT_BASE_URL =
  "http://127.0.0.1:11434"`; `OllamaEngine.generate()` POSTs
  `/api/generate` (`think:False`, temperature 0 — the docstring notes
  thinking models otherwise return empty answers, "measured on
  gemma4viking4b, HG-T2 benchmark"); `SelectiveModelBackend` runs rules
  first and escalates only low-confidence/low-margin verdicts to the
  model; model confidence is the fixed `UNCALIBRATED_CONFIDENCE = 0.6`,
  flagged `confidence_calibrated: False`. `build_model_backend()` is
  the Ollama factory. **This is the only code that ever referenced the
  Viking artifact, and its default is now a model that does not exist
  on the resident's machine** — calling it on purpleraider today would
  take the documented rules-fallback path (`model_error` recorded),
  per its own contract. On purplelongship it would additionally need
  Ollama started (not running).
- `hugrgate/decision_server.py` — `judge()` (line 302): body
  `{state, spec, policy?, backend?}` → `gate.decide(…,
  backend_name=body.get("backend"))`; HTTP routes `POST /judge|/decide`,
  `GET /health|/backends|/ledger|/reflexes`.

---

## 5. Live reproduction (one real decision through the running path)

Path used: the already-running resident's own HTTP endpoint — no
service was started, stopped, or reconfigured.

**Attempt 1 (recorded honestly):** `POST http://127.0.0.1:8387/decide`
with key `backend_name:"model-assisted"` → HTTP 200 in 0.009 s but
answered by the **uniform** backend (`"backend":"uniform","model":
"uniform-1.0"`, value `routine`, p=0.333) — the server reads the key
`backend`, not `backend_name` (`decision_server.py:316`), so the
request silently fell back to the default backend. This is a real
usability finding for HG-H007's "reproduce the path": a wrong key
produces a plausible-looking verdict from the wrong backend instead of
an error.

**Attempt 2 (the reproduction):** same endpoint, corrected key
`backend:"model-assisted"`, spec = the frozen HG-T2 categorical spec
(options routine/attention/escalate with the benchmark's option
definitions), state = HG-T2 hard-01 text verbatim
("the database is corrupting records and customers cannot check out,
page someone now", expected: escalate).

- Response: HTTP 200, **wall latency 1.31 s** (server-reported
  `latency_ms 1303.2`).
- Verdict: `"value":"escalate","probability":1.0,"backend":
  "model-assisted","model":"flm:gemma4-it:e2b","route":"model",
  "model_used":true,"rules_value":"routine","rules_probability":
  0.3333,"confidence_calibrated":false` — i.e. rules could not settle
  it, the model was consulted, and the model that actually answered
  was **`gemma4-it:e2b` via FLM on the NPU — not any Viking model**.
- Ledger confirmation: the call is appended as seq **1157** in
  `~/hugrgate-resident/ledger.jsonl` (`model_used:true`,
  `record_hash d1c58bd673d2b016661ababda28f0f0615331c6ea9360a80a49b54ac962bb2a8`),
  verdict digest `bf9c44151234cc603b1d0c5a6e67cb7345a142d3228c22b3886ba4651abc4461`.

**Reproduction of the Viking path specifically: BLOCKED, exact
blockers:** (1) purpleraider: `ollama show gemma4viking4b:latest` →
`Error: model 'gemma4viking4b:latest' not found` — the artifact is not
on the resident's machine; (2) purplelongship, where the artifact does
exist: `ollama list` → `Error: could not connect to ollama server, run
'ollama serve' to start it` — and starting services is outside recon
authority. The historical HG-T2 numbers in §3 are the recorded evidence
that this path once ran live on purplelongship.

---

## 6. Campaign 11 scoping (HG-H102 family variants)

What exists today to build on, per variant — evidence-based only.

**Shared infrastructure that EXISTS:**
- Serving: Ollama (both machines; running only on purpleraider),
  FastFlowLM/`flm serve` on XDNA2 NPU (purpleraider) with 9 downloaded
  NPU models incl. vision+audio-capable Gemma4 E2B/E4B packages
  (`vision_weight.q4nx`, `audio_weight.q4nx` present in the FLM dirs),
  and a decision-model integration pattern already proven twice
  (OllamaEngine + FlmEngine behind `SelectiveModelBackend`/`LLMBackend`).
- Inference-engine work: Ugla/Gufo trees (`~/models/gufo*` on
  purpleraider; extensive Aesir worktrees on purplelongship) — present
  as projects; their fitness as a *training* pipeline was NOT EXAMINED.
- Base models on hand: Gemma-4 family in several forms (FLM NPU
  packages E2B/E4B + heretic variants; GGUFs on the vault incl.
  E2B/E4B/26B heretic; HF cache `google/gemma-4-E4B-it` on
  purplelongship; the Q2_K 4.6B Viking blob itself), Qwen 2.5/3/3.8
  models, Phi-4-mini, Gemma-3 1B, D3-Lite (an FLM decision-oriented
  model with `decision_config.json` + `readout.safetensors` in its FLM
  dir — the closest existing thing to a purpose-built decision head;
  its provenance was NOT EXAMINED).
- Evaluation: one frozen 24-case triage set (`benchmarks/hg_t2_cases.py`)
  and two benchmark reports (HG-T2, HG-NPU) with a stated pick rule.
- A fine-tune artefact precedent on purplelongship:
  `~/models/gguf/gemma4-e4b-heretic-housetuned.Q4_K_M-imatrix.gguf`
  (5.0 GB, Dec 10) and Ollama manifests `gemma4-e4b-heretic`,
  `gemma4-e4b-heretic-64k`, plus `heidhr` in `/usr/share/ollama`
  manifests — evidence that *some* house tuning workflow has produced
  models before (the Heidhr line in house memory). The pipeline,
  data, and recipes behind them were NOT EXAMINED in this recon and
  are not in the HugrGate repo.

**Shared gaps (apply to every variant):**
- **No training corpus exists for judgment models**: no dataset card,
  labeled judgment dataset, or training data directory was found in
  the HugrGate repo or named on either machine (HG-H103 is entirely
  unbuilt). The only labeled data is the 24-case benchmark set — an
  eval set, far too small and already used for model selection
  (contamination if reused for training).
- **No training/eval pipeline in the repo** (HG-H104 unbuilt): no
  finetuning scripts, recipes, seeds, or artifact registration in
  HugrGate; benchmarks are inference-only harnesses.
- **No model registry** (HG-H109 unbuilt): models live as Ollama
  manifests/blobs and FLM dirs with no IDs/hashes/license metadata
  layer — this report's §2 table is, to date, the only hash record
  for the Viking artifact.
- **No model card for any house-named model** (HG-H101/H110 unmet):
  the Viking baseline itself has no card, no license record, and its
  weights' rights are unknown (§1) — HG-H101's "preserve the existing
  Viking LLM" currently means preserving an Ollama blob on one
  machine whose Ollama isn't running.
- **Calibration**: every current path is explicitly uncalibrated
  (`confidence_calibrated:false`; fixed 0.6 confidence on the Ollama
  path) except FLM's `d3:lite` native probabilities (per HG-NPU
  report).

| Variant (HG-H102) | Builds on (exists today) | Entirely missing | Dependency note |
|---|---|---|---|
| **Nano** (H105) | FLM NPU tiny models already downloaded: `qwen3:0.6b` (664 MB), `gemma3:1b` (1.2 GB), `d3:lite` (741 MB, decision-config + readout head); HG-NPU latency/accuracy numbers for all three | Any house-trained tiny model; ARM/CPU (non-NPU) measurements; a corpus to train on | Cheapest variant to prototype: candidates + harness exist; blocked only on H103 corpus + H104 pipeline for a *house* model vs. another rename |
| **General** (H107) | The Viking blob itself (4.6B Q2_K) as the historical baseline + HG-T2 scores; `gemma4-it:e2b/e4b` FLM as current stand-ins | Multidomain labeled judgment data; a defined "general" task spec beyond the 24-case triage set | Baseline is preservable today only by copying the purplelongship blob + manifests; rights unknown (§1) |
| **Code** (H106) | Nothing code-specific in HugrGate; large general models on purpleraider Ollama (Qwen3.8 heretics) exist but are not integrated as judges | Code-judgment dataset (test-log/routing cases), any code-variant artifact, integration | Wholly greenfield within HugrGate; would start from corpus + a base-model choice |
| **Memory** (H106) | Design docs only: `docs/BIFROST_THREE_TIER_MEMORY_DECISIONS_2026-11-19.md`, Verdandi/Yggdrasil integration docs (they describe HugrGate judging memory/relevance events; Verdandi's `HugrGateJudge` HTTP client exists *in Verdandi*, per those docs — NOT EXAMINED in its own repo) | Memory/relevance labeled data; any memory-variant model; a live HG-T4 endpoint proof (the docs themselves say the Verdandi integration "is not proof of a production HG-T4 service") | Depends on Campaign 12/Bifröst work outside HugrGate; no artifact today |
| **Vision** (H108) | FLM Gemma4 E2B/E4B NPU packages already contain vision weights (`vision_weight.q4nx` 322 MB in E2B dir); `minicpm-v` models listed in FLM catalogue (not downloaded); `~/models/gufo-vision` dir exists on purpleraider (contents NOT EXAMINED) | Any visual judgment dataset; any evidence the resident path accepts image input today (the decision server/spec path inspected is text-only) | Hardware+weights exist; the entire judgment-side (spec, ingestion, eval) is missing — aligns with Campaign 12 dependency |
| **Edge** (H105) | Same tiny FLM models as Nano; Ollama Q2_K Viking blob is itself an edge-style artifact (3.0 GB, aggressive quant) | ARM targets evidence (both recon machines are x86; Mimir/Pi was out of this brief's scope — NOT EXAMINED); power/startup measurements; offline import/registry (H109) | Needs a target device survey before any claim; NPU numbers do not transfer to ARM CPU |
| **Multilingual** (H107) | FLM catalogue lists translation/multilingual models (`translategemma:4b`, `hy-mt2-flash:1.8b`, `lfm2-trans:2.6b` — all ⏬ not downloaded); Gemma bases are multilingual by design (upstream claim, NOT EXAMINED) | Per-language labeled judgment data of any kind; any multilingual evaluation; downloaded weights for the translation models | Weakest evidence base of the seven: zero local artifacts downloaded, zero data |

**Biggest family gaps, in order:**
1. **The baseline itself is fragile and unlicensed-on-record**: one
   Ollama blob on one machine, server not running, no card, no license,
   no hash record anywhere until this report. HG-H101 preservation
   (copy blob + both manifests + Modelfile, with the §2 hashes) is the
   urgent first slice.
2. **No corpus, no pipeline** (H103/H104): every variant is currently
   satisfiable only by renaming another upstream model — which is
   exactly how "Viking LLM" came to be. Without H103/H104, Campaign 11
   produces renames, not a family.
3. **The live system has already moved on**: the resident judges with
   stock `gemma4-it:e2b`; `model_backend.py`'s Viking default is a
   dangling reference on the resident machine. Campaign 11 must first
   decide whether "Viking" is (i) the preserved Ollama artifact,
   (ii) the role (whoever judges), or (iii) a future trained line —
   the roadmap text uses it all three ways.

---

## 7. Bugs / findings recorded, not fixed (recon exception)

1. **Dangling default**: `hugrgate/model_backend.py:68`
   `DEFAULT_MODEL="gemma4viking4b:latest"` names a model absent from
   purpleraider's Ollama (verified `ollama show` error) and unservable
   on purplelongship while Ollama is down. Repro: on purpleraider,
   `ollama show gemma4viking4b:latest` → "model not found". Effect per
   the module's own contract: silent rules-fallback with `model_error`
   — judgments keep working but the "Viking path" contributes nothing.
2. **Silent backend fallback on wrong key**: `POST /decide` with
   `backend_name` instead of `backend` returns a 200 verdict from the
   uniform backend with no error (§5, attempt 1). A client typo
   silently changes which judge decided.
3. **Two names, one artifact**: `gemma4viking` and `gemma4viking4b`
   are the same weights/config/params; any inventory, benchmark, or
   rollback plan that treats them as two models double-counts.

## 8. NOT EXAMINED (explicit)
Upstream `tripolskypetr/gemma4-uncensored-aggressive` provenance/license
and what "uncensored" changed vs. Google Gemma; Gemma upstream license
terms; FLM `gemma4-it:e2b` weights hash (size/path only); Ugla/Gufo and
Heidhr/housetuned training pipelines and data; Verdandi's own repo;
the tailnet forwarder `hugrgate_fwd.py` beyond its process line;
Mimir/ARM devices; Runpod history (no Runpod evidence was needed or
sought for the inventory — no Viking artifact reference to Runpod was
found in the repo or either machine's model trees searched).
