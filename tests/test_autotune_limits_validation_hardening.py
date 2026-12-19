"""Daily forge 2026-12-19 — autotune safety-limits hardening (ROBUSTNESS).

Pre-fix holes: SafetyLimits accepted bool max_step_fraction (True
read as a full-width 1.0 step), NaN/bool/float int fields (a NaN
max_params_per_proposal made every comparison False, silently
disabling the cap), and escaped string/complex fractions as raw
TypeError instead of UnsafeProposalError.
"""
import pytest

from hugrgate.autotune.limits import SafetyLimits
from hugrgate.errors import UnsafeProposalError

BAD_INTS = [True, 2.5, "5", None, float("nan"), float("inf"), 0, -2]
BAD_FRACTIONS = [True, "0.5", None, 1 + 2j, float("nan"),
                 float("inf"), 0.0, -0.5, 1.5]


@pytest.mark.parametrize("bad", BAD_INTS)
def test_max_params_rejects_bad(bad):
    with pytest.raises(UnsafeProposalError):
        SafetyLimits(max_params_per_proposal=bad)


@pytest.mark.parametrize("bad", BAD_INTS)
def test_max_cycles_rejects_bad(bad):
    with pytest.raises(UnsafeProposalError):
        SafetyLimits(max_cycles_per_hour=bad)


@pytest.mark.parametrize("bad", BAD_FRACTIONS)
def test_step_fraction_rejects_bad(bad):
    with pytest.raises(UnsafeProposalError):
        SafetyLimits(max_step_fraction=bad)


def test_valid_limits_accepted():
    limits = SafetyLimits(max_params_per_proposal=1, max_step_fraction=1,
                          max_cycles_per_hour=1)
    assert limits.max_step_fraction == 1
