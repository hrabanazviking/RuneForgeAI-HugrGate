"""Daily forge 2026-12-18 — threshold numeric validation hardening.

Pre-fix holes: NumericBand accepted NaN lo/hi (``nan > nan`` is False,
so the lo<=hi check passed) — such a band contains nothing, so
classify_numeric_band returned None for every value and
apply_thresholds abstained with the misleading 'falls in no defined
band' reason. String/complex bounds escaped as raw TypeError instead
of PolicyError, and bool thresholds passed as 0/1 in ThresholdConfig.
"""
import pytest

from hugrgate.errors import PolicyError
from hugrgate.threshold import NumericBand, ThresholdConfig

BAD_BOUNDS = [True, False, float("nan"), float("inf"), float("-inf"),
              "0", None, 1 + 2j]
BAD_PROBS = [True, False, float("nan"), float("inf"), "0.5", None, 1 + 2j,
             -0.1, 1.1]


@pytest.mark.parametrize("bad", BAD_BOUNDS)
def test_band_lo_rejects_bad(bad):
    with pytest.raises(PolicyError):
        NumericBand(name="b", lo=bad, hi=10.0)


@pytest.mark.parametrize("bad", BAD_BOUNDS)
def test_band_hi_rejects_bad(bad):
    with pytest.raises(PolicyError):
        NumericBand(name="b", lo=0.0, hi=bad)


@pytest.mark.parametrize("bad", BAD_PROBS)
def test_band_min_probability_rejects_bad(bad):
    with pytest.raises(PolicyError):
        NumericBand(name="b", lo=0.0, hi=1.0, min_probability=bad)


def test_band_nan_bounds_would_have_matched_nothing():
    with pytest.raises(PolicyError):
        NumericBand(name="b", lo=float("nan"), hi=float("nan"))


def test_band_valid_int_bounds_still_work():
    band = NumericBand(name="normal", lo=0, hi=10, min_probability=1)
    assert band.contains(10)
    assert band.contains(0)


@pytest.mark.parametrize("bad", BAD_PROBS)
def test_config_per_option_rejects_bad(bad):
    with pytest.raises(PolicyError):
        ThresholdConfig(per_option={"escalate": bad})


@pytest.mark.parametrize("bad", [b for b in BAD_PROBS if b is not None])  # None = unset, valid
def test_config_global_minimum_rejects_bad(bad):
    with pytest.raises(PolicyError):
        ThresholdConfig(global_minimum=bad)


@pytest.mark.parametrize("bad", BAD_PROBS)
def test_config_ordinal_minimum_rejects_bad(bad):
    with pytest.raises(PolicyError):
        ThresholdConfig(ordinal_minimum=("moderate", bad))


def test_config_valid_values_still_work():
    cfg = ThresholdConfig(per_option={"escalate": 1},
                          ordinal_minimum=("moderate", 0.5),
                          global_minimum=0)
    assert cfg.per_option["escalate"] == 1
