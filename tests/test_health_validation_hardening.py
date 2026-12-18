"""Daily forge 2026-12-18 — health monitor validation hardening (STABILITY).

Pre-fix holes: HealthMonitor validated only quarantine_threshold.
max_consecutive_failures=0 quarantined EVERY backend immediately
(0 >= 0 is True); a negative latency_target_ms drove every score to
0 (mass quarantine); NaN latency_target silently disabled the
latency factor; window/min_samples accepted anything; and record()
turned a NaN latency into 0.0 via max(0.0, nan), making a sick
backend look instant.
"""
import pytest

from hugrgate.health import HealthMonitor

BAD_INTS = [True, 1.5, "3", None, 0, -2]
BAD_TARGETS = [True, float("nan"), float("inf"), float("-inf"), "100", None, 0, -5.0]
BAD_THRESHOLDS = [True, "0.3", None, 1 + 2j]
BAD_LATENCIES = [True, float("nan"), float("inf"), float("-inf"), "5", None]


@pytest.mark.parametrize("bad", BAD_INTS)
def test_window_rejects_bad(bad):
    with pytest.raises(ValueError):
        HealthMonitor(window=bad)


@pytest.mark.parametrize("bad", BAD_INTS)
def test_max_consecutive_failures_rejects_bad(bad):
    with pytest.raises(ValueError):
        HealthMonitor(max_consecutive_failures=bad)


@pytest.mark.parametrize("bad", BAD_INTS)
def test_min_samples_rejects_bad(bad):
    with pytest.raises(ValueError):
        HealthMonitor(min_samples=bad)


@pytest.mark.parametrize("bad", BAD_TARGETS)
def test_latency_target_rejects_bad(bad):
    with pytest.raises(ValueError):
        HealthMonitor(latency_target_ms=bad)


@pytest.mark.parametrize("bad", BAD_THRESHOLDS)
def test_quarantine_threshold_rejects_bad_types(bad):
    with pytest.raises(ValueError):
        HealthMonitor(quarantine_threshold=bad)


@pytest.mark.parametrize("bad", BAD_LATENCIES)
def test_record_rejects_bad_latency(bad):
    mon = HealthMonitor()
    with pytest.raises(ValueError):
        mon.record("b", bad)


def test_valid_monitor_still_scores_and_quarantines():
    mon = HealthMonitor(window=10, max_consecutive_failures=2,
                        min_samples=1, latency_target_ms=100)
    mon.record("b", 10.0, ok=False)
    mon.record("b", 10.0, ok=False)
    assert mon.is_quarantined("b") is True
    assert mon.score("unknown") == 1.0
