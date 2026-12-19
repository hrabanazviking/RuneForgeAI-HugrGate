"""Daily forge 2026-12-19 — ensemble entropy hardening (ACCURACY).

Decision on the 2026-12-18 backlog question (tolerant by design or
accuracy hole?): an accuracy hole. ensemble/base.shannon_entropy
silently skipped NaN/negative masses and folded >1 masses in,
returning negative "entropy" (-0.877 for {-0.5, 1.5}, -2.0 for
{2.0}) that flowed into DecisionResult uncertainty via
normalized_entropy in averaging/blending/stacking/moe/voting.
Zero masses stay tolerated (sparse distributions are legitimate);
malformed masses now raise PolicyError.
"""
import math

import pytest

from hugrgate.ensemble.base import normalized_entropy, shannon_entropy
from hugrgate.errors import PolicyError

BAD_DISTS = [
    {"a": float("nan"), "b": 1.0},
    {"a": float("inf")},
    {"a": -0.5, "b": 1.5},
    {"a": 2.0},
    {"a": True, "b": 0.0},
    {"a": "0.5"},
    {"a": None},
    {"a": 1 + 2j},
]


@pytest.mark.parametrize("dist", BAD_DISTS)
def test_entropy_rejects_malformed_masses(dist):
    with pytest.raises(PolicyError):
        shannon_entropy(dist)


def test_normalized_entropy_rejects_malformed_masses():
    with pytest.raises(PolicyError):
        normalized_entropy({"a": -0.5, "b": 1.5})


def test_valid_distributions_unchanged():
    assert shannon_entropy({"a": 1.0}) == 0.0
    assert shannon_entropy({"a": 0.5, "b": 0.5}) == 1.0
    assert shannon_entropy({"a": 0.5, "b": 0.5, "c": 0.0}) == 1.0
    assert normalized_entropy({"a": 0.5, "b": 0.5}) == 1.0
    assert math.isclose(shannon_entropy({"a": 0.25, "b": 0.75}),
                        0.8112781244591328)
