"""Daily forge 2026-12-20 — human-review validation hardening (ROBUSTNESS).

ReviewItem only checked ``sla_s <= 0``: NaN passed (comparison False)
and inf passed, so is_overdue() could never return True — an item
parked for a human with a malformed SLA never timed out, never
escalated, and sat in the queue forever. Bool read as 1.0s and string
SLAs escaped as raw TypeError. sla_s must now be a real, finite
number > 0 and enqueued_at a real, finite number (ValueError, the
module's pinned type).
"""
import pytest

from hugrgate.agents.human_review import ReviewItem

BAD_SLA = [float("nan"), float("inf"), float("-inf"), 0, -5.0, True, "60", None, 1 + 2j]


def _item(**kw):
    base = dict(item_id="r1", ticket_id="t1", agent_id="a1", summary="s")
    base.update(kw)
    return ReviewItem(**base)


@pytest.mark.parametrize("bad", BAD_SLA)
def test_review_item_rejects_malformed_sla(bad):
    with pytest.raises(ValueError):
        _item(sla_s=bad)


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), "0", True, None])
def test_review_item_rejects_malformed_enqueued_at(bad):
    with pytest.raises(ValueError):
        _item(enqueued_at=bad)


def test_valid_item_overdue_behaviour_unchanged():
    it = _item(sla_s=60.0, enqueued_at=100.0)
    assert it.is_overdue(159.0) is False
    assert it.is_overdue(161.0) is True
    assert _item(sla_s=1).sla_s == 1.0  # int SLA is a real number
