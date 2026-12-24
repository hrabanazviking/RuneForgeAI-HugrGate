"""Daily forge 2026-12-24 — registry validation hardening (ROBUSTNESS).

Pre-fix holes in AgentRegistry/RegisteredAgent: set_health stored
any object as the health flag — the string 'false' is truthy, so an
agent marked unhealthy with a string stayed routable in every
healthy_only lookup; 0/1/None/list likewise stored verbatim.
healthy_only itself was truthiness-only ('false' excluded healthy
agents, 0/None included sick ones). register() accepted non-string
endpoints and set_health non-string notes, and a clock returning
NaN stored a NaN registered_at.
"""
import pytest

from hugrgate.agents.contract import AgentContract
from hugrgate.agents.registry import AgentRegistry, RegisteredAgent

BAD_FLAGS = ["false", "true", "yes", 0, 1, None, [], [True], 0.0, 1.0]


def _registry():
    reg = AgentRegistry(clock=lambda: 1.0)
    reg.register(AgentContract(agent_id="a", capabilities=("x",),
                               intents=("i",), tools=("t",)))
    return reg


@pytest.mark.parametrize("bad", BAD_FLAGS)
def test_set_health_rejects_non_bool(bad):
    with pytest.raises(ValueError):
        _registry().set_health("a", bad)


@pytest.mark.parametrize("bad", BAD_FLAGS)
def test_find_healthy_only_rejects_non_bool(bad):
    reg = _registry()
    with pytest.raises(ValueError):
        reg.find_by_capability("x", healthy_only=bad)
    with pytest.raises(ValueError):
        reg.find_by_intent("i", healthy_only=bad)
    with pytest.raises(ValueError):
        reg.find_by_tool("t", healthy_only=bad)


@pytest.mark.parametrize("bad", [123, None, b"ep", ["ep"]])
def test_register_rejects_non_string_endpoint(bad):
    reg = AgentRegistry(clock=lambda: 1.0)
    with pytest.raises(ValueError):
        reg.register(AgentContract(agent_id="b"), endpoint=bad)


@pytest.mark.parametrize("bad", [123, None, b"n"])
def test_set_health_rejects_non_string_note(bad):
    with pytest.raises(ValueError):
        _registry().set_health("a", False, note=bad)


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), "1", None, True])
def test_registered_at_rejects_bad_clock_values(bad):
    reg = AgentRegistry(clock=lambda: bad)
    with pytest.raises(ValueError):
        reg.register(AgentContract(agent_id="c"))


def test_registered_agent_direct_construction_validates():
    with pytest.raises(ValueError):
        RegisteredAgent(contract=AgentContract(agent_id="d"),
                        healthy="false")


def test_valid_health_flow_still_works():
    reg = _registry()
    assert len(reg.find_by_capability("x")) == 1
    entry = reg.set_health("a", False, note="sick")
    assert entry.healthy is False and entry.health_note == "sick"
    assert reg.find_by_capability("x") == ()
    assert len(reg.find_by_capability("x", healthy_only=False)) == 1
    reg.set_health("a", True)
    assert len(reg.find_by_capability("x")) == 1
