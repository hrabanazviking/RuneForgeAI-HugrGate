"""Minimal state-text trimming for the LLM judge prompt.

HugrGate judge-latency speedup campaign, Lever 1 / slice T2
(2026-12-21). The model prompt is built in exactly one place —
:meth:`hugrgate.backends.llm.LLMBackend._prompt` — and the trim lives
inside that construction only. The state mapping itself is never
mutated and never trimmed anywhere else: the same dict keeps feeding
the keyword rules backend, the ``needs_model`` routing gate and the
judgment ledger bit-identically.

This is the T2 "minimal" cut. It replaces the T1 "conservative" cut,
which FAILED the SC6 verdict-parity battery deterministically
(TRIM_T1_BATTERY_RESULT.md: N03 verdict change from nested-state
handling, E01 drift after its only field ``summary`` was dropped as
a duplicate value, N02 drift from nested flattening, E08 drift from
truncating ``summary``). T2 is engineered to avoid every one of
those failure modes by construction:

- ONE transformation only: drop TOP-LEVEL state fields whose key
  exactly matches the known-noise name set (identifiers, trace /
  span / session ids, timestamps, ``*_at`` / ``*_time`` / ``*_hash``
  suffixes, ``latency_ms``, ``cost``, ``url`` / ``host`` / ``port``,
  ``version``; a bare ``id`` only when its value looks like a
  >=16-char hex/UUID identifier). Unknown fields are NEVER dropped
  by name.
- Spec-overlap veto: if a noise-named key's tokens overlap the spec
  statement / allowed tokens / option_definitions, the field is
  KEPT (paranoia guard, as in T1's overlap rule).
- FORBIDDEN in minimal mode: truncation of any value,
  duplicate-value dropping, nested flattening or any nested
  mutation, dropping any non-noise field for any reason. Values are
  rendered exactly as the untrimmed construction renders them
  (``f"{k}={v}"``), so a state with no noise fields renders
  BYTE-IDENTICAL to trim-off.

Modes (``LLMBackend(state_trim=...)``, env override
``HUGRGATE_STATE_TRIM``):

- ``"off"`` (default) — today's untrimmed construction, byte for byte.
- ``"minimal"`` — the T2 cut above. The failed T1
  ``"conservative"`` / ``"aggressive"`` modes are NOT carried into
  this branch; naming one raises :class:`BackendError` at backend
  construction, like any other invalid mode.

Degrade contract: :func:`build_state_text` never raises for the
minimal path as used by ``_prompt`` — the caller wraps the trim in a
fallback to the untrimmed construction and records ``trim_error``
in the report. An empty-after-trim state renders as the empty
string, exactly as an empty state does today.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

__all__ = [
    "KNOWN_NOISE_KEYS",
    "STATE_TRIM_MODES",
    "TrimReport",
    "build_state_text",
    "spec_token_set",
    "trim_state_text",
]

#: Modes accepted by the flag.
STATE_TRIM_MODES = ("off", "minimal")

#: Exact-name known-noise keys (top-level field name only).
KNOWN_NOISE_KEYS = frozenset({
    "request_id", "trace_id", "span_id", "session", "session_id",
    "trace", "span", "uuid", "timestamp", "latency_ms", "cost",
    "url", "host", "port", "version",
})

_NOISE_SUFFIXES = ("_at", "_time", "_hash")
_TOKEN_RE = re.compile(r"[a-z0-9]+")
_ID_VALUE_RE = re.compile(
    r"^(?:[0-9a-fA-F]{16,}|[0-9a-fA-F]{8}-[0-9a-fA-F-]{12,})$")


@dataclass
class TrimReport:
    """What one trim did. Recorded in result metadata, never prompted."""

    mode: str = "off"
    chars_before: int = 0
    chars_after: int = 0
    dropped_fields: list[str] = field(default_factory=list)
    truncated_fields: list[str] = field(default_factory=list)
    trim_error: bool = False

    def metadata(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "state_chars_before": self.chars_before,
            "state_chars_after": self.chars_after,
            "trim_dropped_fields": list(self.dropped_fields),
        }
        if self.truncated_fields:
            out["trim_truncated_fields"] = list(self.truncated_fields)
        if self.trim_error:
            out["trim_error"] = True
        return out


def _tokens(text: Any) -> set[str]:
    return {t for t in _TOKEN_RE.findall(str(text).lower()) if len(t) >= 2}


def spec_token_set(spec: Any, allowed: list[str]) -> set[str]:
    """Tokens that mark a field as spec-relevant (kept verbatim)."""
    tokens: set[str] = set()
    statement = getattr(spec, "statement", None)
    if statement:
        tokens |= _tokens(statement)
    for token in allowed or []:
        tokens |= _tokens(token)
    raw_defs = (getattr(spec, "metadata", None) or {}).get(
        "option_definitions")
    if isinstance(raw_defs, Mapping):
        for key, value in raw_defs.items():
            tokens |= _tokens(key)
            tokens |= _tokens(value)
    return tokens


def _is_noise(name: str, value: Any) -> bool:
    """Exact-name noise test for a TOP-LEVEL field name."""
    if name in KNOWN_NOISE_KEYS:
        return True
    if name.endswith(_NOISE_SUFFIXES):
        return True
    if name == "id" and isinstance(value, str) \
            and _ID_VALUE_RE.match(value.strip()):
        return True
    return False


def trim_state_text(state: Mapping, spec: Any, allowed: list[str],
                    mode: str = "minimal") -> tuple[str, TrimReport]:
    """Render ``state`` as minimally trimmed ``k=v`` text + report.

    Pure: ``state`` is read, never mutated. The only transformation
    is dropping top-level noise-named fields that do not overlap the
    spec; every kept field renders exactly as the untrimmed
    construction renders it, nested values included. Raises only on
    a programming error in the caller's inputs; ``_prompt`` catches
    and falls back (see module docstring).
    """
    original = " ".join(f"{k}={v}" for k, v in state.items())
    report = TrimReport(mode=mode, chars_before=len(original))
    if mode == "off":
        report.chars_after = len(original)
        return original, report

    spec_tokens = spec_token_set(spec, allowed)
    parts: list[str] = []
    for key, value in state.items():
        name = str(key)
        if _is_noise(name, value) \
                and not (_tokens(name) & spec_tokens):
            report.dropped_fields.append(name)
            continue
        parts.append(f"{key}={value}")
    text = " ".join(parts)
    report.chars_after = len(text)
    return text, report


def build_state_text(state: Mapping, spec: Any, allowed: list[str],
                     mode: str = "off") -> tuple[str, TrimReport]:
    """State text for ``mode`` with the degrade-honestly fallback.

    Any exception inside the trim falls back to the untrimmed
    construction (today's behaviour) with ``trim_error`` recorded.
    """
    original = " ".join(f"{k}={v}" for k, v in state.items())
    if mode == "off":
        return original, TrimReport(mode="off",
                                    chars_before=len(original),
                                    chars_after=len(original))
    try:
        return trim_state_text(state, spec, allowed, mode=mode)
    except Exception:
        return original, TrimReport(mode=mode,
                                    chars_before=len(original),
                                    chars_after=len(original),
                                    trim_error=True)
