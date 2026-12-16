"""Daily forge 2026-12-16: DecisionPolicy numeric-threshold hardening."""
from __future__ import annotations
import pytest
from hugrgate.errors import PolicyError
from hugrgate.policy import DecisionPolicy
from hugrgate.result import DecisionResult

@pytest.mark.parametrize("kw", [
    {"maximum_latency_ms": float("nan")}, {"maximum_latency_ms": float("inf")},
    {"max_cost": float("nan")}, {"max_cost": float("inf")},
    {"minimum_probability": "0.5"}, {"minimum_probability": True},
    {"minimum_probability": float("nan")}, {"review_band": ("a", "b")},
    {"review_band": (0.1, float("nan"))}, {"review_band": (True, 0.5)},
])
def test_policy_rejects_non_real_or_non_finite_thresholds(kw):
    with pytest.raises(PolicyError):
        DecisionPolicy(**kw)

def test_valid_policy_still_evaluates():
    pol = DecisionPolicy(minimum_probability=0.5, maximum_latency_ms=100,
                         max_cost=0, review_band=(0.5, 0.8))
    assert pol.evaluate(DecisionResult(value="a", probability=0.9, latency_ms=10)) == "accept"
    assert pol.evaluate(DecisionResult(value="a", probability=0.6, latency_ms=10)) == "review"
    assert pol.evaluate(DecisionResult(value="a", probability=0.9, latency_ms=500)) == "abstain"
