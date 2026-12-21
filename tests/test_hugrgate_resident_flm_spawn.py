"""Resident supervisor FLM spawn construction tests (E3b).

The resident supervisor (tools/hugrgate_resident.py) owns exactly
one ``flm serve`` child, spawned by ``FlmSupervisor._spawn`` — the
same method serves the initial start and every watchdog respawn.
E3b (HugrGate judge latency speedup campaign, 2026-12-21) adds
``--ctx-len 16384`` to that spawn: the state side is provably
<= 8,000 tokens (byte-fallback ceiling, SC6 Wave 7), the
demonstrated worst total prompt is 8,158 + 32 output = 8,190,
and 16384 is a x2 margin held as spec-side headroom (spec
statement/definitions are uncapped, so no finite ctx proves the
bound). Parity attribution: SC3 ran the 1024 and 16384
batteries; SC6 Wave 7 produced the token bound and corpus v3;
SC6 Wave 8 recorded the independent gating PASS at 16384. These
tests pin the constructed command line so the flag cannot
silently drop out.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

RESIDENT = (Path(__file__).resolve().parent.parent
            / "tools" / "hugrgate_resident.py")


def _load_resident():
    spec = importlib.util.spec_from_file_location(
        "hugrgate_resident", RESIDENT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _FakeChild:
    pid = 4242

    def poll(self):
        return None


def _spawn_cmd(monkeypatch):
    mod = _load_resident()
    captured = {}

    def fake_popen(cmd, **kwargs):
        captured["cmd"] = list(cmd)
        captured["kwargs"] = kwargs
        return _FakeChild()

    monkeypatch.setattr(mod.subprocess, "Popen", fake_popen)
    supervisor = mod.FlmSupervisor(
        "/usr/bin/flm", "gemma4-it:e2b",
        "http://127.0.0.1:52625", 52625)
    supervisor._spawn()
    return mod, captured["cmd"]


def test_flm_spawn_carries_ctx_len_16384(monkeypatch):
    mod, cmd = _spawn_cmd(monkeypatch)
    assert mod.FLM_CTX_LEN == 16384
    assert cmd == ["/usr/bin/flm", "serve", "gemma4-it:e2b",
                   "--host", "127.0.0.1", "-p", "52625",
                   "--ctx-len", "16384"]


def test_flm_spawn_ctx_len_follows_the_named_constant(monkeypatch):
    mod, cmd = _spawn_cmd(monkeypatch)
    idx = cmd.index("--ctx-len")
    assert cmd[idx + 1] == str(mod.FLM_CTX_LEN)
    # Exactly one ctx-len flag, and the rest of the stock spawn
    # (binary, serve, model, host, port) is unchanged.
    assert cmd.count("--ctx-len") == 1
    assert cmd[:7] == ["/usr/bin/flm", "serve", "gemma4-it:e2b",
                       "--host", "127.0.0.1", "-p", "52625"]
