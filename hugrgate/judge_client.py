"""Reference client for the decision-server ``/judge`` endpoint.

A small, dependency-free (stdlib-only), fail-open client for the
request/response judgment form served by
:mod:`hugrgate.decision_server`. It exists because the contracts it
encodes were each learned the hard way by a real consumer; they are
stated here so the next consumer does not have to rediscover them:

- **Name the backend on every call.** ``build_judge_payload`` is the
  single construction point and always pins
  ``backend="model-assisted"``. An unnamed ``/judge`` call may be
  served by the deterministic uniform baseline inside the decision
  server — a coin flip — without anything looking wrong.
- **Categorical specs carry their candidates under ``options``.**
  The key ``categories`` is rejected by spec validation
  (``SpecError: unknown spec key(s)``), and because this client is
  fail-open, that failure is silent at the call site.
- **State is shaped to the 2000-char serialised cap**
  (``hugrgate.backends.llm.MAX_STATE_CHARS``) by :func:`shape_state`:
  deterministic, insertion-ordered, truncating string values
  hardest-first, then dropping trailing fields.
- **No verdict is a normal answer.** Any error, timeout, non-dict
  response, ``accepted is False`` (abstention/rejection), or
  unparseable value returns ``None``; callers fall back to their own
  deterministic path. This client never raises for a judgment
  failure.
- **Timeouts are per-call and real.** The model route can take
  seconds under load (a consumer campaign measured ~2.3 s mean with
  43% of calls hitting a 4 s cap under load, against ~18 ms for the
  rules route); choose the timeout for the route you expect.

The base URL is configuration, never code: pass ``url`` or set
``HUGRGATE_URL``. There is deliberately no baked-in default address.

Provenance: ported 2026-12-16 from the Norse Saga Engine's
battle-tested verdict client
(``norse-saga-remodel/hugrgate-work/ai/hugrgate_client.py``) during
the HugrGate consolidation. The Saga-specific rollout modes
(off/shadow/live) and its profile-logging seam were left behind as
consumer glue; the original's hardcoded default service address was
removed per the house rule that addresses live in config/env only.
"""

from __future__ import annotations

import json
import math
import os
import time
import urllib.error
import urllib.request
from typing import Any

__all__ = [
    "STATE_CHAR_CAP",
    "JudgeClient",
    "build_judge_payload",
    "judge_timeout",
    "judge_url",
    "parse_bool_value",
    "route_of",
    "shape_state",
]

STATE_CHAR_CAP = 2000
TRUTHY = {"true", "yes", "1"}
FALSY = {"false", "no", "0"}


def judge_url() -> str:
    """Base URL of the decision server, from ``HUGRGATE_URL``.

    Raises ValueError when unset: this client has no default address.
    """
    url = str(os.environ.get("HUGRGATE_URL", "") or "").rstrip("/")
    if not url:
        raise ValueError(
            "no HugrGate service URL: pass url= or set HUGRGATE_URL")
    return url


def judge_timeout() -> float:
    """Default per-call timeout (``HUGRGATE_TIMEOUT_S``, default 4.0)."""
    raw = os.environ.get("HUGRGATE_TIMEOUT_S")
    if not raw:
        return 4.0
    try:
        value = float(raw)
    except Exception:
        return 4.0
    # Forge 2026-12-16: a non-finite timeout is not a timeout. inf used
    # to pass straight through (a hung judge then hangs the caller
    # forever, against this module's 'timeouts are per-call and real'
    # contract) and nan fell through a max() quirk to the 0.2 floor.
    if not math.isfinite(value):
        return 4.0
    return max(0.2, value)


def shape_state(state: dict[str, Any],
                cap: int = STATE_CHAR_CAP) -> dict[str, Any]:
    """Shape state so its JSON serialisation stays within the cap.

    Fields are kept in insertion order; string values are truncated
    progressively, then trailing fields dropped, until it fits. The
    shaping is deterministic and pinned by tests.
    """
    out: dict[str, Any] = {}
    for k, v in (state or {}).items():
        out[str(k)] = v if isinstance(v, (int, float, bool)) or v is None else str(v)

    def _size(d: dict[str, Any]) -> int:
        return len(json.dumps(d, ensure_ascii=False))

    if _size(out) <= cap:
        return out
    # Truncate long strings hardest-first.
    for limit in (600, 300, 150, 80, 40):
        for k, v in list(out.items()):
            if isinstance(v, str) and len(v) > limit:
                out[k] = v[:limit]
        if _size(out) <= cap:
            return out
    while len(out) > 1 and _size(out) > cap:
        out.popitem()
    if _size(out) > cap and out:
        k = next(iter(out))
        if isinstance(out[k], str):
            out[k] = out[k][: max(0, cap - 32)]
    return out


def parse_bool_value(value: Any) -> bool | None:
    if isinstance(value, bool):
        return value
    if value is None:
        return None
    s = str(value).strip().lower()
    if s in TRUTHY:
        return True
    if s in FALSY:
        return False
    return None


def build_judge_payload(state: dict[str, Any],
                        spec: dict[str, Any]) -> dict[str, Any]:
    """The one place /judge payloads are built: backend is pinned."""
    return {"state": shape_state(state), "spec": spec,
            "backend": "model-assisted"}


def route_of(res: dict[str, Any] | None) -> str:
    if not res:
        return "error"
    md = res.get("metadata") if isinstance(res.get("metadata"), dict) else {}
    return str(md.get("route") or "unknown")


class JudgeClient:
    """Fail-open client for one decision-server base URL."""

    def __init__(self, url: str | None = None,
                 timeout: float | None = None) -> None:
        self.url = (url or judge_url()).rstrip("/")
        self.timeout = timeout if timeout is not None else judge_timeout()

    def judge(self, state: dict[str, Any], spec: dict[str, Any],
              timeout: float | None = None) -> dict[str, Any] | None:
        """POST /judge. Returns the decoded response dict, or None on
        ANY failure (error, timeout, abstain, unparseable). Never
        raises for a judgment failure."""
        t0 = time.time()
        body = json.dumps(build_judge_payload(state, spec)).encode("utf-8")
        req = urllib.request.Request(
            f"{self.url}/judge", data=body, method="POST",
            headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(
                    req, timeout=timeout if timeout is not None
                    else self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except Exception:
            return None
        if not isinstance(data, dict):
            return None
        if data.get("accepted") is False:
            return None
        data = dict(data)
        data["_latency_ms"] = round((time.time() - t0) * 1000.0, 1)
        return data

    def judge_binary(self, state: dict[str, Any], statement: str,
                     timeout: float | None = None) -> dict[str, Any] | None:
        res = self.judge(state, {"type": "binary", "statement": statement},
                         timeout=timeout)
        if res is None:
            return None
        if parse_bool_value(res.get("value")) is None:
            return None
        return res

    def judge_categorical(self, state: dict[str, Any], statement: str,
                          categories: list[str],
                          timeout: float | None = None) -> dict[str, Any] | None:
        res = self.judge(state, {"type": "categorical",
                                 "statement": statement,
                                 "options": list(categories)},
                         timeout=timeout)
        if res is None:
            return None
        if res.get("value") is None or str(res.get("value")) == "":
            return None
        return res
