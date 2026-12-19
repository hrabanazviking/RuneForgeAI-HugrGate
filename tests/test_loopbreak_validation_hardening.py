"""Daily forge 2026-12-19 — loop breaker depth hardening (STABILITY).

Pre-fix holes: LoopBreaker accepted NaN max_depth (len(stack) >= NaN
is always False, so the depth breaker NEVER tripped) and float
max_depth; bool was caught only incidentally by the < 2 check.
"""
import pytest

from hugrgate.agents.loopbreak import LoopBreaker

BAD = [True, False, 2.5, "16", None, float("nan"), float("inf"), 0, 1, -3]


@pytest.mark.parametrize("bad", BAD)
def test_max_depth_rejects_bad(bad):
    with pytest.raises(ValueError):
        LoopBreaker(max_depth=bad)


def test_valid_depth_accepted():
    assert LoopBreaker(max_depth=2).max_depth == 2
