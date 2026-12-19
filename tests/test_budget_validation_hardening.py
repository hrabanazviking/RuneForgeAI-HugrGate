"""Daily forge 2026-12-19 — agent budget validation hardening (ROBUSTNESS).

Pre-fix holes: DecisionBudget's ``< 0`` checks accepted NaN/inf
latency_ms (a NaN budget never exhausts; inf never exhausts), bool
and float counts, and escaped string counts as raw TypeError.
BudgetLedger.consume() had the same hole: a NaN latency charge
poisoned the used-total to NaN, after which remaining() silently
reported 0.0 latency forever.
"""
import pytest

from hugrgate.agents.budgets import BudgetLedger, DecisionBudget
from hugrgate.errors import AgentBudgetExhausted

BAD_COUNTS = [True, False, 1.5, "3", None, float("nan"), -1]
BAD_LATENCIES = [True, float("nan"), float("inf"), float("-inf"),
                 "100", None, 1 + 2j, -5.0]


@pytest.mark.parametrize("bad", BAD_COUNTS)
def test_decisions_rejects_bad(bad):
    with pytest.raises(ValueError):
        DecisionBudget(decisions=bad)


@pytest.mark.parametrize("bad", BAD_COUNTS)
def test_tokens_rejects_bad(bad):
    with pytest.raises(ValueError):
        DecisionBudget(tokens=bad)


@pytest.mark.parametrize("bad", BAD_LATENCIES)
def test_latency_rejects_bad(bad):
    with pytest.raises(ValueError):
        DecisionBudget(latency_ms=bad)


@pytest.mark.parametrize("bad", BAD_COUNTS)
def test_consume_decisions_rejects_bad(bad):
    led = BudgetLedger()
    led.allocate("a", DecisionBudget())
    with pytest.raises(ValueError):
        led.consume("a", decisions=bad)


@pytest.mark.parametrize("bad", BAD_LATENCIES)
def test_consume_latency_rejects_bad(bad):
    led = BudgetLedger()
    led.allocate("a", DecisionBudget())
    with pytest.raises(ValueError):
        led.consume("a", latency_ms=bad)


def test_nan_charge_no_longer_poisons_remaining():
    led = BudgetLedger()
    led.allocate("a", DecisionBudget(latency_ms=1000.0))
    with pytest.raises(ValueError):
        led.consume("a", latency_ms=float("nan"))
    assert led.remaining("a").latency_ms == 1000.0


def test_valid_budget_still_exhausts_and_tops_up():
    led = BudgetLedger()
    led.allocate("a", DecisionBudget(decisions=2, tokens=10,
                                     latency_ms=100))
    led.consume("a", decisions=1, tokens=5, latency_ms=40)
    rem = led.remaining("a")
    assert (rem.decisions, rem.tokens, rem.latency_ms) == (1, 5, 60.0)
    with pytest.raises(AgentBudgetExhausted):
        led.consume("a", decisions=2)
    led.top_up("a", DecisionBudget(decisions=5, tokens=0, latency_ms=0))
    assert led.remaining("a").decisions == 6


def test_zero_budget_is_valid():
    budget = DecisionBudget(decisions=0, tokens=0, latency_ms=0)
    assert budget.latency_ms == 0.0
