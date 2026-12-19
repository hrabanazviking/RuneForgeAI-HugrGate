"""Daily forge 2026-12-19 — exploration config hardening (ROBUSTNESS).

Pre-fix holes: ExplorationConfig accepted bool probabilities
(epsilon=True read as 1.0 — explore on every decision), float/bool
min_pulls_per_arm, and escaped string/complex knobs as raw TypeError
instead of SpecError. NaN was already caught by the chained range
checks; types were not.
"""
import pytest

from hugrgate.adaptive.exploration import ExplorationConfig, ExplorationControls
from hugrgate.errors import SpecError

BAD_PROBS = [True, "0.1", None, 1 + 2j]
BAD_PULLS = [True, 2.5, "5", None, float("nan"), -1]


@pytest.mark.parametrize("field", ["epsilon", "epsilon_min", "decay",
                                     "max_exploration_share"])
@pytest.mark.parametrize("bad", BAD_PROBS)
def test_prob_knobs_reject_bad_types(field, bad):
    with pytest.raises(SpecError):
        ExplorationConfig(**{field: bad})


@pytest.mark.parametrize("bad", BAD_PULLS)
def test_min_pulls_rejects_bad(bad):
    with pytest.raises(SpecError):
        ExplorationConfig(min_pulls_per_arm=bad)


def test_valid_config_still_throttles():
    controls = ExplorationControls(ExplorationConfig(epsilon=0.5), seed=7)
    assert controls.epsilon == 0.5
    controls.step()
    assert controls.decisions == 1
    assert controls.epsilon < 0.5


def test_int_probabilities_accepted():
    cfg = ExplorationConfig(epsilon=1, epsilon_min=0, decay=1,
                            max_exploration_share=0)
    assert cfg.epsilon == 1
