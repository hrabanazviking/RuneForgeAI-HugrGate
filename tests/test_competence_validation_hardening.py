"""Daily forge 2026-12-21 — competence validation hardening (ROBUSTNESS/ACCURACY).

Pre-fix holes in hugrgate.adaptive.competence:
- observe() checked latency_ms/cost with plain ``< 0``: NaN passed
  (comparison False) and permanently poisoned latency_sum/cost_sum
  to NaN; inf cost passed; bool quality counted as a perfect 1.0;
  string latency escaped as raw TypeError instead of SpecError.
- wilson_lower_bound accepted bool/float counts, NaN successes
  (silently 0.0), NaN or negative z (negative z inverts the
  interval's meaning), and escaped string z as raw TypeError. Its
  result orders BackendCompetenceProfiles.ranked(), so malformed
  inputs silently corrupted the exploitation-safe ordering.
- CompetenceProfile.__post_init__ used plain ``< 0`` checks: NaN /
  float / bool attempts passed, and the quality/latency/cost sums
  were not validated at all (NaN sum -> NaN means forever; string
  sum crashed mean_quality with raw TypeError).
- BackendCompetenceProfiles success_threshold accepted bool True
  and escaped strings as raw TypeError.
"""
import pytest

from hugrgate.adaptive.competence import (
    BackendCompetenceProfiles,
    CompetenceProfile,
    wilson_lower_bound,
)
from hugrgate.errors import SpecError

BAD_COUNTS = [True, False, 2.5, "3", None, float("nan"), float("inf"), -1]
BAD_SUMS = [True, "1.0", None, float("nan"), float("inf"),
            float("-inf"), -0.5]
BAD_Z = [True, "1.96", None, float("nan"), float("inf"), 0, -1.96]


@pytest.mark.parametrize("bad", BAD_COUNTS)
def test_wilson_rejects_bad_counts(bad):
    with pytest.raises(SpecError):
        wilson_lower_bound(bad, 10)
    with pytest.raises(SpecError):
        wilson_lower_bound(5, bad)


@pytest.mark.parametrize("bad", BAD_Z)
def test_wilson_rejects_bad_z(bad):
    with pytest.raises(SpecError):
        wilson_lower_bound(5, 10, z=bad)


def test_wilson_valid_unchanged():
    assert wilson_lower_bound(0, 0) == 0.0
    assert 0.0 < wilson_lower_bound(10, 10) < 1.0
    assert wilson_lower_bound(5, 10) == pytest.approx(0.236, abs=0.01)


@pytest.mark.parametrize("field", ["attempts", "successes"])
@pytest.mark.parametrize("bad", BAD_COUNTS)
def test_profile_rejects_bad_counts(field, bad):
    with pytest.raises(SpecError):
        CompetenceProfile(backend="b", **{field: bad})


@pytest.mark.parametrize("field", ["quality_sum", "latency_sum_ms",
                                     "cost_sum"])
@pytest.mark.parametrize("bad", BAD_SUMS)
def test_profile_rejects_bad_sums(field, bad):
    with pytest.raises(SpecError):
        CompetenceProfile(backend="b", attempts=1, **{field: bad})


def test_profile_valid_accepted():
    profile = CompetenceProfile(backend="b", attempts=4, successes=3,
                                quality_sum=3.0, latency_sum_ms=40.0,
                                cost_sum=2)
    assert profile.mean_quality == 0.75
    assert profile.mean_cost == 0.5


@pytest.mark.parametrize("bad", [True, "0.7", None, float("nan"),
                                   float("inf"), 0, -0.1, 1.5])
def test_threshold_rejects_bad(bad):
    with pytest.raises(SpecError):
        BackendCompetenceProfiles(success_threshold=bad)


@pytest.mark.parametrize("kwargs", [
    {"quality": float("nan")}, {"quality": float("inf")},
    {"quality": True}, {"quality": "0.5"}, {"quality": None},
    {"quality": 0.5, "latency_ms": float("nan")},
    {"quality": 0.5, "latency_ms": float("inf")},
    {"quality": 0.5, "latency_ms": "5"},
    {"quality": 0.5, "latency_ms": True},
    {"quality": 0.5, "cost": float("nan")},
    {"quality": 0.5, "cost": float("-inf")},
    {"quality": 0.5, "cost": "1"},
    {"quality": 0.5, "cost": -1},
])
def test_observe_rejects_bad(kwargs):
    profiles = BackendCompetenceProfiles()
    with pytest.raises(SpecError):
        profiles.observe("b1", **kwargs)
    assert len(profiles) == 0  # nothing folded in on a rejected call


def test_observe_valid_still_folds():
    profiles = BackendCompetenceProfiles()
    profile = profiles.observe("b1", quality=0.9, latency_ms=12,
                               cost=0.5)
    assert profile.attempts == 1 and profile.successes == 1
    assert profile.mean_latency_ms == 12.0
