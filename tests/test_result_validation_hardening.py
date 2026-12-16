"""Daily forge 2026-12-16: DecisionResult numeric-field hardening."""
from __future__ import annotations
import pytest
from hugrgate.errors import SpecError
from hugrgate.result import DecisionResult

@pytest.mark.parametrize("kw", [
    {"latency_ms": float("nan")}, {"latency_ms": float("inf")},
    {"latency_ms": True}, {"probability": True}, {"probability": "0.5"},
    {"probability": float("nan")}, {"uncertainty": "x"},
    {"uncertainty": float("inf")}, {"uncertainty": False},
])
def test_result_rejects_non_real_or_non_finite_numbers(kw):
    base = {"value": "a", "probability": 0.5}
    base.update(kw)
    with pytest.raises(SpecError):
        DecisionResult(**base)

def test_valid_results_still_accepted():
    r = DecisionResult(value="a", probability=1, uncertainty=0,
                       latency_ms=0, distribution={"a": 1.0, "b": 0.0})
    assert r.probability == 1 and "prob=1.00" in r.summarize()
    r2 = DecisionResult(value=None, probability=0.25, latency_ms=12.5)
    assert "abstained" in r2.summarize()
