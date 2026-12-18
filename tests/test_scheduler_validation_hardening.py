"""Daily forge 2026-12-18 — scheduler validation hardening (STABILITY).

Pre-fix holes: SchedulerConfig and AdaptiveBatchController accepted
NaN/inf time values (``nan <= 0`` is False). A NaN target latency
made every AIMD comparison False, so the controller only ever grew
the batch and never backed off; NaN batch_window_s/starvation
horizon poisoned batching and priority aging; bool passed every
isinstance(int) knob. observe() also accepted NaN latency as signal.
"""
import pytest

from hugrgate.errors import SchedulerError
from hugrgate.scheduler import (
    AdaptiveBatchController,
    SchedulerConfig,
    ThreadPoolBatchExecutor,
)

BAD_TIMES = [True, float("nan"), float("inf"), float("-inf"), "1", None, 0, -0.5]
BAD_INTS = [True, 1.5, "4", None, 0, -2]


@pytest.mark.parametrize("field", ["batch_window_s", "shutdown_timeout_s",
                                   "target_batch_latency_s", "starvation_horizon_s"])
@pytest.mark.parametrize("bad", BAD_TIMES)
def test_config_time_fields_reject_bad(field, bad):
    with pytest.raises(SchedulerError):
        SchedulerConfig(**{field: bad})


@pytest.mark.parametrize("field", ["max_batch_size", "max_queue_depth",
                                   "max_workers", "min_batch_size"])
@pytest.mark.parametrize("bad", BAD_INTS)
def test_config_int_fields_reject_bad(field, bad):
    with pytest.raises(SchedulerError):
        SchedulerConfig(**{field: bad})


@pytest.mark.parametrize("bad", BAD_TIMES)
def test_aimd_target_latency_rejects_bad(bad):
    with pytest.raises(SchedulerError):
        AdaptiveBatchController(target_latency_s=bad)


@pytest.mark.parametrize("bad", [True, 1.5, "4", None, 0, -2])
def test_aimd_int_fields_reject_bad(bad):
    with pytest.raises(SchedulerError):
        AdaptiveBatchController(min_batch_size=bad)
    with pytest.raises(SchedulerError):
        AdaptiveBatchController(additive_increase=bad)


@pytest.mark.parametrize("bad", [True, float("nan"), float("inf"), "x", None, -0.1])
def test_aimd_observe_rejects_bad_latency(bad):
    ctl = AdaptiveBatchController()
    with pytest.raises(SchedulerError):
        ctl.observe(bad, 1)


@pytest.mark.parametrize("bad", BAD_INTS)
def test_executor_max_workers_rejects_bad(bad):
    with pytest.raises(SchedulerError):
        ThreadPoolBatchExecutor(max_workers=bad)


def test_valid_configs_still_work():
    cfg = SchedulerConfig(max_batch_size=16, batch_window_s=1, adaptive=True)
    assert cfg.max_batch_size == 16
    ctl = AdaptiveBatchController(min_batch_size=1, max_batch_size=4,
                                  target_latency_s=0.05)
    assert ctl.observe(0.01, 1) >= 1
    ex = ThreadPoolBatchExecutor(max_workers=2)
    assert ex is not None
