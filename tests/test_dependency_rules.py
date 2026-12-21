"""Slice 004 — dependency graph audit.

Internal layering rules (eager imports only) and third-party dependency
coverage: every third-party import must be provided by the base install
or by a declared extra, and the layering invariants below must hold.
"""

from __future__ import annotations

import ast
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import pytest
import tomllib

pytestmark = pytest.mark.gate
ROOT = Path(__file__).resolve().parent.parent
GEN = ROOT / "tools" / "gen_arch_map.py"


def _load_gen():
    spec = importlib.util.spec_from_file_location("gen_arch_map", GEN)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _eager_edges() -> dict[str, set[str]]:
    """module -> eagerly imported internal modules (resolved)."""
    gen = _load_gen()
    modules = gen._scan_modules()
    names = set(modules)
    edges: dict[str, set[str]] = {}
    for mod, info in modules.items():
        resolved = set()
        for target, lazy in info["edges"].items():
            r = gen.resolve(target, names)
            if r and r != mod and not lazy:
                resolved.add(r)
        edges[mod] = resolved
    return edges


def _is_backend(mod: str) -> bool:
    return mod.startswith("hugrgate.backends.")


def _is_runtime(mod: str) -> bool:
    # Slice 152: the local-model-fabric runtime layer (package + submodules).
    return mod == "hugrgate.runtimes" or mod.startswith("hugrgate.runtimes.")


def _is_calibration(mod: str) -> bool:
    return mod == "hugrgate.calibration" or mod.startswith("hugrgate.calibration.")


CONTRACTS = {
    "hugrgate.errors", "hugrgate.spec", "hugrgate.result",
    "hugrgate.backend", "hugrgate.policy", "hugrgate.validation",
}
SERVICE = {"hugrgate.server", "hugrgate.daemon", "hugrgate.cli", "hugrgate.client",
           # Campaign XVIII (slice 428): the v2 SDK is client-side
           # service-layer code — it builds on hugrgate.client.
           "hugrgate.sdk",
           # Campaign XVIII (slice 436): the interactive inspector
           # drives the client like the CLI does.
           "hugrgate.inspect",
           # Campaign XVIII (slice 439): the plugin SDK loads
           # backends into the service-layer registry.
           "hugrgate.plugins",
           # Campaign XVIII (slice 440): the conformance kit
           # exercises backends through the service layer.
           "hugrgate.conformance",
           # Campaign XVIII (slice 444): the compat helpers rebuild
           # v1 clients as SDK v2s through hugrgate.client.
           "hugrgate.compat"}
# Slice 152: the local-model-fabric runtime layer sits *below* backends —
# backends may build on runtime adapters, never the reverse.
BACKEND_ALLOWED = CONTRACTS | {"hugrgate.features", "hugrgate.models",
                               "hugrgate.runtimes",
                               # Slice 411: backends that unpickle model
                               # files must go through the deserialization
                               # guard. serde_guards is foundation-clean
                               # (imports only hugrgate.errors), so this
                               # is a deliberate, acyclic layering grant.
                               "hugrgate.security.serde_guards",
                               # Judge-latency speedup T2 (2026-12-21):
                               # state_trim is stdlib-only (imports no
                               # hugrgate module), so backends.llm building
                               # its prompt through it is a deliberate,
                               # acyclic layering grant like serde_guards.
                               "hugrgate.state_trim"}
CALIB_ALLOWED = {
    "hugrgate.errors", "hugrgate.backend",
    "hugrgate.result", "hugrgate.spec",
    # Slice 095: epistemic adapters flag results for human review via
    # hugrgate.abstain.mark_for_review.  abstain is a core domain module
    # (not service layer) — precedent: hugrgate.threshold imports it too.
    "hugrgate.abstain",
}


# --- internal layering ---------------------------------------------------------

def test_contracts_layer_imports_only_contracts():
    violations = [
        f"{m} -> {t}" for m, ts in _eager_edges().items()
        if m in CONTRACTS for t in ts if t not in CONTRACTS
    ]
    assert not violations, f"contracts layer escapes: {violations}"


def test_backends_stay_below_the_service_layer():
    violations = [
        f"{m} -> {t}" for m, ts in _eager_edges().items()
        if _is_backend(m)
        for t in ts
        if not (t in BACKEND_ALLOWED or _is_backend(t) or _is_runtime(t))
    ]
    assert not violations, f"backend layering violations: {violations}"


def test_calibration_stays_below_the_service_layer():
    violations = [
        f"{m} -> {t}" for m, ts in _eager_edges().items()
        if _is_calibration(m)
        for t in ts
        if not (t in CALIB_ALLOWED or _is_calibration(t))
    ]
    assert not violations, f"calibration layering violations: {violations}"


def test_only_service_modules_import_service_modules():
    violations = [
        f"{m} -> {t}" for m, ts in _eager_edges().items()
        if m not in SERVICE for t in ts if t in SERVICE
    ]
    assert not violations, f"service layer leaks: {violations}"


