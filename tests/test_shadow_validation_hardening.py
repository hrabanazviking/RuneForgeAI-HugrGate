"""Daily forge 2026-12-24 — shadow-mode validation hardening (ROBUSTNESS).

Pre-fix holes in RouterShadowMode: enabled was truthiness-only —
the string 'false' is truthy, so a shadow mode configured disabled
with a string logged every shadow decision anyway; 0/1/None stored
verbatim. policy_version accepted empty strings and non-strings,
which flowed verbatim into every RouteEvent the shadow logger
wrote, corrupting the telemetry stream's version accounting.
"""
import pytest

from hugrgate.adaptive.shadow import RouterShadowMode
from hugrgate.adaptive.telemetry import TelemetryStore
from hugrgate.errors import SpecError

BAD_ENABLED = ["false", "true", 0, 1, None, [], 0.0]
BAD_VERSIONS = ["", 123, None, b"v1", ["v1"], 1.5]


@pytest.mark.parametrize("bad", BAD_ENABLED)
def test_enabled_rejects_non_bool(bad):
    with pytest.raises(SpecError):
        RouterShadowMode(TelemetryStore(), enabled=bad)


@pytest.mark.parametrize("bad", BAD_VERSIONS)
def test_policy_version_rejects_bad(bad):
    with pytest.raises(SpecError):
        RouterShadowMode(TelemetryStore(), policy_version=bad)


def test_valid_shadow_still_records_and_reports():
    store = TelemetryStore()
    mode = RouterShadowMode(store, enabled=True, policy_version="cand-1")
    rid = mode.record_shadow(features={"f": 1.0}, candidates=["a", "b"],
                             propensities={"a": 0.5, "b": 0.5},
                             shadow_choice="b", served_choice="a")
    assert rid is not None
    report = mode.divergence_report()
    assert report.n_shadow == 1 and report.n_diverged == 1
    off = RouterShadowMode(store, enabled=False)
    assert off.record_shadow(features={"f": 1.0}, candidates=["a"],
                             propensities={"a": 1.0}, shadow_choice="a",
                             served_choice="a") is None
