"""Daily forge 2026-12-18 — supervision validation hardening (STABILITY).

Pre-fix holes: Supervisor accepted NaN/inf check_interval_s and
add_worker accepted NaN heartbeat_timeout_s — the stale check
``age > nan`` is always False, so a dead worker was NEVER declared
stale or restarted. restart_window_s was not validated at all (a
NaN window meant restart timestamps were never pruned, permanently
exhausting the restart budget), and bool/float max_restarts passed.
"""
import pytest

from hugrgate.errors import SupervisionError
from hugrgate.supervision import Supervisor

BAD_TIMES = [True, float("nan"), float("inf"), float("-inf"), "5", None, 0, -1.0]
BAD_RESTARTS = [True, 1.5, "3", None, -1]


def _noop(ctx):
    pass


@pytest.mark.parametrize("bad", BAD_TIMES)
def test_check_interval_rejects_bad(bad):
    with pytest.raises(SupervisionError):
        Supervisor(check_interval_s=bad)


@pytest.mark.parametrize("bad", BAD_TIMES)
def test_heartbeat_timeout_rejects_bad(bad):
    sup = Supervisor()
    with pytest.raises(SupervisionError):
        sup.add_worker("w", _noop, heartbeat_timeout_s=bad)


@pytest.mark.parametrize("bad", BAD_TIMES)
def test_restart_window_rejects_bad(bad):
    sup = Supervisor()
    with pytest.raises(SupervisionError):
        sup.add_worker("w", _noop, restart_window_s=bad)


@pytest.mark.parametrize("bad", BAD_RESTARTS)
def test_max_restarts_rejects_bad(bad):
    sup = Supervisor()
    with pytest.raises(SupervisionError):
        sup.add_worker("w", _noop, max_restarts=bad)


def test_valid_registration_still_works():
    sup = Supervisor(check_interval_s=1)
    sup.add_worker("w", _noop, heartbeat_timeout_s=5, max_restarts=0,
                   restart_window_s=60)
    sup.remove_worker("w")
