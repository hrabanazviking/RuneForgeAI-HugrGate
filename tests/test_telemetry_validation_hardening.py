"""Daily forge 2026-12-20 — telemetry validation hardening (ROBUSTNESS).

RouteEvent.__post_init__ range-checked propensities and
immediate_quality (which incidentally catches NaN there) but only
checked ``< 0`` for latency_ms/cost/energy_wh and mere isinstance
for feature values: NaN latency/cost/timestamp and NaN feature
values were accepted, then flowed into learner aggregates and
JSON serialization as NaN tokens. Bool read as 1.0 throughout and
string propensities escaped as raw TypeError. All numeric fields
now require real, finite numbers (SpecError, the module's type).
"""
import pytest

from hugrgate.adaptive.telemetry import RouteEvent
from hugrgate.errors import SpecError


def _event(**kw):
    base = dict(request_id="r1", timestamp=1.0, spec={}, features={"f": 0.5},
                candidates=["a", "b"], propensities={"a": 0.5, "b": 0.5},
                chosen="a", policy_version="v1", privacy_class="standard")
    base.update(kw)
    return RouteEvent(**base)


@pytest.mark.parametrize("field", ["latency_ms", "cost", "energy_wh"])
@pytest.mark.parametrize("bad", [float("nan"), float("inf"), -1.0, True, "1.0", None])
def test_route_event_rejects_malformed_amounts(field, bad):
    with pytest.raises(SpecError):
        _event(**{field: bad})


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), "now", True, None])
def test_route_event_rejects_malformed_timestamp(bad):
    with pytest.raises(SpecError):
        _event(timestamp=bad)


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), True, "0.5", None])
def test_route_event_rejects_malformed_features(bad):
    with pytest.raises(SpecError):
        _event(features={"f": bad})


@pytest.mark.parametrize("bad", [float("nan"), True, "0.5", None, 1 + 2j])
def test_route_event_rejects_malformed_propensities(bad):
    with pytest.raises(SpecError):
        _event(propensities={"a": bad, "b": 0.5}, chosen="b")


@pytest.mark.parametrize("bad", [float("nan"), True, "0.5", None])
def test_route_event_rejects_malformed_immediate_quality(bad):
    with pytest.raises(SpecError):
        _event(immediate_quality=bad)


def test_valid_event_unchanged():
    e = _event(latency_ms=12, cost=0, energy_wh=0.0, immediate_quality=1)
    assert e.latency_ms == 12 and e.cost == 0
    assert _event().labeled is False
