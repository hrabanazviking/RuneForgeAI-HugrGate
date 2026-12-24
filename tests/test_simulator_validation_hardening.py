"""Daily forge 2026-12-24 — simulator validation hardening (ROBUSTNESS).

Pre-fix holes in AgentSimulator: add_agent stored any non-string
object as a behavior (int/None/float), so run() later crashed with
a raw TypeError ('int' object is not callable) mid-script instead
of rejecting the registration; agent_id accepted empty/non-string
values that could never match a script step (steps coerce ids to
str). run(seed=...) accepted bool (True silently = seed 1), string,
float and NaN seeds despite the declared int | None contract —
NaN/float seeds made the 'same seed replays identically' promise
type-dependent and un-auditable in SimulationReport.seed.
"""
import pytest

from hugrgate.agents.simulator import AgentSimulator

BAD_BEHAVIORS = [123, None, 1.5, object(), ["honest"]]
BAD_IDS = ["", 123, None, b"a", 1.5]
BAD_SEEDS = [True, False, "1", 1.5, float("nan"), float("inf")]


@pytest.mark.parametrize("bad", BAD_BEHAVIORS)
def test_add_agent_rejects_non_callable_behavior(bad):
    with pytest.raises(ValueError):
        AgentSimulator().add_agent("a", bad)


@pytest.mark.parametrize("bad", BAD_IDS)
def test_add_agent_rejects_bad_agent_id(bad):
    with pytest.raises(ValueError):
        AgentSimulator().add_agent(bad, "honest")


@pytest.mark.parametrize("bad", BAD_SEEDS)
def test_run_rejects_bad_seed(bad):
    with pytest.raises(ValueError):
        AgentSimulator().run([], seed=bad)


def test_valid_simulator_still_replays_deterministically():
    def build():
        sim = AgentSimulator()
        sim.add_agent("worker", "honest")
        sim.add_agent("custom", lambda ctx: "complete")
        return sim
    script = [{"ticket": "t1", "from": "boss", "to": "worker"},
              {"ticket": "t2", "from": "boss", "to": "custom"}]
    r1 = build().run(script, seed=99)
    r2 = build().run(script, seed=99)
    assert r1.successes == r2.successes == 2
    assert r1.seed == r2.seed == 99
    assert build().run([], seed=None).steps == 0
