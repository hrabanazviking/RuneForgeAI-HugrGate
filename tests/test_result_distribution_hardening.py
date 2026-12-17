"""Daily forge 2026-12-17: DecisionResult distribution hardening.

The 2026-12-16 forge made probability/uncertainty/latency raise
SpecError for non-numeric values, but distribution values were left
out: a string/None/complex mass escaped __post_init__ as a raw
TypeError from sum() or the bounds comparison, so callers catching
the documented SpecError contract missed it.
"""
from __future__ import annotations

import pytest

from hugrgate.errors import SpecError
from hugrgate.result import DecisionResult


@pytest.mark.parametrize("dist", [
    {"a": "0.5", "b": 0.5}, {"a": None, "b": 1.0},
    {"a": 0.5, "b": "x"}, {"a": complex(0.5, 0.0), "b": 0.5},
    {"a": float("nan"), "b": 1.0},
])
def test_result_rejects_non_real_distribution_values(dist):
    with pytest.raises(SpecError):
        DecisionResult(value="a", probability=0.5, distribution=dist)


def test_valid_distributions_still_accepted():
    r = DecisionResult(value="a", probability=0.5,
                       distribution={"a": 0.5, "b": 0.5})
    assert r.distribution["a"] == 0.5
    r2 = DecisionResult(value=["a", "b"], probability=0.5,
                        distribution={"a": 0.5, "b": 0.5})
    assert r2.value == ["a", "b"]  # multilabel path unchanged
