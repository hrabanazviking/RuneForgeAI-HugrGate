"""Daily forge 2026-12-18 — cache TTL/max_size validation hardening.

Pre-fix holes: DecisionCache and ZeroCopyCache accepted NaN
ttl_seconds (``nan <= 0`` is False). Entries then got
expires_at = monotonic() + nan = nan, and ``expires_at <= monotonic()``
is False for NaN — so entries NEVER expired. inf TTL had the same
immortal-entry effect, bool max_size passed as 1, float max_size
passed in DecisionCache, and string values escaped as raw TypeError
instead of the modules' config errors.
"""
import pytest

from hugrgate.cache import DecisionCache
from hugrgate.errors import CacheConfigError, ZeroCopyError
from hugrgate.zerocopy import ZeroCopyCache

BAD_TTLS = [True, float("nan"), float("inf"), float("-inf"), "300", None, 0, -1.0]
BAD_SIZES = [True, False, 2.5, "10", None, 0, -3]


@pytest.mark.parametrize("bad", BAD_TTLS)
def test_decision_cache_ttl_rejects_bad(bad):
    with pytest.raises(CacheConfigError):
        DecisionCache(ttl_seconds=bad)


@pytest.mark.parametrize("bad", BAD_SIZES)
def test_decision_cache_max_size_rejects_bad(bad):
    with pytest.raises(CacheConfigError):
        DecisionCache(max_size=bad)


@pytest.mark.parametrize("bad", BAD_TTLS)
def test_zerocopy_cache_ttl_rejects_bad(bad):
    with pytest.raises(ZeroCopyError):
        ZeroCopyCache(ttl_seconds=bad)


@pytest.mark.parametrize("bad", BAD_SIZES)
def test_zerocopy_cache_max_size_rejects_bad(bad):
    with pytest.raises(ZeroCopyError):
        ZeroCopyCache(max_size=bad)


def test_valid_configurations_still_work():
    cache = DecisionCache(ttl_seconds=60, max_size=10)
    assert cache.ttl_seconds == 60
    zc = ZeroCopyCache(ttl_seconds=0.5, max_size=1)
    assert zc.max_size == 1
