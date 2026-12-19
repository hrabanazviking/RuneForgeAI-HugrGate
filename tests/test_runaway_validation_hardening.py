"""Daily forge 2026-12-19 — runaway guard validation hardening (STABILITY).

Pre-fix holes: RunawayLimits' ``< 1`` checks accepted NaN ceilings
(usage > NaN is always False, so a runaway ticket was NEVER stopped),
bool/float ceilings, and escaped string ceilings as raw TypeError.
RunawayGuard.consume() accepted float/bool charges and a NaN charge
would have poisoned the ticket's counter to NaN permanently.
"""
import pytest

from hugrgate.agents.runaway import RunawayGuard, RunawayLimits
from hugrgate.agents.types import AgentTicket
from hugrgate.errors import AgentRunaway


def _ticket(tid="t1"):
    return AgentTicket(ticket_id=tid, agent_id="a", intent="i")

BAD_LIMITS = [True, 2.5, "9", None, float("nan"), float("inf"), 0, -1]
BAD_CHARGES = [True, 1.5, "3", None, float("nan"), float("inf"), -1]


@pytest.mark.parametrize("field", ["max_escalations_per_ticket",
                                     "max_steps_per_ticket",
                                     "max_tokens_per_ticket"])
@pytest.mark.parametrize("bad", BAD_LIMITS)
def test_limits_reject_bad(field, bad):
    with pytest.raises(ValueError):
        RunawayLimits(**{field: bad})


@pytest.mark.parametrize("bad", BAD_CHARGES)
def test_consume_steps_rejects_bad(bad):
    guard = RunawayGuard()
    with pytest.raises(ValueError):
        guard.consume(_ticket(), steps=bad)


@pytest.mark.parametrize("bad", BAD_CHARGES)
def test_consume_tokens_rejects_bad(bad):
    guard = RunawayGuard()
    with pytest.raises(ValueError):
        guard.consume(_ticket(), tokens=bad)


def test_guard_still_stops_runaway_ticket():
    guard = RunawayGuard(RunawayLimits(max_steps_per_ticket=3))
    ticket = _ticket("runaway")
    guard.consume(ticket, steps=3)
    with pytest.raises(AgentRunaway):
        guard.consume(ticket, steps=1)


def test_valid_limits_accepted():
    limits = RunawayLimits(max_escalations_per_ticket=1,
                           max_steps_per_ticket=1,
                           max_tokens_per_ticket=1)
    assert limits.max_steps_per_ticket == 1
