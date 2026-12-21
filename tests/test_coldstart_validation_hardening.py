"""Daily forge 2026-12-21 — cold-start validation hardening (ROBUSTNESS).

Pre-fix holes in ColdStartRouting: prior_strength was checked with
``isinstance(..., (int, float)) and prior_strength > 0`` — bool True
passed and silently became strength 1.0, and inf passed, making
every shrunk_mean NaN (inf * fleet / inf). maiden_voyages had no
type check at all: float 2.5 and NaN passed (``n < nan`` is always
False, so NO arm was ever cold and newcomers starved), bool passed,
and a string escaped as raw TypeError instead of SpecError.
"""
import pytest

from hugrgate.adaptive.coldstart import ColdStartRouting
from hugrgate.adaptive.competence import BackendCompetenceProfiles
from hugrgate.errors import SpecError

BAD_STRENGTH = [True, False, "10", None, float("nan"), float("inf"),
                float("-inf"), 0, -1.0]
BAD_VOYAGES = [True, False, 2.5, "3", None, float("nan"),
               float("inf"), 0, -2]


@pytest.mark.parametrize("bad", BAD_STRENGTH)
def test_prior_strength_rejects_bad(bad):
    with pytest.raises(SpecError):
        ColdStartRouting(BackendCompetenceProfiles(),
                         prior_strength=bad)


@pytest.mark.parametrize("bad", BAD_VOYAGES)
def test_maiden_voyages_rejects_bad(bad):
    with pytest.raises(SpecError):
        ColdStartRouting(BackendCompetenceProfiles(),
                         maiden_voyages=bad)


def test_valid_coldstart_still_routes_newcomers_first():
    profiles = BackendCompetenceProfiles()
    for _ in range(6):
        profiles.observe("old", quality=0.9)
    routing = ColdStartRouting(profiles, prior_strength=10,
                               maiden_voyages=5)
    assert routing.cold_arms(["old", "new"]) == ["new"]
    assert routing.recommend(["old", "new"]) == "new"
    assert routing.shrunk_mean("new", ["old", "new"]) == pytest.approx(0.9)
