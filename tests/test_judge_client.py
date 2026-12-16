"""Contract tests for hugrgate.judge_client (the /judge reference client).

These pin the client-side contracts that a real consumer (the Norse
Saga Engine verdict campaign) learned by failure — most importantly
that categorical specs carry candidates under ``options`` and that
every call names the backend. The stub is a local HTTP server that
records what the client sent; it is not a mock of the engine, and
live parity is a separate concern.

Adapted 2026-12-16 from norse-saga-remodel's
tests/test_hugrgate_verdicts.py during the HugrGate consolidation.
"""
from __future__ import annotations

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from hugrgate.judge_client import (
    JudgeClient,
    build_judge_payload,
    parse_bool_value,
    shape_state,
)


class _Stub:
    def __init__(self, response=None, delay=0.0, status=200):
        self.response = response if response is not None else {
            "value": "true", "accepted": True,
            "backend": "model-assisted", "metadata": {"route": "model"}}
        self.delay = delay
        self.status = status
        self.requests = []
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                length = int(self.headers.get("Content-Length", 0))
                raw = self.rfile.read(length)
                outer.requests.append(json.loads(raw.decode("utf-8")))
                if outer.delay:
                    time.sleep(outer.delay)
                body = json.dumps(outer.response).encode("utf-8")
                self.send_response(outer.status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever,
                                       daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"

    def close(self):
        self.server.shutdown()
        self.server.server_close()


@pytest.fixture
def stub():
    s = _Stub()
    yield s
    s.close()


def test_categorical_spec_uses_options_key(stub):
    client = JudgeClient(stub.url)
    res = client.judge_categorical({"scene": "hall"}, "pick a move",
                                   ["advance", "hold"])
    assert res is not None
    spec = stub.requests[-1]["spec"]
    assert spec["type"] == "categorical"
    assert spec["options"] == ["advance", "hold"]
    assert "categories" not in spec


def test_backend_named_on_every_call(stub):
    client = JudgeClient(stub.url)
    client.judge_binary({"a": 1}, "is it so?")
    client.judge_categorical({"a": 1}, "which?", ["x", "y"])
    client.judge({"a": 1}, {"type": "binary", "statement": "raw?"})
    assert len(stub.requests) == 3
    for payload in stub.requests:
        assert payload["backend"] == "model-assisted"
    payload = build_judge_payload({"a": 1}, {"type": "binary",
                                             "statement": "s"})
    assert payload["backend"] == "model-assisted"


def test_parse_bool_variants():
    assert parse_bool_value(True) is True
    assert parse_bool_value(False) is False
    assert parse_bool_value("true") is True
    assert parse_bool_value("Yes") is True
    assert parse_bool_value("1") is True
    assert parse_bool_value("false") is False
    assert parse_bool_value("no") is False
    assert parse_bool_value("0") is False
    assert parse_bool_value("maybe") is None
    assert parse_bool_value(None) is None


def test_state_cap_shaping():
    state = {f"field{i}": "x" * 500 for i in range(20)}
    shaped = shape_state(state)
    assert len(json.dumps(shaped, ensure_ascii=False)) <= 2000
    small = {"a": "short", "n": 3, "ok": True, "none": None}
    assert shape_state(small) == {"a": "short", "n": 3, "ok": True,
                                  "none": None}
    # deterministic: same input, same output
    assert shape_state(state) == shaped


def test_fallback_on_error_and_bad_value():
    bad = _Stub(response={"value": "gibberish", "accepted": True})
    try:
        client = JudgeClient(bad.url)
        assert client.judge_binary({"a": 1}, "is it so?") is None
    finally:
        bad.close()
    abstain = _Stub(response={"value": "true", "accepted": False})
    try:
        client = JudgeClient(abstain.url)
        assert client.judge({"a": 1}, {"type": "binary",
                                       "statement": "s"}) is None
    finally:
        abstain.close()
    err = _Stub(status=500)
    try:
        client = JudgeClient(err.url)
        assert client.judge({"a": 1}, {"type": "binary",
                                       "statement": "s"}) is None
    finally:
        err.close()
    # unreachable service: connection refused -> None, never raises
    client = JudgeClient("http://127.0.0.1:1", timeout=0.5)
    assert client.judge({"a": 1}, {"type": "binary",
                                   "statement": "s"}) is None


def test_fallback_on_timeout():
    slow = _Stub(delay=1.5)
    try:
        client = JudgeClient(slow.url, timeout=0.2)
        assert client.judge({"a": 1}, {"type": "binary",
                                       "statement": "s"}) is None
    finally:
        slow.close()
