# 01 — Repository Truth Audit — Heimdallr's Watch Reconnaissance

**Repo:** hrabanazviking/RuneForgeAI-HugrGate · **Revision audited:** `4cfb31a56d79e7c4591b909cccb206d2c97e1b77` (origin/main, docs-only roadmap commit on top of consolidation head aac7936)
**Site:** purpleraider, read-only worktree `~/hugrgate-recon-wt` · **Date:** 2026-12-16 · **Mode:** RECON ONLY — no code changed, no commits, no pushes, no services touched.
**Sources:** Team T1 (core truth), T5 (platforms/ops/doctor), T6 (security/plugins). Full team evidence files in the campaign's hidden_files (recon-t1/t5/t6). Every claim below carries its evidence pointer; team files carry the full detail.

**Cross-verification (no team certifies its own claims):**
- Census counts (482 modules / 512 test files / 103,883 LOC) were independently produced by T1 (`find`/`wc`) and T2 (same commands, same results).
- The two plugins.py defects were verified by **four independent readers**: T6 (full read + live probe), T2 (spot-read during crosswalk), T1 (re-verification), and the coordinator (full read of the 221-line file).
- Baseline suite counts are T1's full run at 4cfb31a; T6 sampled 57 security/plugin tests (all passed) as a spot check.

---

## 1. HG-H010 — Baseline release gate at 4cfb31a — **FAIL (archived as failure)**

| Gate | Command | Result |
|---|---|---|
| Full suite | `python3 -m pytest tests -q` (T1, detached, purpleraider) | **5,962 passed / 23 failed / 5 skipped** of 5,990 collected, 150.94 s |
| Gate subset | arch_map + api_inventory + repo_truth + taxonomy + gauntlet_486 + package_boundaries | **44 passed** standalone |
| Package build | `python3 -m pip wheel . --no-deps` | **PASS** — `hugrgate-1.0.0-py3-none-any.whl`, 1.3 MB |
| Ruff / mypy | — | **NOT EXAMINED** — neither installed on purpleraider |

Consolidation baseline at aac7936 was 5,963 / 22 / 5. At 4cfb31a the total is identical (5,990) with −1 passed / +1 failed; **the single delta test was not isolated (NOT EXAMINED)** — the path-dependent api-inventory failure (§3, D2) plausibly accounts for it, since it passes only in a worktree named `hugrgate-consolidation`.

**Failure classification (23):**
- **19 — environment, `ml` extra missing.** scikit-learn is not installed; `backends/logreg.py:111` raises `BackendError` by design, but the tests do not skip without the extra. All 15 `test_ml_calibration` failures (the ones the improvement backlog was seeded with — they are *not* code defects), plus demo-profile ×2, example-gallery ×1, chaos-dependency-matrix ×1 dependents.
- **2 — environment, live Ollama on purpleraider** breaks "no server" assumptions (`test_localrt_153_ollama`, `test_localrt_174_bench_matrix`).
- **1 — environment, interpreter outside matrix.** Python 3.14.8 vs supported 3.10–3.13 (`test_gauntlet_478_pymatrix`); note `pyproject.toml` claims only `>=3.10`, no upper bound.
- **1 — genuine defect** (D2 below).

**Consequence for the campaign:** any baseline comparison must pin the environment (extras installed, Python version, Ollama state) or the numbers are not comparable. The improvement forge's seeded "14× calibration failures" item should be re-scoped: with the `ml` extra installed those tests may pass unchanged; the real defect is that the suite does not skip cleanly without the extra (D4).

## 2. HG-H001 — Census — PASS

