"""Daily forge 2026-12-16: judge_timeout() non-finite env hardening."""
from __future__ import annotations
import pytest
from hugrgate.judge_client import judge_timeout

@pytest.mark.parametrize("raw", ["inf", "-inf", "nan", "Infinity", "abc", ""])
def test_non_finite_or_bad_timeout_falls_back(monkeypatch, raw):
    if raw == "":
        monkeypatch.delenv("HUGRGATE_TIMEOUT_S", raising=False)
    else:
        monkeypatch.setenv("HUGRGATE_TIMEOUT_S", raw)
    assert judge_timeout() == 4.0

@pytest.mark.parametrize("raw,expected", [("0", 0.2), ("0.1", 0.2), ("2.5", 2.5), ("10", 10.0)])
def test_valid_timeouts_unchanged(monkeypatch, raw, expected):
    monkeypatch.setenv("HUGRGATE_TIMEOUT_S", raw)
    assert judge_timeout() == expected
