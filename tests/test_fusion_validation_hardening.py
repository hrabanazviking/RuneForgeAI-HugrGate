"""Daily forge 2026-12-19 — agent vote fusion hardening (ACCURACY).

Pre-fix holes: AgentVote accepted NaN weight (the fuse_confidences
zero-mass guard ``sum(weights) <= 0`` is False for NaN, so the guard
was bypassed and every weighted mass became NaN), inf weight, bool
weight/confidence, and escaped string confidence as raw TypeError.
"""
import pytest

from hugrgate.agents.fusion import AgentVote, fuse_confidences

BAD_CONFIDENCES = [True, "0.5", None, 1 + 2j]
BAD_WEIGHTS = [True, float("nan"), float("inf"), float("-inf"),
               "1", None, 1 + 2j, -0.5]


@pytest.mark.parametrize("bad", BAD_CONFIDENCES)
def test_confidence_rejects_bad_types(bad):
    with pytest.raises(ValueError):
        AgentVote(agent_id="a", label="x", confidence=bad)


@pytest.mark.parametrize("bad", BAD_WEIGHTS)
def test_weight_rejects_bad(bad):
    with pytest.raises(ValueError):
        AgentVote(agent_id="a", label="x", confidence=0.5, weight=bad)


def test_valid_votes_still_fuse():
    votes = [
        AgentVote(agent_id="a", label="x", confidence=0.9, weight=2),
        AgentVote(agent_id="b", label="y", confidence=0.6, weight=1),
    ]
    result = fuse_confidences(votes)
    assert result.label == "x"