- 482 core Python modules under `hugrgate/` (roadmap §2's count verified at 4cfb31a), 512 test files, 103,883 core LOC.
- Entry points: console scripts `hugrgate` (cli:main) and `hugrgate-server` (daemon:main); 17 CLI subcommands; `decision_server.py:518 main()` exists but is on **no** console script (the resident runs it via `tools/hugrgate_resident.py`); `server.py` is a FastAPI app factory.
- Runtime dependency: **pyyaml only**; 14 optional extras (ml, onnx, nli, llm, server, bench, vllm, mlx, openvino, tensorrt, npu, otel, test, typecheck/lint). Base install imports offline without optional packages.
- Public API: `hugrgate/__init__.py __all__` = 20 names.
- Subpackage gravity: calibration 31, cluster 29, agents 28, contracts 26, memory 26, adaptive 25, chaos/gauntlet/evlab/observability/routing/security 17–24 each, rag 4.

## 3. Defect ledger (recorded, not fixed — recon exception)

| # | Defect | Evidence | Severity |
|---|---|---|---|
| D1 | **Plugin constructor escapes containment.** In `load_plugin`, `ep.load()` is wrapped (plugins.py:117-122) and `validate_plugin` is wrapped (126-132), but instantiation `backend = obj()` at **plugins.py:125** sits between the handlers; `discover_plugins` catches only `PluginError` (:92), so a throwing constructor escapes discovery entirely, breaking the documented isolation promise (:24-26). T6 live probe: fake Backend with raising `__init__` → raw `RuntimeError` escaped `load_plugin` AND `discover_plugins(on_error="collect")`. No throwing-constructor test fixture exists. | plugins.py:117-125; T6 probe output; T1 §H003; T2 §1.5 | **HIGH** (containment) — HG-H072's target |
| D2 | **Generated API inventory is path-dependent.** `tools/gen_api_inventory.py` embeds absolute checkout paths into the checked-in inventory doc; `test_inventory_doc_is_fresh` passes only in a worktree named `hugrgate-consolidation`. | T1 §H010-D (git diff shows PosixPath lines) | MEDIUM — HG-H001's reproducibility criterion fails for this artifact |
| D3 | **Error export surface incomplete.** `errors.py` defines 95 classes; `__all__` lists 64. Missing: PluginError, SDKError, ProtocolError, ConfigError, ConformanceError, AutotuneError family, observability family, security family (incl. AuthzDenied, RateLimitExceeded). They work via direct import but the declared surface is inconsistent. `TimeoutError`/`MemoryError` also shadow builtins. | T1 §H004 | MEDIUM — HG-H004/H028 |
| D4 | **ML tests don't skip without the `ml` extra** → base-env suite can never be green (19 of 23 baseline failures). | T1 §H010-A | MEDIUM — HG-H010 process defect |
| D5 | **Doctor cannot diagnose the house's own resident.** Against the resident on :8387, doctor FAILS protocol agreement and backend inventory (`'str' object has no attribute 'get'` — resident returns backend name strings; doctor assumes daemon object shape) while health/decide pass. | T5 §2 live run | MEDIUM — HG-H061+ |
| D6 | **Dangling Viking default.** `model_backend.py:68 DEFAULT_MODEL="gemma4viking4b:latest"` names a model absent on purpleraider (see deliverable 04); calls take the silent rules-fallback path. | T4 §7.1 (`ollama show` error) | MEDIUM |
| D7 | **Silent backend fallback on wrong request key.** `POST /decide` with `backend_name` instead of `backend` returns HTTP 200 from the *uniform* backend with no error — a client typo silently changes which judge decided. | T4 §5 attempt 1; decision_server.py:316 | MEDIUM — contract strictness (spec.from_dict rejects unknown keys; the HTTP layer does not) |
| D8 | **Daemon config flag/file precedence bug-class.** `cmd_serve` applies file<flag by equality-with-default comparison (cli.py:239-280): a flag explicitly set *to its default value* cannot override the file; `client_id_header`/`drain_timeout_s` are file-only, unreachable from CLI. | T5 §1 | LOW |

## 4. HG-H003 — Execution-path tracing — FAIL (two paths never reach the canonical core)

Canonical core = `core.py HugrGate.decide` (:228). Library, CLI, daemon, decision_server, and Python SDK paths all reach it, with policy applied at `core.py:251`/`_finalize_result:204`, backend selection at `_select_backend:104`, and error translation at `_translate_backend_error:136` (T1 §H003 table).

- **reflex_api — DISCONNECTED.** `ReflexRegistry.judge_one/judge_stream` is pure declared-pattern matching: no DecisionPolicy, no DecisionSpec, no backend, no DecisionResult, no provenance store. It is hosted *beside* the gate in decision_server only. (By HG-T4 design it is a separate judgment form — but it is not the canonical core, and Campaign 14 must not assume it is.)
- **rag/ — DISCONNECTED.** Read-only Bifröst KnowledgeProvider (4 modules) with **zero importers inside `hugrgate/` outside rag/ itself**. Nothing in core/CLI/server injects RAG evidence into a decision; evidence freshness is the caller's problem.
- **Ladder bypass.** `ladder.py LadderRouter` is **not used by `core.decide`** — core does single-backend selection with no cascade and no failover. LadderRouter is consumed only by `routing/*`. Two decision semantics exist (direct vs ladder); every canonical entry point uses the direct one. HG-H021/H023 must reconcile this explicitly.

## 5. HG-H004 — Contract freeze inventory — PARTIAL

- `spec.py DecisionSpec`: `SPEC_TYPES = (categorical, binary, ordinal, numeric, multilabel)`; strict validation; `from_dict` rejects unknown keys. (Note: T3 confirms no bundled backend claims `numeric`/`multilabel` — spec declares more than backends serve.)
- `result.py DecisionResult`: probability/uncertainty ∈ [0,1], distribution sums to 1±1e-6. **There is no outcome/reason enum**: abstention is `value=None` + `accepted` flag + the `Abstention` exception. Roadmap §3's outcome names (UNKNOWN/ABSTAIN/UNSUPPORTED/DENIED/UNAVAILABLE/DEADLINE_EXCEEDED) are NOT types in result.py — they exist only as error classes/verdict strings. HG-H023 outcome algebra starts here.
- Versions: package 1.0.0; wire protocol `PROTOCOL_VERSION="1.0"` (protocol.py:43); contracts schema `SCHEMA_VERSION="2.0"`; Python SDK `SDK_VERSION="2.0"` (sdk.py:168 hardcodes the protocol string instead of importing the constant).
- Accidental exports: `import hugrgate` leaks ~30 submodule attributes not in `__all__`; underscore leaks are minimal (2 across 475 `__all__` declarations).
- Policy defaults recorded in T1 §H004 (DecisionPolicy: minimum_probability 0.0, fallback_behavior "abstain", 5 privacy classes, remote_inference False).

## 6. HG-H005 — Dependency map — PASS with notes

- Static import graph over all 482 modules: **0 circular dependencies** (core breaks potential cycles with function-level lazy imports). `import hugrgate` ≈ **158 ms** cumulative; base install needs only pyyaml — HG-H005's base-import criterion PASS.
- Layering: contracts/ imports only {errors, result, spec} (clean base); cluster/ imports core **and** server (upper-layer coupling); memory/ imports gauntlet/ (odd cross-coupling); gauntlet/ imports almost everything (it is the audit layer). Transitive dependency risk: NOT EXAMINED.

## 7. HG-H009 — Maturity & debt ledger — PARTIAL

- **PROVEN:** the canonical spine (core, spec, result, policy, backend, errors, serde, protocol, ladder, server, client, sdk, cli, daemon, decision_server, contracts/) — exercised by 5,962 passing tests; gate-meta tests 44/44 standalone.
- **PARTIAL:** **118 of 482 modules have no importer inside the package** — leaf/public-surface modules reached only by tests, tools, or end users (most of autotune tuners, observability, evlab, gauntlet audits, runtimes helpers, supervision, scheduler, multiproc, zerocopy, several calibration/agents leaves). Not proof of deadness — proof they are wired into no shipped execution path. Five package `__init__`s (adaptive, autotune, cluster, edge, autotune.tuners) are never imported as packages.
- **Duplication:** `decision_server.py` is a second full HTTP server duplicating `server.py`'s Uniform/Keyword backends (both define both classes).
- **NOT EXAMINED:** per-module coverage percentages; Mojo SDK correctness; HG-H008 workload baseline.

## 8. Configuration truth (Campaign 04 recon, T5) — PARTIAL, no central schema

- Channels: main CLI 17 subcommands / 44 named options; package-wide 69 `add_argument` sites; resident 6 flags; **env vars nearly absent** — only 4 real read sites (HUGRGATE_URL, HUGRGATE_TIMEOUT_S, SECOND_BRAIN_* ×4, privacy EnvKeyProvider). No `HUGRGATE_*` env for daemon host/port/queue.
- Config files: **3 unrelated loaders/schemas** (daemon YAML 9 keys via configgen→DaemonConfig; cluster peers JSON/YAML; RAG KEY=VALUE env-file). Daemon defaults are duplicated in **3 places** that must agree manually (DaemonConfig, configgen._DAEMON_DEFAULTS, cli argparse).
- **No central schema, no layered precedence** (HG-H032/H033 absent). Only two narrow hand-coded layers exist (daemon file<flag with the D8 bug-class; RAG file<env). `configgen.explain_daemon_config` exists as a library function; there is **no `config explain` CLI**. Profiles, migrations, transactional reload, keyring/secret providers: absent (HG-H034–H039 unbuilt).

## 9. Doctor truth (Campaign 07 recon, T5) — FAIL vs claims (drift)

`cmd_doctor` (cli.py:333) is a **live-service probe, not an environment doctor**. Its 4 checks: (1) service reachable, (2) protocol version agreement, (3) backend inventory, (4) end-to-end decision — text-only output, exit 0/1, only `--url`. Roadmap §2 and docs/deployment.md claim "import, server extra, protocol, loopback" — **only protocol survives; no import/server-extra/offline checks exist**. With no daemon on :8377, doctor reports 1 FAIL and silently skips the other three checks. `python -m hugrgate` fails outright (no `__main__.py`). Campaign 07's wants — pluggable checks, fast/full/offline profiles, stable JSON schema, check IDs/severity, environment/config/storage checks, repair plans, support bundles — are **all absent**; only "default read-only" holds. Plus defect D5: doctor fails against the house's own resident.

## 10. Resilience inventory (Campaign 05 recon, T5)

| Machinery | State | Evidence |
|---|---|---|
| circuit.py | LIVE at library level (via fallback/health/prometheus); **not wired into core/server/daemon decide path** | importers: fallback.py:35, health.py:33, prometheus, chaos/clock |
| fallback.py | PARTIAL — real FallbackChain with circuit skipping; no core/daemon/server caller | T5 §3 |
| health.py | PARTIAL — HealthMonitor with quarantine/recovery; not called by the decide path | T5 §3 |
| supervision.py | **DEAD in production** — complete Supervisor (heartbeat, watchdog thread, restart budget) used by tests only; the resident relies on systemd Restart= | no package importers |
| scheduler.py | **DEAD in production** — 633 LOC BatchScheduler/priority/deadline lanes; the daemon uses its own asyncio BatchingQueue | no package importers |
| backpressure.py | PARTIAL — live via (dead) scheduler + security/ratelimit | T5 §3 |
| chaos/ | PARTIAL — test/audit harness; only retry.py/bulkhead.py touch the core path, opt-in | core.py imports |
| gauntlet/ | Offline audit suite by design; not a runtime path | — |
| Deadline propagation | PARTIAL — per-backend timeout thread only (a hung thread cannot be killed; documented); no end-to-end budget through queue→worker→retry→network (HG-H043 absent) | timeout.py |
| Retry discipline | PARTIAL — two disjoint mechanisms: core opt-in RetryBudget (no backoff, by design; default None = no retry) + SDK max_attempts (default 1). **No idempotency keys** in the core decide path | chaos/retry.py; sdk.py:103-131 |

## 11. Linux & deployment truth (Campaign 17 recon, T5)

- System unit `deploy/systemd/hugrgate.service` is well-hardened (User=hugr, ProtectSystem=full, PrivateTmp, ProtectHome, kernel/control-group protections, Restart=on-failure; no WatchdogSec, no StartLimit). The resident user unit has only NoNewPrivileges + LimitMEMLOCK=infinity with %h paths.
- **XDG: zero hits in code** (only the roadmap mentions it). Sole config-dir convention is hardcoded `~/.config/hugrgate/second-brain.env`, which ignores XDG_CONFIG_HOME. HG-H162 not started.
- Install: pip documented; no pipx/uv/distro-package evidence (HG-H161 partial). Docker assets exist in deploy/ (noted as repo assets only; house NO DOCKER law governs running, and HG-H168's Podman/Kubernetes assets do not exist). macOS launchd and Windows NSSM assets are templates with REPLACE_ME paths — **NOT EXAMINED on real OSes**.

## 12. SDK matrix truth (T5)

All SDKs speak protocol 1.0 / SDK "2.0"; package versions diverge (core 1.0.0, Rust crate 0.1.0, TS npm 0.1.0). Zero TODO/stub markers in sdks/.

| SDK | Verdict | Evidence |
|---|---|---|
| Python (sdk.py + client.py) | COMPLETE-LOOKING | fullest surface; retry + error taxonomy mapping; test_deveco_428 |
| C (sdks/c, 1,066 LOC) | COMPLETE-LOOKING (narrow by design) | 8-function ABI (decide+protocol only; no health/backends) |
| Go (389 LOC + tests) | COMPLETE-LOOKING | full client surface, own _test.go |
| Rust (498 LOC) | COMPLETE-LOOKING | full client surface; crate 0.1.0 |
| TypeScript (315 LOC + tests) | COMPLETE-LOOKING | full client surface |
| Mojo (291 LOC, single file) | **PARTIAL** | header self-declares "design-complete but not compile-verified"; its test only checks FFI symbols exist in the C header; no health/backends/batch wrappers |

SDK build/test suites were inventoried and read, **not executed** (NOT EXAMINED at run level) except Python's via the main suite.

## 13. Threat surface (Campaign 06 recon, T6)

| Surface | Finding | Severity |
|---|---|---|
| Plugin loading | In-process arbitrary code execution by design; discovery=import+instantiate+validate fused; no trust tiers/sandbox in the live loader; the `security/plugins.py` trust model is **not imported** by plugins.py/CLI/core. Plus D1. | **HIGH** |
| server.py (FastAPI) | No auth, no TLS; loopback default; non-localhost bind only warns "the API has no authentication" (server.py:574-579); no explicit body-size cap (decision_server has 1 MiB). X-Request-ID is caller-supplied correlation, not authentication. | MEDIUM (HIGH if bound non-loopback) |
| decision_server.py | No auth/TLS; loopback default with **no warning** on override; POST /reflexes mutates state unauthenticated. | MEDIUM |
| Egress control | **Absent** (HG-H056): RAG/model/FLM/Ollama/cluster base URLs configurable to arbitrary remotes; loopback defaults only; no allowlist/SSRF/DNS-revalidation anywhere. | MEDIUM |
| CLI `plugins` | Listing plugins executes plugin code (cli.py:480-481, 508-510 via discover/load) — and crashes on a throwing constructor (D1). | MEDIUM |
| Deserialization | **PASS** — no torch.load / yaml.load / bare eval/exec / shell=True in runtime code; all pickle loads route through `security/serde_guards.restricted_loads`. | — |
| Secrets handling | **PASS** — redacted RAG token repr, body-free access logs, secret_audit as a standing test gate, no `verify=False`, cluster identity secret file 0o600. | — |
| Privacy/retention | PARTIAL — provenance/memory have purge/retention/crypto-shredding; `judgment_ledger.py` is append-only with **no deletion/retention API** (stores input SHA-256 digests + full verdicts, hash-chained, fsynced). The HG-H059 retention boundary for the ledger needs an owner ruling, not a silent change. | MEDIUM-LOW |

## 14. security/ package coverage (T6) — PARTIAL: a tested library beside an unwired runtime

24 modules (slices 401–424), 24 test files / 259 tests by count; sampled run 57 passed. The implementation is real: STRIDE threat model as executable data, deny-by-default authz engine, sandbox audit-hook, model signing/checksums, replay guard, rate limiter, supply-chain/SBOM, fuzz harness, security gauntlet. **But only 2 modules are live in runtime paths:** `serde_guards` (wired into logreg + privacy stores) and `input_limits` (only inside `core.decide_batch`, core.py:288 — single `decide()` does not call it). Authz, sandbox, plugin trust, ratelimit, signing/checksums, replay are dead library code; authz.py's own docstring admits server wiring is "operator responsibility." Campaign 06's work is therefore overwhelmingly **wiring and enforcement**, not new security machinery (HG-H052/H053 ABSENT in live servers; H054/H055/H057/H058/H059 PARTIAL; H056 ABSENT).

## 15. What remains NOT EXAMINED after this audit

Ruff/mypy gates (not installed); standalone perf/fault measurements; per-module coverage; transitive dependency risk; SDK compile/run verification (except Python); macOS/Windows/ARM on real systems; cluster route auth enforcement in depth; whether LLM prompt paths wrap untrusted content in `security/prompt_injection.UntrustedData` (grep found no wiring; full call-graph audit out of scope); the identity of the single 22→23 baseline delta test.
