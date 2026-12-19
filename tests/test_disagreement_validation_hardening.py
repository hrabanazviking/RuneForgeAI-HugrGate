"""Daily forge 2026-12-19 — disagreement threshold hardening (ACCURACY).

Pre-fix holes: DisagreementResolver accepted bool threshold (True
read as 1.0 — only total disagreement escalated) and escaped
string/complex thresholds as raw TypeError. NaN was already caught
by the chained range check.
"""
import pytest

from hugrgate.agents.disagreement import DisagreementResolver

BAD = [True, False, "0.4", None, 1 + 2j]


@pytest.mark.parametrize("bad", BAD)
def test_threshold_rejects_bad_types(bad):
    with pytest.raises(ValueError):
        DisagreementResolver(disagreement_threshold=bad)


def test_valid_thresholds_accepted():
    assert DisagreementResolver(disagreement_threshold=0).disagreement_threshold == 0
    assert DisagreementResolver(disagreement_threshold=1).disagreement_threshold == 1
