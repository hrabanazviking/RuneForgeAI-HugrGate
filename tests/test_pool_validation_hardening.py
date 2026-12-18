"""Daily forge 2026-12-18 — resource pool validation hardening.

Pre-fix holes: ResourcePool accepted NaN/inf timeouts
(``nan <= 0`` is False). NaN idle_timeout_s made the idle-reap
comparison always False (resources never reaped — a slow leak),
inf acquire_timeout_s meant wait-forever, and bool sizes/timeouts
passed the isinstance checks as 0/1.
"""
import pytest

from hugrgate.errors import PoolError
from hugrgate.pool import ResourcePool

BAD_TIMEOUTS = [True, float("nan"), float("inf"), float("-inf"), "60", None, 0, -1.0]
BAD_SIZES = [( "min_size", True), ("min_size", 1.5), ("min_size", "1"), ("min_size", -1),
             ("max_size", True), ("max_size", 2.5), ("max_size", "8"), ("max_size", 0)]


@pytest.mark.parametrize("kw", ["idle_timeout_s", "max_lifetime_s", "acquire_timeout_s"])
@pytest.mark.parametrize("bad", BAD_TIMEOUTS)
def test_pool_timeouts_reject_bad(kw, bad):
    with pytest.raises(PoolError):
        ResourcePool(object, **{kw: bad})


@pytest.mark.parametrize("label,bad", BAD_SIZES)
def test_pool_sizes_reject_bad(label, bad):
    with pytest.raises(PoolError):
        ResourcePool(object, **{label: bad})


def test_pool_valid_config_still_works():
    pool = ResourcePool(object, min_size=0, max_size=2, idle_timeout_s=60,
                        max_lifetime_s=3600.0, acquire_timeout_s=10)
    with pool.acquire() as handle:
        assert handle.resource is not None


@pytest.mark.parametrize("bad", [b for b in BAD_TIMEOUTS if b is not None])  # None = use pool default, valid
def test_pool_acquire_timeout_rejects_bad(bad):
    pool = ResourcePool(object, min_size=0, max_size=1)
    with pytest.raises(PoolError):
        pool.acquire(timeout=bad)
