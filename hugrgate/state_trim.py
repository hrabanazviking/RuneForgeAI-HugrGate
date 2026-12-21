"""Conservative state-text trimming for the LLM judge prompt.

HugrGate judge-latency speedup campaign, Lever 1 / slice T1
(2026-12-21). The model prompt is built in exactly one place —
:meth:`hugrgate.backends.llm.LLMBackend._prompt` — and the trim lives
inside that construction only. The state mapping itself is never
mutated and never trimmed anywhere else: the same dict keeps feeding
the keyword rules backend, the ``needs_model`` routing gate and the
judgment ledger bit-identically. Trimming is a pure projection of the
*rendered text* on a copy of the field list.

Modes (``LLMBackend(state_trim=...)``, env override
``HUGRGATE_STATE_TRIM``):

- ``"off"`` (default) — today's untrimmed construction, byte for byte.
- ``"conservative"`` — the T1 cut:

  * short scalars and any field whose key or value tokens overlap the
    spec statement / allowed tokens / option_definitions are kept
    verbatim;
  * exact-name known-noise keys are dropped (identifiers, trace /
    span / session ids, timestamps, ``*_at`` / ``*_time``, ``*_hash``,
    ``latency_ms``, ``cost``, ``url`` / ``host`` / ``port``,
    ``version``; a bare ``id`` only when its value looks like a
    >=16-char hex/UUID identifier). Unknown fields are NEVER dropped
    by name;
  * non-spec-overlapping long strings are capped at 120 chars;
  * nested dict/list values are flattened one level to dotted
    ``k.sub=v`` scalar leaves (non-scalar leaves beyond depth 1 are
    dropped and recorded);
  * ``None`` / empty values and duplicate rendered values (first
    occurrence kept) are dropped.

  The projection semantics follow the house's existing minimizer
  (:mod:`hugrgate.privacy_minimize`, slice 236): an explicit,
  recorded projection of fields actually present, input never
  mutated, and a report of what was dropped.

- ``"aggressive"`` — reserved. Until the aggressive steps are
  separately parity-gated it currently applies the conservative cut;
  it never applies an un-gated cut.

Degrade contract: :func:`build_state_text` never raises for the
conservative path as used by ``_prompt`` — the caller wraps the trim
in a fallback to the untrimmed construction and records
``trim_error`` in the report. An empty-after-trim state renders as
the empty string, exactly as an empty state does today.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

__all__ = [
    "KNOWN_NOISE_KEYS",
    "LONG_STRING_CAP",
    "STATE_TRIM_MODES",
    "TrimReport",
    "build_state_text",
    "spec_token_set",
    "trim_state_text",
]

#: Modes accepted by the flag.
STATE_TRIM_MODES = ("off", "conservative", "aggressive")

#: Character cap for a non-spec-overlapping long string (T1).
LONG_STRING_CAP = 120

#: Exact-name known-noise keys (top-level or flattened leaf name).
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
    leaf = name.rsplit(".", 1)[-1]
    top = name.split(".", 1)[0]
    for candidate in (leaf, top):
        if candidate in KNOWN_NOISE_KEYS:
            return True
        if candidate.endswith(_NOISE_SUFFIXES):
            return True
    if leaf == "id" and isinstance(value, str) \
            and _ID_VALUE_RE.match(value.strip()):
        return True
    return False


def _flatten(state: Mapping) -> list[tuple[str, Any]]:
    """Top-level fields, nested values flattened one level (dotted)."""
    flat: list[tuple[str, Any]] = []
    for key, value in state.items():
        name = str(key)
        if isinstance(value, Mapping):
            if not value:
                flat.append((name, None))  # empty: dropped as empty below
            for sub_key, sub_value in value.items():
                flat.append((f"{name}.{sub_key}", sub_value))
        elif isinstance(value, (list, tuple)):
            if not value:
                flat.append((name, None))  # empty: dropped as empty below
            for idx, item in enumerate(value):
                flat.append((f"{name}.{idx}", item))
        else:
            flat.append((name, value))
    return flat


def _is_scalar(value: Any) -> bool:
    return value is None or isinstance(value, (str, int, float, bool))


def trim_state_text(state: Mapping, spec: Any, allowed: list[str],
                    mode: str = "conservative") -> tuple[str, TrimReport]:
    """Render ``state`` as trimmed ``k=v`` text plus a :class:`TrimReport`.

    Pure: ``state`` is read, never mutated. Raises only on a
    programming error in the caller's inputs; ``_prompt`` catches and
    falls back (see module docstring).
    """
    original = " ".join(f"{k}={v}" for k, v in state.items())
    report = TrimReport(mode=mode, chars_before=len(original))
    if mode == "off":
        report.chars_after = len(original)
        return original, report

    spec_tokens = spec_token_set(spec, allowed)
    seen_values: set[str] = set()
    parts: list[str] = []
    for name, value in _flatten(state):
        if not _is_scalar(value):
            # Non-scalar leaf beyond the one flatten level.
            report.dropped_fields.append(name)
            continue
        if value is None or (isinstance(value, str) and value == ""):
            report.dropped_fields.append(name)
            continue
        if _is_noise(name, value):
            report.dropped_fields.append(name)
            continue
        rendered = str(value)
        overlaps = bool((_tokens(name) | _tokens(rendered)) & spec_tokens)
        if not overlaps:
            if rendered in seen_values:
                report.dropped_fields.append(name)
                continue
            if isinstance(value, str) and len(value) > LONG_STRING_CAP:
                rendered = value[:LONG_STRING_CAP]
                report.truncated_fields.append(name)
        seen_values.add(rendered)
        parts.append(f"{name}={rendered}")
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