def test_runtimes_stay_below_backends():
    # Slice 152: the runtime layer is below backends — adapters must not
    # reach up into backends or the service layer.
    violations = [
        f"{m} -> {t}" for m, ts in _eager_edges().items()
        if _is_runtime(m)
        for t in ts
        if _is_backend(t) or t in SERVICE
    ]
    assert not violations, f"runtime layering violations: {violations}"


# --- third-party coverage ------------------------------------------------------

THIRD_PARTY_PROVIDERS: dict[str, set[str]] = {
    # top-level import name -> extras (or {"base"}) that provide it
    "yaml": {"base"},
    "numpy": {"ml", "bench"},
    "sklearn": {"ml"},
    "scipy": {"ml"},
    "llama_cpp": {"llm"},
    "transformers": {"nli"},
    "torch": {"nli"},
    "fastapi": {"server"},
    "uvicorn": {"server"},
    "httpx": {"server"},
    # Campaign XVIII (slice 427): the documented OpenAPI contract
    # models import pydantic directly; provided by the server extra.
    "pydantic": {"server"},
    "pytest": {"test"},
    "mypy": {"typecheck"},
    "ruff": {"lint"},
    "coverage": {"lint"},
    "onnxruntime": {"onnx"},
    "onnx": {"onnx"},
    "vllm": {"vllm"},
    "mlx_lm": {"mlx"},
    "openvino": {"openvino", "npu"},
    "tensorrt": {"tensorrt", "npu"},
    "pycuda": {"tensorrt"},
    # Campaign VIII (slice 185): lazy vendor SDK imports in
    # hugrgate.edge.npu — also provided by the npu extra.
    "hailo_platform": {"npu"},
    # Campaign XIV (slice 327): lazy OTel SDK imports in
    # hugrgate.observability.otel — provided by the otel extra.
    "opentelemetry": {"otel"},
}
# Declared extras with no current importer (documented reservations).
# (The ``onnx`` reservation was retired in slice 154: the future ONNX
# backend it waited for is ``hugrgate.runtimes.onnx``.)
RESERVED_EXTRAS: dict[str, str] = {}

_STDLIB = {
    "__future__", "abc", "argparse", "ast", "asyncio", "collections",
    "contextlib", "copy", "dataclasses", "datetime", "enum", "hashlib",
    "importlib", "inspect", "io", "itertools", "json", "logging", "math",
    "os", "pathlib", "pickle", "platform", "random", "re", "shutil",
    "signal", "socket", "statistics", "string", "subprocess", "sys",
    "tempfile", "threading", "time", "tomllib", "traceback", "typing",
    "unittest", "uuid", "warnings", "functools", "operator", "textwrap",
    "csv", "gzip", "zipfile", "email", "html", "http", "urllib",
    "concurrent",
    "struct",
    "bisect",  # Campaign XIV (slice 326): histogram bucket search.
    "resource", "types", "builtins",
    "glob", "zlib",
    "hmac", "secrets", "ssl", "stat",
    "base64", "binascii",
    "errno",
    "decimal",  # Campaign XVII (slice 411): stdlib, used in serde tests.
    "shlex", "unicodedata",  # Campaign XVII (slice 413): stdlib.
    # Campaign XII (slices 276-281): profiling/allocation/benchmark stdlib.
    "cProfile", "pstats", "tracemalloc", "timeit",
    # Campaign XII (slice 294): multiprocess mode.
    "multiprocessing",
    # Campaign XVI (slice 383): attention priority queue.
    "heapq",
    # Campaign XVIII (slices 435/436/438): CLI did-you-mean, the
    # inspector REPL, and the scaffolder's stdlib.
    "difflib", "readline", "keyword", "py_compile",
    # Campaign XVIII (slices 447/449): packaging tests parse the
    # systemd unit and the launchd plist with the stdlib.
    "configparser", "plistlib",
    "select",  # Campaign XX (slice 479): platforms.py resource scan.
    # ("py_compile" already listed above; also used by slice 477 install gauntlet probe.)
}
# First-party modules imported via sys.path tricks in tests/benchmarks.
_LOCAL_MODULES = {"event_triage", "build", "ensemble_fakes",
                  "privacy_bench_249", "tests",
                  # Tviheimr readiness (HG-T2): the frozen triage case
                  # set, imported via sys.path by its benchmark + test.
                  "hg_t2_cases"}


def _third_party_imports() -> dict[str, set[str]]:
    found: dict[str, set[str]] = {}
    for top in ("hugrgate", "tests", "benchmarks"):
        for path in sorted((ROOT / top).rglob("*.py")):
            if "__pycache__" in path.parts:
                continue
            mod = ".".join(path.relative_to(ROOT).with_suffix("").parts)
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                names: list[str] = []
                if isinstance(node, ast.Import):
                    names = [a.name.split(".")[0] for a in node.names]
                elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                    names = [node.module.split(".")[0]]
                for n in names:
                    if n in _LOCAL_MODULES:
                        continue
                    if n not in _STDLIB and not n.startswith("hugrgate"):
                        found.setdefault(n, set()).add(mod)
    return found


