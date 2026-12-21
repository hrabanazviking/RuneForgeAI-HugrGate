"""Daily forge 2026-12-21 — dispatch quorum validation hardening (ROBUSTNESS).

Pre-fix holes in MultiAgentDispatch.dispatch(quorum=...): the only
checks were ``quorum > len(calls)`` and ``quorum < 1``, both plain
comparisons — bool True passed as quorum 1 (reason string read
"quorum 2/True met"), float 1.5/2.0 passed both checks and then
crashed _reconcile with a raw TypeError from slicing winners by a
float (after every agent had already run), NaN passed both checks
(every comparison False) so a quorum dispatch could never succeed,
and string/None escaped as raw TypeError from the comparisons.
"""
import pytest

from hugrgate.agents.dispatch import MultiAgentDispatch
from hugrgate.agents.types import AgentTicket


def _ticket(tid="t1"):
    return AgentTicket(ticket_id=tid, agent_id="a", intent="i")


def _calls():
    return {"a": lambda tk: ("x", 0.5), "b": lambda tk: ("y", 0.9)}


BAD_QUORUMS = [True, False, 1.5, 2.0, "2", None, float("nan"),
               float("inf"), float("-inf"), 0, -1, 3]


@pytest.mark.parametrize("bad", BAD_QUORUMS)
def test_quorum_rejects_bad(bad):
    dispatcher = MultiAgentDispatch()
    with pytest.raises(ValueError):
        dispatcher.dispatch(_ticket(), _calls(), strategy="quorum",
                            quorum=bad)


@pytest.mark.parametrize("bad", [b for b in BAD_QUORUMS if b != 3])
def test_quorum_rejects_bad_for_parallel_too(bad):
    # quorum is validated whatever the strategy: a bad value is a
    # caller bug, and "parallel" ignoring it would hide that bug.
    dispatcher = MultiAgentDispatch()
    with pytest.raises(ValueError):
        dispatcher.dispatch(_ticket(), _calls(), strategy="parallel",
                            quorum=bad)


def test_bad_quorum_runs_no_agents():
    ran = []

    def fn(tk):
        ran.append(tk.ticket_id)
        return ("x", 0.5)

    dispatcher = MultiAgentDispatch()
    with pytest.raises(ValueError):
        dispatcher.dispatch(_ticket(), {"a": fn, "b": fn},
                            strategy="quorum", quorum=1.5)
    assert ran == []


def test_valid_quorum_still_met():
    dispatcher = MultiAgentDispatch()
    result = dispatcher.dispatch(_ticket(), _calls(),
                                 strategy="quorum", quorum=2)
    assert result.ok and result.winner == "a"


def test_valid_quorum_one():
    dispatcher = MultiAgentDispatch()
    result = dispatcher.dispatch(_ticket(), _calls(),
                                 strategy="quorum", quorum=1)
    assert result.ok
