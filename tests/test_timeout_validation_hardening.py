"""Daily forge 2026-12-17: deadline/timeout parameter hardening.

Before this slice the only check was ``deadline_s <= 0``:
- deadline_s=inf passed and join(inf) waits forever on a hung task --
  the deadline that never fires, the exact failure a timeout exists
  to prevent. NaN escaped as a cryptic threading ValueError.
- headroom was never validated: NaN/inf headroom poisoned
  deadline_ms_for's estimate (and min() with the policy cap), and
  TimeoutBackend accepted both bad headroom and a non-finite
  explicit_deadline_ms at construction.
"""
from __future__ import annotations

import pytest

from hugrgate.errors import TimeoutError as HugrTimeoutError
from hugrgate.timeout import TimeoutBackend, deadline_ms_for, run_with_deadline


@pytest.mark.parametrize("bad", [float("nan"), float("inf"),
                                 float("-inf"), "5", True, 0, -1.0])
def test_run_with_deadline_rejects_bad_deadlines(bad):
    with pytest.raises(ValueError, match="deadline_s"):
        run_with_deadline(lambda: 42, bad)


def test_run_with_deadline_still_enforces_and_returns():
    assert run_with_deadline(lambda: 42, 5.0) == 42
    with pytest.raises(HugrTimeoutError):
        run_with_deadline(lambda: __import__("time").sleep(2), 0.05)


class _Backend:
    name = "fake"
    is_remote = False
    def estimated_latency(self):
        return 100.0
    def capabilities(self):
        return {}


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), 0, -1.5, "x"])
def test_deadline_ms_for_rejects_bad_headroom(bad):
    with pytest.raises(ValueError, match="headroom"):
        deadline_ms_for(_Backend(), None, headroom=bad)


@pytest.mark.parametrize("kw", [{"headroom": float("nan")},
                                {"explicit_deadline_ms": float("inf")},
                                {"explicit_deadline_ms": -5.0},
                                {"explicit_deadline_ms": "100"}])
def test_timeout_backend_rejects_bad_parameters(kw):
    with pytest.raises(ValueError):
        TimeoutBackend(_Backend(), **kw)


def test_timeout_backend_valid_parameters():
    tb = TimeoutBackend(_Backend(), headroom=2.0, explicit_deadline_ms=250.0)
    assert tb.deadline_ms == 250.0
    assert deadline_ms_for(_Backend(), None, headroom=2.0) == 200.0
