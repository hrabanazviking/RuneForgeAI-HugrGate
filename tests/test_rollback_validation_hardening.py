"""Daily forge 2026-12-19 — router rollback cap hardening (STABILITY).

Pre-fix holes: RouterRollback accepted bool/float/NaN
max_checkpoints (NaN made the trim loop's len > NaN always False, so
checkpoints accumulated without bound — a slow leak).
"""
import pytest

from hugrgate.adaptive.rollback import RouterRollback
from hugrgate.errors import SpecError

BAD = [True, 2.5, "20", None, float("nan"), float("inf"), 0, -1]


@pytest.mark.parametrize("bad", BAD)
def test_max_checkpoints_rejects_bad(bad):
    with pytest.raises(SpecError):
        RouterRollback(max_checkpoints=bad)


def test_valid_cap_accepted():
    assert RouterRollback(max_checkpoints=1).max_checkpoints == 1
