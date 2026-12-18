"""Daily forge 2026-12-18 — backpressure numeric validation hardening.

Pre-fix holes: TokenBucket accepted NaN refill_per_second (``nan <= 0``
is False), which poisoned the token count to NaN on first refill so
take() silently returned False forever; inf refill passed too. bool
passed every isinstance(int) check (capacity=True == 1), and take() /
retry_after_s() accepted float/bool/NaN counts.
"""
import math

import pytest

from hugrgate.backpressure import BackpressureEngine, TokenBucket
from hugrgate.errors import BackpressureError

BAD_COUNTS = [True, False, 1.5, 2.0, "2", None]
BAD_RATES = [True, float("nan"), float("inf"), float("-inf"), "2", None, 0, -1.0]


@pytest.mark.parametrize("bad", BAD_COUNTS)
def test_bucket_capacity_rejects_non_int_and_bool(bad):
    with pytest.raises(BackpressureError):
        TokenBucket(capacity=bad, refill_per_second=1.0)


@pytest.mark.parametrize("bad", BAD_RATES)
def test_bucket_refill_rejects_bool_nonfinite_and_nonreal(bad):
    with pytest.raises(BackpressureError):
        TokenBucket(capacity=2, refill_per_second=bad)


def test_bucket_nan_refill_would_have_wedged_bucket():
    # Regression shape: with NaN refill the old bucket's token count
    # became NaN and take() returned False forever, silently.
    with pytest.raises(BackpressureError):
        TokenBucket(capacity=2, refill_per_second=math.nan)


def test_bucket_valid_int_refill_still_works():
    bucket = TokenBucket(capacity=2, refill_per_second=5)
    assert bucket.take()
    assert bucket.take()
    assert not bucket.take()


@pytest.mark.parametrize("bad", BAD_COUNTS + [0, -1, float("nan")])
def test_bucket_take_rejects_bad_n(bad):
    bucket = TokenBucket(capacity=3, refill_per_second=10.0)
    with pytest.raises(BackpressureError):
        bucket.take(bad)


@pytest.mark.parametrize("bad", BAD_COUNTS + [0, -1, float("nan")])
def test_bucket_retry_after_rejects_bad_n(bad):
    bucket = TokenBucket(capacity=3, refill_per_second=10.0)
    with pytest.raises(BackpressureError):
        bucket.retry_after_s(bad)


@pytest.mark.parametrize("bad", BAD_COUNTS + [0, -3])
def test_engine_max_inflight_rejects_bad(bad):
    with pytest.raises(BackpressureError):
        BackpressureEngine(max_inflight=bad)


@pytest.mark.parametrize("bad", [b for b in BAD_RATES if b is not None and b not in (0, -1.0)])  # None = no rate limit, valid
def test_engine_rate_rejects_bad(bad):
    with pytest.raises(BackpressureError):
        BackpressureEngine(max_inflight=4, rate_per_second=bad)


@pytest.mark.parametrize("bad", [b for b in BAD_COUNTS if b is not None] + [0, -1])  # None = default burst, valid
def test_engine_burst_capacity_rejects_bad(bad):
    with pytest.raises(BackpressureError):
        BackpressureEngine(max_inflight=4, rate_per_second=10.0,
                           burst_capacity=bad)


def test_engine_valid_rate_configuration_still_admits():
    engine = BackpressureEngine(max_inflight=2, rate_per_second=100.0,
                                burst_capacity=2)
    lease = engine.lease()
    lease.release()
    assert engine.stats()["admitted_total"] == 1