def _pyproject() -> dict:
    with open(ROOT / "pyproject.toml", "rb") as fh:
        return tomllib.load(fh)


def test_every_third_party_import_is_declared():
    project = _pyproject()
    base = set(project["project"]["dependencies"])
    extras = project["project"]["optional-dependencies"]
    provided: dict[str, set[str]] = {}
    for dep in base:
        provided.setdefault(dep.split(">")[0].split("=")[0].split()[0], set()).add("base")
    for extra, deps in extras.items():
        for dep in deps:
            name = re.split(r"[><= ;\[]", dep)[0].strip()
            provided.setdefault(name, set()).add(extra)
    # normalize distribution names to import names
    normalized = {}
    for dist, exs in provided.items():
        normalized.setdefault(
            {
                "pyyaml": "yaml",
                "scikit-learn": "sklearn",
                "llama-cpp-python": "llama_cpp",
                "mlx-lm": "mlx_lm",
                "hailort": "hailo_platform",
                # Campaign XIV (slice 327): all three OTel distributions
                # provide the single "opentelemetry" top-level package.
                "opentelemetry-api": "opentelemetry",
                "opentelemetry-sdk": "opentelemetry",
                "opentelemetry-exporter-otlp": "opentelemetry",
            }.get(dist, dist),
            set(),
        ).update(exs)

    undeclared = []
    for top, mods in _third_party_imports().items():
        want = THIRD_PARTY_PROVIDERS.get(top)
        if want is None:
            undeclared.append(f"{top} (imported by {sorted(mods)}): unknown provider")
            continue
        have = normalized.get(top, set())
        if not (want & have):
            undeclared.append(f"{top}: imported but no declared extra provides it")
    assert not undeclared, f"undeclared third-party imports: {undeclared}"


def test_base_dependencies_stay_minimal():
    project = _pyproject()
    base = [re.split(r"[><= ;\[]", d)[0].strip() for d in project["project"]["dependencies"]]
    assert base == ["pyyaml"], f"base install must stay minimal, got: {base}"


def test_no_extra_is_silently_unused():
    project = _pyproject()
    extras = set(project["project"]["optional-dependencies"])
    used = set()
    for top, providers in THIRD_PARTY_PROVIDERS.items():
        if top in _third_party_imports():
            used.update(providers)
    unused = extras - used - set(RESERVED_EXTRAS)
    assert not unused, f"extras with no importer and no reservation: {unused}"


# --- optional-dependency behavior -----------------------------------------------

_BLOCKER_PREAMBLE = """
import sys, importlib.abc
class _Blocker(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0] in {"numpy", "sklearn", "scipy"}:
            raise ImportError("blocked for test: " + name)
sys.meta_path.insert(0, _Blocker())
"""


def _run_blocked(probe: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-c", _BLOCKER_PREAMBLE + probe],
        capture_output=True, text=True, cwd=ROOT,
    )


def test_missing_numpy_raises_deliberate_calibration_error():
    proc = _run_blocked(
        "from hugrgate.calibration.metrics import brier_score\n"
        "brier_score([0, 1], [0.2, 0.8])\n"
    )
    assert proc.returncode != 0
    assert "CalibrationError" in proc.stderr
    assert "hugrgate[ml]" in proc.stderr


def test_missing_sklearn_raises_deliberate_backend_error():
    proc = _run_blocked(
        "from hugrgate.backends.logreg import _require_ml\n"
        "_require_ml()\n"
    )
    assert proc.returncode != 0
    assert "BackendError" in proc.stderr
    assert "hugrgate[ml]" in proc.stderr


def test_stdlib_only_path_works_without_numpy():
    proc = _run_blocked(
        "from hugrgate.backends.rules import RuleBackend, Rule\n"
        "from hugrgate import HugrGate, DecisionSpec, DecisionPolicy\n"
        "b = RuleBackend([Rule(condition={'field': 'x', 'gt': 1.5}, then='yes',"
        " confidence=0.9)], name='r')\n"
        "g = HugrGate(); g.register(b)\n"
        "r = g.decide({'x': 2.0},\n"
        "  DecisionSpec(type='categorical', options=['yes', 'no']),\n"
        "  DecisionPolicy())\n"
        "assert r.value == 'yes' and r.probability == 0.9, r\n"
        "print('RULES-OK')\n"
    )
    assert proc.returncode == 0, proc.stderr
    assert "RULES-OK" in proc.stdout


# --- failure / boundary ----------------------------------------------------------

def test_layer_predicates_reject_unknown_modules():
    assert not _is_backend("hugrgate.core")
    assert not _is_calibration("hugrgate.core")
    assert _is_backend("hugrgate.backends.rules")
    assert _is_calibration("hugrgate.calibration")
    assert _is_calibration("hugrgate.calibration.platt")
