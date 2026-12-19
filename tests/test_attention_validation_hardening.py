"""Daily forge 2026-12-19 — attention validation hardening (ROBUSTNESS).

Pre-fix holes: AttentionConfig's ``< 0`` weight checks accepted NaN
(one NaN weight made every score NaN, so heap ordering was
meaningless) and inf weights, bool/float max_items, and escaped
string weights as raw TypeError. AttentionItem accepted bool signals
and escaped string/complex signals as raw TypeError.
"""
import pytest

from hugrgate.agents.attention import (
    AttentionConfig,
    AttentionItem,
    AttentionPrioritizer,
)

BAD_WEIGHTS = [True, float("nan"), float("inf"), float("-inf"),
               "2", None, 1 + 2j, -1.0]
BAD_MAX_ITEMS = [True, 2.5, "256", None, float("nan"), 0, -3]
BAD_SIGNALS = [True, "0.5", None, 1 + 2j, -0.1, 1.5,
               float("nan"), float("inf")]


@pytest.mark.parametrize("field", ["w_priority", "w_urgency",
                                     "w_novelty", "w_cost"])
@pytest.mark.parametrize("bad", BAD_WEIGHTS)
def test_config_weights_reject_bad(field, bad):
    with pytest.raises(ValueError):
        AttentionConfig(**{field: bad})


@pytest.mark.parametrize("bad", BAD_MAX_ITEMS)
def test_config_max_items_rejects_bad(bad):
    with pytest.raises(ValueError):
        AttentionConfig(max_items=bad)


@pytest.mark.parametrize("field", ["urgency", "novelty", "cost"])
@pytest.mark.parametrize("bad", BAD_SIGNALS)
def test_item_signals_reject_bad(field, bad):
    with pytest.raises(ValueError):
        AttentionItem(item_id="i", topic="t", **{field: bad})


def test_valid_prioritizer_still_orders_by_score():
    prio = AttentionPrioritizer(AttentionConfig(max_items=2))
    low = AttentionItem(item_id="low", topic="t", urgency=0.0)
    high = AttentionItem(item_id="high", topic="t", urgency=1.0)
    prio.push(low)
    prio.push(high)
    assert prio.pop().item_id == "high"
    assert prio.pop().item_id == "low"


def test_zero_weights_are_valid():
    cfg = AttentionConfig(w_priority=0, w_urgency=0.0, w_novelty=0,
                          w_cost=0.0, max_items=1)
    assert cfg.max_items == 1
