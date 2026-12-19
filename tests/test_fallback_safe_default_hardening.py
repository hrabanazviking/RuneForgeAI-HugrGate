"""Daily forge 2026-12-19 — fallback safe_default hardening (ROBUSTNESS).

Pre-fix hole (backlog candidate from 2026-12-18): for a numeric spec,
FallbackChain._exhausted checked ``isinstance(value, (int, float))``
plus bounds, so safe_default=True passed as the number 1 whenever 1
lay inside the bounds — the chain then served a bool as a numeric
decision value with probability 1.0. NaN was already rejected by the
bounds comparison. Bool is now rejected like everywhere else in the
forge hardening series. Second find while proving the first: the
numeric path was dead outright — _exhausted built
distribution={value: 1.0} with a numeric key, but DecisionResult
requires string distribution keys, so EVERY numeric safe_default
raised SpecError. Numeric now takes the empty distribution, like
multilabel.
"""
import pytest

from hugrgate.backend import Backend
from hugrgate.errors import BackendError
from hugrgate.fallback import FallbackChain
from hugrgate.policy import DecisionPolicy
from hugrgate.spec import DecisionSpec

class FailBackend(Backend):
    name = "fail"

    def capabilities(self):
        return {"spec_types": ["numeric"]}

    def supports(self, spec):
        return True

    def evaluate(self, state, spec, context=None):
        raise BackendError("down")


def _spec():
    return DecisionSpec(type="numeric", minimum=0.0, maximum=2.0)


def _chain(safe_default):
    policy = DecisionPolicy(fallback_behavior="safe_default")
    return FallbackChain([FailBackend()], policy=policy,
                         safe_default=safe_default)


def test_bool_safe_default_rejected_for_numeric_spec():
    with pytest.raises(BackendError):
        _chain(True).evaluate({}, _spec())


def test_nan_safe_default_rejected_for_numeric_spec():
    with pytest.raises(BackendError):
        _chain(float("nan")).evaluate({}, _spec())


def test_valid_numeric_safe_default_still_served():
    result = _chain(1).evaluate({}, _spec())
    assert result.value == 1
    assert result.probability == 1.0
    assert result.fallback_used is True
