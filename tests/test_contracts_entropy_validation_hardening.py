"""Daily forge 2026-12-20 — contracts entropy hardening (ACCURACY).

contracts/distributions.shannon_entropy (nats twin of the ensemble
function hardened 2026-12-19) had the same silent-skip behaviour:
negative masses were skipped, >1 masses folded in (entropy -1.386
for {2.0}), NaN silently contributed 0, and string masses escaped
as a raw TypeError. Its results feed DistributionContract
min_entropy/max_entropy checks, so a malformed distribution could
pass an entropy bound it should fail. Zero masses stay tolerated;
malformed masses now raise ContractError.
"""
import math

import pytest

from hugrgate.contracts.distributions import shannon_entropy
from hugrgate.errors import ContractError

BAD_DISTS = [
    {"a": float("nan"), "b": 1.0},
    {"a": float("inf")},
    {"a": float("-inf")},
    {"a": -0.5, "b": 1.5},
    {"a": 2.0},
    {"a": True, "b": 0.0},
    {"a": "0.5"},
    {"a": None},
    {"a": 1 + 2j},
]


@pytest.mark.parametrize("dist", BAD_DISTS)
def test_contracts_entropy_rejects_malformed_masses(dist):
    with pytest.raises(ContractError):
        shannon_entropy(dist)


def test_valid_distributions_unchanged():
    assert shannon_entropy({"a": 1.0, "b": 0.0}) == pytest.approx(0.0)
    assert shannon_entropy({k: 0.25 for k in "abcd"}) == pytest.approx(math.log(4))
    assert shannon_entropy({"a": 0.5, "b": 0.5, "c": 0.0}) == pytest.approx(math.log(2))
    assert shannon_entropy({}) == 0.0
