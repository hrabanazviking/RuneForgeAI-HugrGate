"""Daily forge 2026-12-20 — agent cost validation hardening (ROBUSTNESS).

CostRouter's numeric entry points only checked ``< 0``: a NaN cost,
budget, spend or estimate passed every comparison (all False against
NaN), so spent became NaN, remaining() reported 0.0, and the budget
was never exhausted — the exact poison the 2026-12-19 budgets slice
fixed in agents/budgets. Bool read as 1.0/0.0 and string amounts
escaped as raw TypeError. All five entry points now require a real,
finite, non-negative number (ValueError, the module's pinned type);
pick_cheapest's max_cost is validated the same way when given.
"""
import pytest

from hugrgate.agents.cost import CostRouter

BAD = [float("nan"), float("inf"), float("-inf"), -1.0, True, False, "1.0", None, 1 + 2j]


@pytest.mark.parametrize("bad", BAD)
def test_set_cost_rejects_malformed(bad):
    with pytest.raises(ValueError):
        CostRouter().set_cost("a", bad)


@pytest.mark.parametrize("bad", [b for b in BAD if b is not None])
def test_set_budget_rejects_malformed(bad):
    with pytest.raises(ValueError):
        CostRouter().set_budget("a", bad)


@pytest.mark.parametrize("bad", BAD)
def test_spend_rejects_malformed(bad):
    with pytest.raises(ValueError):
        CostRouter().spend("a", bad)


@pytest.mark.parametrize("bad", BAD)
def test_authorize_rejects_malformed(bad):
    with pytest.raises(ValueError):
        CostRouter().authorize("a", bad)


@pytest.mark.parametrize("bad", [b for b in BAD if b is not None])
def test_pick_cheapest_rejects_malformed_max_cost(bad):
    r = CostRouter()
    r.set_cost("a", 1.0)
    with pytest.raises(ValueError):
        r.pick_cheapest(("a",), max_cost=bad)


def test_valid_cost_flow_unchanged():
    r = CostRouter()
    r.set_cost("a", 0)  # zero cost is legitimate
    r.set_cost("b", 2.5)
    r.set_budget("a", None)  # unbounded stays legitimate
    r.set_budget("b", 5.0)
    led = r.spend("b", 5.0)
    assert led.exhausted is True
    assert r.authorize("b", 0.0) is False
    assert r.pick_cheapest(("a", "b")) == "a"
    assert r.pick_cheapest(("a", "b"), max_cost=1.0) == "a"
