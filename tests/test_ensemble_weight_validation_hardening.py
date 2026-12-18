"""Daily forge 2026-12-18 — ensemble weight validation hardening (ACCURACY).

Pre-fix holes: collect_votes and batch_collect_votes took member
weights via float(weights.get(name, 0.0)) with no validation — the
Ensemble API normalizes eagerly, but these public collectors did not.
A NaN weight poisoned every combiner total (nan <= 0 is False, so
the positivity guard passed) and surfaced as a late, confusing
failure; a negative weight silently INVERTED that member's ballot in
soft voting; a string weight escaped as raw ValueError from float().
normalize_weights also accepted bool weights as 0/1.
"""
import pytest
from ensemble_fakes import CAT_SPEC, ConstantBackend

from hugrgate.ensemble.base import collect_votes, normalize_weights
from hugrgate.ensemble.batch import batch_collect_votes
from hugrgate.errors import PolicyError

ALPHA = {"alpha": 0.7, "beta": 0.2, "gamma": 0.1}
BAD_WEIGHTS = [True, float("nan"), float("inf"), float("-inf"), "1", None, -0.5, 1 + 2j]


def _members():
    return [ConstantBackend("a", "alpha", ALPHA),
            ConstantBackend("b", "beta", {"alpha": 0.2, "beta": 0.6, "gamma": 0.2})]


@pytest.mark.parametrize("bad", BAD_WEIGHTS)
def test_collect_votes_rejects_bad_weight(bad):
    with pytest.raises(PolicyError):
        collect_votes(_members(), {"x": 1}, CAT_SPEC(),
                      weights={"a": bad, "b": 1.0})


@pytest.mark.parametrize("bad", BAD_WEIGHTS)
def test_batch_collect_votes_rejects_bad_weight(bad):
    with pytest.raises(PolicyError):
        batch_collect_votes(_members(), [{"x": 1}], CAT_SPEC(),
                            weights={"a": bad, "b": 1.0})


@pytest.mark.parametrize("bad", BAD_WEIGHTS)
def test_normalize_weights_rejects_bad(bad):
    with pytest.raises(PolicyError):
        normalize_weights({"a": bad, "b": 1.0}, ["a", "b"])


@pytest.mark.parametrize("bad", [True, 1.5, "2", None, 0, -1])
def test_collect_votes_rejects_bad_min_members(bad):
    with pytest.raises(PolicyError):
        collect_votes(_members(), {"x": 1}, CAT_SPEC(), min_members=bad)


def test_valid_weights_still_collect():
    votes = collect_votes(_members(), {"x": 1}, CAT_SPEC(),
                          weights={"a": 2, "b": 1})
    usable = [v for v in votes if not v.skipped]
    assert [v.weight for v in usable] == [2.0, 1.0]
