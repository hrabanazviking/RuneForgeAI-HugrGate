"""Daily forge 2026-12-19 — escalation cooldown hardening (ROBUSTNESS).

Pre-fix holes: EscalationPolicy accepted NaN cooldown_s (now-last <
NaN is always False, so the cooldown NEVER applied and tickets could
re-escalate in a hot loop), inf cooldown_s (cooldown never expires),
bool cooldown, and escaped strings as raw TypeError.
"""
import pytest

from hugrgate.agents.escalation import EscalationPolicy

BAD = [True, float("nan"), float("inf"), float("-inf"), "30", None,
       1 + 2j, -1.0]


@pytest.mark.parametrize("bad", BAD)
def test_cooldown_rejects_bad(bad):
    with pytest.raises(ValueError):
        EscalationPolicy(cooldown_s=bad)


def test_valid_cooldowns_accepted():
    assert EscalationPolicy(cooldown_s=0).cooldown_s == 0
    assert EscalationPolicy(cooldown_s=30.0).cooldown_s == 30.0
