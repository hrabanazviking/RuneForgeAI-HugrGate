# 11 — Contract Baseline Freeze (HG-H004) — Heimdallr's Watch

**Frozen at:** main `df95d26` (2026-12-16), against the pinned-environment re-baseline (deliverable 10). This document records the public contract **as it stands**. Nothing here is redesigned; known divergences are recorded as debt for the campaigns named. Wave B builds against this freeze. A proposed break of anything in §1–§5 requires owner approval (roadmap HG-H004 gate).

## 1. Package surface

- Package version: `hugrgate.__version__ == "1.0.0"`. Per the owner's ruling (Decision D3, Option C), 1.0.0 is a **contract-stability label**; the product remains alpha in substance. `release/freeze.toml` still says `1.0.0rc1` — the recorded three-way conflict (deliverable 02 §3) is closed by that ruling, not by editing the label.
- Top-level exports: exactly the 20 names in `hugrgate.__all__`, identical to the append-only `PACKAGE_API_SNAPSHOT` in `tests/test_api_inventory.py` (DecisionSpec, DecisionResult, DecisionPolicy, Backend, BackendRegistry, HugrGate, HugrGateError, SpecError, PolicyError, BackendError, BackendUnavailable, CalibrationError, TimeoutError, PrivacyViolation, QueueFull, Abstention, GGUFError, ClaimAssessment, ClaimQuestion, put_claim_through_the_test).
- Full surface: 482 modules / 2,849 public names in the generated inventory (`docs/campaign-i/003-public-api-inventory.md`), reproducible byte-identically in any checkout (WA-D1 fix, deliverable 10 §5).
- Console entry points: `hugrgate` (CLI) and `hugrgate-server` (daemon). No plugin entry-point table, no `__main__`.

## 2. DecisionResult — as-is

`hugrgate/result.py`, a dataclass with fields: `value: Any | None`, `probability: float`, `distribution: dict[str, float] = {}`, `uncertainty: float = 0.0`, `accepted: bool = True`, `backend: str = "unknown"`, `model: str = "unknown"`, `latency_ms: float = 0.0`, `calibration_profile: str = "none"`, `fallback_used: bool = False`, `metadata: dict = {}`. Enforced invariants (in `__post_init__`): probability and uncertainty in [0,1]; latency ≥ 0; a non-empty distribution sums to 1 ± 1e-6 with non-empty string keys and values in [0,1]; for single-value results the chosen value's distribution mass equals `probability`. **There is no outcome enum**: abstention is represented as `value=None` (with `accepted` carrying accept/reject), and UNKNOWN / ABSTAIN / UNSUPPORTED / DENIED / UNAVAILABLE / DEADLINE_EXCEEDED do not exist as types. Any outcome-typing change is a Campaign 03 contract change against this freeze, not a silent edit.

## 3. Spec types

`SPEC_TYPES = ("categorical", "binary", "ordinal", "numeric", "multilabel")` (`hugrgate/spec.py`). DecisionSpec fields by type: options (categorical), statement (binary), levels (ordinal), minimum/maximum (numeric), labels (multilabel). Known gap recorded at consolidation and still true: `numeric` and `multilabel` are declared in SPEC_TYPES but no shipped backend claims them via the standard capability path (the RuleBackend probe in Wave A also declines multilabel) — capability truth lives in each backend's `capabilities()`, and the SPEC_TYPES list must not be read as a support promise.

## 4. Policy defaults (DecisionPolicy, as-is)

`minimum_probability=0.0`, `maximum_latency_ms=None`, `remote_inference=False`, `allowed_backends=None`, `preferred_backends=None`, `fallback_behavior="abstain"` (abstain|safe_default|escalate), `privacy_class="standard"`, `max_cost=None`, `review_band=None`.

## 5. Error taxonomy — as-is, with its known defect

`hugrgate/errors.py` defines **95 error classes; only 64 are in `__all__`** — 31 classes (including PluginError, SDKError, ProtocolError) are defined but not exported through the module contract (recon defect H004, re-verified at this head by direct count). The freeze records the taxonomy as-is; completing `__all__` is a contract-visible change that must ride a named slice against this freeze, because star-import consumers will see new names.

## 6. Known divergences — recorded debt, NOT part of the frozen contract

1. **reflex_api** decides without the canonical core (no policy, no DecisionResult, no provenance) — Campaign 03 debt (deliverable 13, HG-H003).
2. **rag/** has no in-package consumers — Campaign 03 debt.
3. **core.decide bypasses LadderRouter** (single-backend resolution; routing/ has its own ladder semantics) — Campaign 03 debt.
4. **Plugin loader isolation defects** (`plugins.py`: discovery imports every entry point; a plugin constructor raising escapes `load_plugin`'s error handling at line ~125) — recorded in deliverable 01 §3; repair is HG-H072, pulled early as serialized gate S-A4's second half (deliverable 06 §2) and **not** executed in Wave A (see deliverable 13, open items).
5. **Both HTTP servers are unauthenticated, no TLS**; decision_server does not warn on non-loopback bind — Campaign 06 wiring debt; serialized gate S-B1 forbids non-loopback exposure work before the auth model lands.
6. **Doctor fails against the house's own resident** ('str' object has no attribute 'get') — Campaign 07 debt.

## 7. Compatibility rule going forward

Regression evidence for contract changes = the gate subset (api_inventory, arch_map, repo_truth, taxonomy, gauntlet_486_api_audit, package_boundaries) plus the pinned-environment full suite compared against deliverable 10's counts. A change that alters §§1–5 without updating this freeze in the same banking is a defect.
