"""Daily forge 2026-12-17: CircuitBreaker parameter hardening.

Before this slice, CircuitBreaker checked only ``< 1`` comparisons:
- reset_timeout_s was never validated: NaN made _maybe_half_open's
  elapsed >= timeout comparison always False, so an open breaker
  NEVER half-opened again (stuck open forever); a negative timeout
  half-opened instantly, defeating the backoff; inf likewise never.
- failure_threshold=2.5 / True and half_open_max_probes=1.5 passed
  the ``< 1`` checks despite being declared int.
- CircuitRegistry stored bad defaults unvalidated; they exploded
  only lazily on the first get() for some backend.
"""
from __future__ import annotations

import pytest

from hugrgate.circuit import CircuitBreaker, CircuitRegistry


@pytest.mark.parametrize("kw", [
    {"failure_threshold": 0}, {"failure_threshold": 2.5},
    {"failure_threshold": True}, {"failure_threshold": "5"},
    {"reset_timeout_s": float("nan")}, {"reset_timeout_s": float("inf")},
    {"reset_timeout_s": -1.0}, {"reset_timeout_s": "30"},
    {"reset_timeout_s": True},
    {"half_open_max_probes": 0}, {"half_open_max_probes": 1.5},
    {"half_open_max_probes": False},
])
def test_breaker_rejects_bad_parameters(kw):
    with pytest.raises(ValueError):
        CircuitBreaker("b", **kw)


def test_registry_rejects_bad_defaults_eagerly():
    with pytest.raises(ValueError):
        CircuitRegistry(reset_timeout_s=float("nan"))
    with pytest.raises(ValueError):
        CircuitRegistry(failure_threshold=0)


def test_valid_breaker_still_opens_and_half_opens():
    now = [1000.0]
    b = CircuitBreaker("b", failure_threshold=2, reset_timeout_s=10.0,
                       clock=lambda: now[0])
    b.record_failure(); b.record_failure()
    assert b.state == "open"
    assert not b.allow()
    now[0] += 11.0
    assert b.allow()  # half-open probe permitted after the timeout
    b2 = CircuitBreaker("z", reset_timeout_s=0)
    assert b2.reset_timeout_s == 0  # zero is a legitimate immediate retry
