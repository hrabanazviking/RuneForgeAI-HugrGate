# 10 — Wave A Pinned-Environment Re-Baseline (HG-H010 redo) — Heimdallr's Watch

**Date:** 2026-12-16 · **Baseline head:** `1855a20330cd97ee32c65c40525fd5a973c51745` (main at measurement) · **Verdict: FAIL — archived as failure**, per the roadmap §6 stop rules. The failures are now fully classified; none is unexamined.

## 1. The pinned environment

| Item | Value |
|---|---|
| Machine | purpleraider (Z13), uptime 31 days at run time |
| Python | **3.13.13** (uv standalone CPython — inside the supported 3.10–3.13 matrix) |
| Venv | `.venv-wave-a` in the checkout `~/hugrgate-wave-a` |
| Extras installed | ml, onnx, nli, llm, server, bench, test, typecheck, lint, otel, plus vllm 0.35.0 |
| Key versions | scikit-learn 1.10.0, numpy (ml extra), PyYAML 6.0.5 installed |
| NOT installed | mlx (Apple-silicon only), tensorrt/pycuda and npu/hailort (NVIDIA/vendor hardware) — platform-inapplicable on this Linux x86_64 machine, recorded not skipped silently |
| Live services during run | Ollama 0.40.16 answering on the box (contributes to WA-D2 below) |

## 2. Full suite — the new reference numbers

`python -m pytest tests -q -p no:cacheprovider` in the pinned env: **5,967 passed / 13 failed / 2 skipped, 5,982 collected, 240.67 s**.

Against the archived 4cfb31a baseline (5,962 passed / 23 failed / 5 skipped, 5,990 collected): collected −8 is exactly the D10 Docker test file removed by owner order; **all 19 scikit-learn failures are gone** — they were the environment defect the recon classified, now proven by their absence. Skips fell 5 → 2 (three former skips were extra-absent skips that now run and pass).

## 3. The delta test — ISOLATED (the recon's NOT EXAMINED, closed)

The single test that differed between aac7936 (22 failed) and 4cfb31a (23 failed) is **`tests/test_api_inventory.py::test_inventory_doc_is_fresh`**. Proof: the only change between the two heads is the roadmap document itself; the aac7936 run happened in a checkout named `hugrgate-consolidation` (where the inventory had been generated, so its embedded paths matched), the 4cfb31a run in a differently-named recon worktree (paths mismatched). At this baseline the test failed standalone in `~/hugrgate-wave-a` for the same reason and **passed inside the full suite only because another test regenerates the inventory in-tree first** — the suite was dirtying the working tree as it ran. Root cause: a genuine generator defect (WA-D1), fixed in this wave (§5).

## 4. The 13 failures, classified — defect records

- **WA-D1 — API inventory embeds absolute paths (GENUINE DEFECT, FIXED §5).** `tools/gen_api_inventory.py` rendered module reprs and path-valued signature defaults verbatim. Also explains the delta test (§3).
- **WA-D2 — Availability tests assume an empty environment (10 failures, environment-sensitive test design).** `test_ladder.py::test_nli_no_engine_unavailable`; `test_localrt_152_llamacpp` ×2; `test_localrt_153_ollama::test_available_is_false_without_server` (a live Ollama 0.40.16 *is* serving on this machine — `available()` answering True is correct behaviour); `test_localrt_154_onnx` ×2; `test_localrt_155_transformers::test_available_reflects_install`; `test_localrt_156_vllm::test_available_false_without_engine_or_server`; `test_localrt_161_metadata::test_scan_onnx_shallow_without_package`; `test_localrt_174_bench_matrix::test_bench_runtime_records_unavailable_adapter`. With the extras installed these tests' premises are false. They need isolation (probe stubbing / dead-port config / install-state skips), not code changes. Recorded for the Campaign 01 debt ledger (deliverable 13) and HG-H009 prioritisation.
- **WA-D3 — Deplat manifest is environment-stamped (1 failure).** `test_gauntlet_484_deplat.py::test_manifest_matches_live_audit`: the frozen manifest records PyYAML 6.0.3 installed; the pinned env has 6.0.5. The test compares a recorded environment against whatever environment runs it — fragile by construction. Recorded; remediation is a Campaign 01/20 decision (tolerance vs regeneration discipline), not a silent regeneration.
- **WA-D4 — Ruff gate fails under its own tool (1 failure).** `test_static_analysis.py::test_ruff_reports_no_findings`: with ruff installed the gate actually executes: **94 findings** over `hugrgate tests tools` — E701 ×27, RUF100 ×20, I001 ×11, B905 ×11, E702 ×9, E401 ×8, BLE001 ×3, RUF022 ×3, E731 ×1, UP015 ×1 (42 auto-fixable). In the old environment the gate could not run at all. Recorded as tooling debt; a lint-cleanup slice is ledger work, not baseline work.
- **WA-D5 — Mypy gate fails under its own tool (1 failure).** `test_typecheck.py::test_mypy_reports_no_errors`: **11 errors in 6 files** (decision_server.py ×4, backends/nli.py ×2, corpus.py ×2, judge_client.py ×1, model_backend.py ×1, triage_profile.py ×1) over 482 checked files. Recorded as tooling debt.

## 5. Fix banked with this baseline (serialized gate S-A4, inventory half)

`tools/gen_api_inventory.py`: module objects render name-only; signature and repr values scrub the interpreter prefix (`<python-prefix>`) before the repo root (`<repo>`) — order matters, the prefix lives inside the checkout. The regenerated inventory carries **zero absolute paths**, and `test_inventory_doc_is_fresh` now passes standalone in this checkout **and** in a differently-named copy of the tree (both 9/9). Banked: fix commit cherry-picked onto current main as `cd02334` (an earlier banking of the same fix, `b596935`, was silently reverted by a later docs commit built on a stale tree — see the wave state file; the re-bank was verified from `origin/main` content, not from history).

## 6. Package gate

Wheel builds clean: `hugrgate-1.0.0-py3-none-any.whl`, 1,337,908 bytes, sha256 begins `91e75ac6dea88fea`. A clean venv install of the wheel imports (`hugrgate.__version__ == 1.0.0`); the package's sole hard dependency is `pyyaml>=6.0`, so a base install needs no optional ML/server packages (HG-H005 evidence).

## 7. Census at the baseline head (HG-H001 reference)

482 core modules · 103,883 core LOC · 511 Python files under `tests/` (509 `test_*.py`) · 77,519 test LOC · console entry points `hugrgate` (`hugrgate.cli:main`) and `hugrgate-server` (`hugrgate.daemon:main`). Identical module/LOC counts to the recon census at 4cfb31a — the D10 removal touched `deploy/` and one test file only.

## 8. What this baseline does NOT claim

No performance or fault-injection numbers were re-measured in this pass (HG-H010's representative perf/fault element is carried by the gauntlet suite inside the full run; no separate perf baseline is claimed). §7 ratification targets remain for Volmarr after this re-baseline, per Decision D2 as closed.
