"""Daily forge 2026-12-18 — drift monitor validation hardening (ACCURACY).

Pre-fix holes: DriftMonitor left min_live_samples unvalidated (a
negative or NaN value silently disabled the small-window guard, so
drift alerts could fire on a handful of samples); n_bins accepted
floats (crashing _histogram with a raw TypeError) and bools;
threshold arguments accepted bools and non-reals (raw TypeError from
the chained comparison); and NaN confidences crashed int() inside
_histogram with a cryptic message in window mode while streaming
mode stored them silently.
"""
import pytest

from hugrgate.drift import DriftMonitor, population_stability_index

BAD_COUNTS = [True, 2.5, "10", None, 0, -3]
BAD_THRESHOLDS = [True, "0.2", None, 1 + 2j]
BAD_CONFIDENCES = [True, float("nan"), float("inf"), float("-inf"), "0.9", None, 1 + 2j]


@pytest.mark.parametrize("bad", BAD_COUNTS)
def test_n_bins_rejects_bad(bad):
    with pytest.raises(ValueError):
        DriftMonitor(n_bins=bad)


@pytest.mark.parametrize("bad", BAD_COUNTS)
def test_min_live_samples_rejects_bad(bad):
    with pytest.raises(ValueError):
        DriftMonitor(min_live_samples=bad)


@pytest.mark.parametrize("bad", BAD_THRESHOLDS)
def test_thresholds_reject_nonreal_and_bool(bad):
    with pytest.raises(ValueError):
        DriftMonitor(alert_threshold=bad)
    with pytest.raises(ValueError):
        DriftMonitor(watch_threshold=bad)


@pytest.mark.parametrize("bad", BAD_CONFIDENCES)
def test_fit_reference_rejects_bad_confidences(bad):
    mon = DriftMonitor()
    with pytest.raises(ValueError):
        mon.fit_reference([0.5, bad, 0.7])


@pytest.mark.parametrize("bad", BAD_CONFIDENCES)
def test_observe_window_rejects_bad_confidences(bad):
    mon = DriftMonitor(min_live_samples=1)
    mon.fit_reference([0.5, 0.6, 0.7])
    with pytest.raises(ValueError):
        mon.observe([0.5, bad])


@pytest.mark.parametrize("bad", BAD_CONFIDENCES)
def test_streaming_observe_rejects_bad_confidence(bad):
    mon = DriftMonitor()
    with pytest.raises(ValueError):
        mon.observe("label", bad)


@pytest.mark.parametrize("bad", BAD_CONFIDENCES + [-0.1])
def test_psi_rejects_bad_masses(bad):
    with pytest.raises(ValueError):
        population_stability_index([0.5, bad], [0.5, 0.5])


def test_valid_monitor_still_alerts_on_real_drift():
    mon = DriftMonitor(min_live_samples=5)
    mon.fit_reference([0.9] * 20)
    report = mon.observe([0.1] * 20)
    assert report is not None
    assert report.alert is True
    mon2 = DriftMonitor()
    for i in range(12):
        mon2.observe("a" if i < 6 else "b", 0.9)
    assert mon2.stream_count() == 12
