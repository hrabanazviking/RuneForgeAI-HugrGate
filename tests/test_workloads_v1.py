"""HG-H008 — synthetic workload corpus v1 (Wave A).

The corpus lives in tests/workloads/ (workloads_v1.jsonl + manifest.json).
It is fully synthetic: it gives the campaign a versioned, repeatable set
of decision workloads across every spec type, uncertainty probes and
failure shapes. These tests prove the corpus covers what its manifest
claims and that every well-formed case drives the canonical core to a
valid DecisionResult. Consented production workloads are NOT EXAMINED
(no collection mechanism exists yet — see the manifest's provenance).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from hugrgate import (
    Abstention,
    Backend,
    BackendUnavailable,
    DecisionPolicy,
    DecisionResult,
    DecisionSpec,
    HugrGate,
    SpecError,
)
from hugrgate.backends.rules import RuleBackend


HERE = Path(__file__).resolve().parent
CORPUS = HERE / "workloads" / "workloads_v1.jsonl"
MANIFEST = HERE / "workloads" / "manifest.json"

REQUIRED_CATEGORIES = {
    "binary", "categorical", "ordinal", "multilabel",
    "numeric", "uncertainty", "failure",
}


def _cases() -> list[dict]:
    return [json.loads(line) for line in
            CORPUS.read_text(encoding="utf-8").splitlines() if line.strip()]


class ProbeBackend(Backend):
    """Returns a fixed in-space probe value at a fixed confidence."""

    name = "probe"

    def __init__(self, probe, confidence: float = 1.0):
        self._probe = probe
        self._confidence = confidence

    def capabilities(self):
        return {"spec_types": ["binary", "categorical", "ordinal",
                                "numeric", "multilabel"]}

    def supports(self, spec):
        return True

    def evaluate(self, state, spec, context=None):
        value = self._probe
        if spec.type == "binary":
            value = "true" if self._probe else "false"
        return DecisionResult(value=value, probability=self._confidence,
                              backend=self.name)


def _state(case: dict) -> dict:
    state = dict(case.get("state") or {})
    if case["context_length"] == "long":
        state["context_text"] = "evidence " * 400
    return state


def test_manifest_matches_corpus():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    cases = _cases()
    assert manifest["total"] == len(cases)
    assert manifest["version"] == "1.0"
    for category, count in manifest["by_category"].items():
        assert sum(1 for c in cases if c["category"] == category) == count
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), "workload ids must be unique"


def test_required_coverage():
    cases = _cases()
    assert {c["category"] for c in cases} >= REQUIRED_CATEGORIES
    assert {c["context_length"] for c in cases} == {"short", "long"}


@pytest.mark.parametrize("case", [c for c in _cases()
                                  if c["category"] not in ("failure", "uncertainty")],
                         ids=lambda c: c["id"])
def test_workload_drives_core(case):
    spec = DecisionSpec(**case["spec"])
    gate = HugrGate()
    gate.register(ProbeBackend(case["probe_value"]))
    result = gate.decide(_state(case), spec)
    expected = case["probe_value"]
    if spec.type == "binary":
        expected = "true" if expected else "false"
    assert result.value == expected
    assert result.accepted
    assert 0.0 <= result.probability <= 1.0


@pytest.mark.parametrize("case", [c for c in _cases() if c["category"] == "uncertainty"],
                         ids=lambda c: c["id"])
def test_uncertainty_probe_abstains(case):
    spec = DecisionSpec(**case["spec"])
    gate = HugrGate()
    gate.register(ProbeBackend(case["probe_value"], case["probe_confidence"]))
    policy = DecisionPolicy(**case["policy"])
    with pytest.raises(Abstention):
        gate.decide(_state(case), spec, policy)


@pytest.mark.parametrize("case", [c for c in _cases() if c["category"] == "failure"],
                         ids=lambda c: c["id"])
def test_failure_shapes(case):
    expect = case["expect"]
    if expect == "spec_error":
        with pytest.raises(SpecError):
            DecisionSpec(**case["spec"])
        return
    spec = DecisionSpec(**case["spec"])
    gate = HugrGate()
    if expect == "backend_unavailable":
        with pytest.raises(BackendUnavailable):
            gate.decide(_state(case), spec)
    elif expect == "abstention":
        gate.register(RuleBackend([]))
        with pytest.raises(Abstention):
            gate.decide(_state(case), spec)
    else:  # pragma: no cover - corpus discipline
        raise AssertionError(f"unknown failure expectation {expect!r}")
