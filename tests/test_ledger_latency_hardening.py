"""Daily forge 2026-12-16: JudgmentLedger latency validation.

Before: NaN/inf/-5 latencies were accepted and written as non-standard
JSON tokens into the append-only JSONL ledger.  Rejected inputs must
leave the ledger untouched (no partial entry, chain intact).
"""
from __future__ import annotations
import json
import pytest
from hugrgate.judgment_ledger import JudgmentLedger

@pytest.mark.parametrize("bad", [float("nan"), float("inf"), float("-inf"), -5, -0.1, True, "abc", None])
def test_record_rejects_bad_latency(tmp_path, bad):
    led = JudgmentLedger(tmp_path / "l.jsonl")
    with pytest.raises(ValueError):
        led.record("k", {"a": 1}, {"v": 1}, "basis", bad)
    assert len(led) == 0
    assert led.verify() == {"ok": True, "reason": "ok", "entries": 0, "head_hash": ""}

def test_valid_latencies_still_record_and_reopen(tmp_path):
    path = tmp_path / "l.jsonl"
    led = JudgmentLedger(path)
    for lat in (0, 0.0, 12, 3.14159):
        led.record("k", {"a": 1}, {"v": 1}, "basis", lat)
    assert len(led) == 4
    # every stored line is strict JSON (no NaN/Infinity tokens)
    for line in path.read_text(encoding="utf-8").splitlines():
        json.loads(line, parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))
    reopened = JudgmentLedger(path)
    assert len(reopened) == 4 and reopened.verify()["ok"]
