"""Tests for slice T2: minimal state-text trim (Lever 1).

Synthesized states only. T2 replaces the T1 "conservative" cut that
FAILED the SC6 parity battery (verdict change N03, drifts E01/E08/
N02). The minimal cut has ONE transformation — drop top-level
noise-named fields, with a spec-overlap veto — and these tests pin
that, the byte-identity of everything else, the flag/env wiring,
the metadata audit trail, and the degrade-honestly fallback.
"""

from __future__ import annotations

import copy

import pytest

from hugrgate.backends.llm import LLMBackend, LLMChoice, LLMEngine
from hugrgate.errors import BackendError
from hugrgate.spec import DecisionSpec
from hugrgate.state_trim import build_state_text, trim_state_text

TRI = DecisionSpec(
    type="categorical", options=["routine", "attention", "escalate"])
BINARY = DecisionSpec(
    type="binary", statement="Does the user request account deletion?")


class CapturingEngine(LLMEngine):
    name = "capturing-engine"

    def __init__(self, text="escalate", confidence=0.85):
        self.text = text
        self.confidence = confidence
        self.prompt = None

    def generate(self, prompt, choices, max_tokens, timeout_s):
        self.prompt = prompt
        return LLMChoice(value=self.text, confidence=self.confidence)


def _state_line(prompt: str) -> str:
    for line in prompt.splitlines():
        if line.startswith("State: "):
            return line[len("State: "):]
    raise AssertionError("no State line in prompt")


def _minimal(state, spec=TRI, allowed=None):
    return trim_state_text(state, spec, allowed or list(TRI.options),
                           mode="minimal")


# -- off mode is byte-identical -------------------------------------------

def test_off_mode_prompt_is_todays_construction():
    state = {"scene": "harbour", "nested": {"a": 1}, "note": None,
             "request_id": "ab" * 16}
    prompt_off = LLMBackend._prompt(state, TRI, list(TRI.options))
    expected_text = " ".join(f"{k}={v}" for k, v in state.items())[:2000]
    assert _state_line(prompt_off) == expected_text


def test_off_mode_report_has_no_drops():
    text, report = build_state_text(
        {"a": "x"}, TRI, list(TRI.options), mode="off")
    assert text == "a=x"
    assert report.dropped_fields == []
    assert report.chars_before == report.chars_after == 3


# -- the one transformation: top-level noise fields dropped ----------------

def test_known_noise_keys_dropped():
    state = {
        "actor": "mara",
        "request_id": "req-123",
        "trace_id": "t-1", "span_id": "s-1", "session_id": "sess-9",
        "session": "sess-9", "uuid": "u-1", "trace": "t", "span": "s",
        "timestamp": "2026-12-21T10:00:00Z", "created_at": "x",
        "start_time": "y", "latency_ms": 812, "cost": 0.01,
        "payload_hash": "deadbeef", "url": "http://example.invalid/x",
        "host": "example.invalid", "port": 8387, "version": "1.2.3",
    }
    text, report = _minimal(state)
    assert text == "actor=mara"
    for dropped in ("request_id", "trace_id", "span_id", "session_id",
                    "session", "uuid", "trace", "span", "timestamp",
                    "created_at", "start_time", "latency_ms", "cost",
                    "payload_hash", "url", "host", "port", "version"):
        assert dropped in report.dropped_fields


def test_bare_id_dropped_only_when_identifier_shaped():
    text, _ = _minimal({"id": "7", "actor": "mara"})
    assert text == "id=7 actor=mara"
    text, report = _minimal(
        {"id": "0123456789abcdef0123456789abcdef", "actor": "mara"})
    assert text == "actor=mara"
    assert "id" in report.dropped_fields
    text, report = _minimal(
        {"id": "123e4567-e89b-12d3-a456-426614174000", "actor": "mara"})
    assert text == "actor=mara"
    assert "id" in report.dropped_fields


def test_unknown_field_never_dropped_by_name():
    state = {"zanzibar_metric": "quux", "actor": "mara"}
    text, report = _minimal(state)
    assert text == "zanzibar_metric=quux actor=mara"
    assert report.dropped_fields == []


# -- T1 failure-mode regressions: everything else is byte-identical --------

def test_summary_only_state_unchanged():
    # SC6 E01: T1 dropped its only field `summary` as a duplicate
    # value and emptied the state (drift -0.3829). Minimal never
    # drops a non-noise field.
    state = {"summary": "calm"}
    text, report = _minimal(state)
    assert text == "summary=calm"
    assert report.dropped_fields == []


def test_long_summary_never_truncated():
    # SC6 E08: T1 truncated `summary` 308 -> 128 chars (drift
    # -0.1236). Minimal never truncates any value.
    long_summary = "the harbour is calm and the boats are in " * 8
    state = {"summary": long_summary.strip(), "actor": "mara"}
    text, report = _minimal(state)
    assert text == f"summary={long_summary.strip()} actor=mara"
    assert report.truncated_fields == []


def test_nested_structures_byte_identical():
    # SC6 N02/N03: T1 flattened nested values (drift -0.2431 and a
    # verdict change). Minimal never touches nested values — they
    # render exactly as the untrimmed construction renders them.
    state = {"scene": {"place": "harbour", "weather": "calm"},
             "items": ["rope", "lantern"],
             "deep": {"inner": {"too": "deep"}},
             "actor": "mara"}
    text, report = _minimal(state)
    expected = " ".join(f"{k}={v}" for k, v in state.items())
    assert text == expected
    assert report.dropped_fields == []


def test_nested_noise_named_keys_are_not_dropped():
    # The noise set applies to TOP-LEVEL names only; a nested
    # request_id is part of a kept field's value, rendered verbatim.
    state = {"scene": {"request_id": "r-1", "place": "harbour"}}
    text, report = _minimal(state)
    assert text == "scene={'request_id': 'r-1', 'place': 'harbour'}"
    assert report.dropped_fields == []


def test_duplicate_values_all_kept():
    # SC6 E01's mechanism: T1 dropped duplicate rendered values.
    # Minimal keeps every occurrence.
    state = {"first": "same words here", "second": "same words here",
             "actor": "mara"}
    text, report = _minimal(state)
    assert text == "first=same words here second=same words here actor=mara"
    assert report.dropped_fields == []


def test_none_and_empty_values_kept():
    state = {"a": None, "b": "", "c": [], "d": {}, "actor": "mara"}
    text, report = _minimal(state)
    expected = " ".join(f"{k}={v}" for k, v in state.items())
    assert text == expected
    assert report.dropped_fields == []


def test_no_noise_state_byte_identical_to_off():
    states = [
        {"actor": "mara", "threat": 2, "armed": True},
        {"summary": "a short summary"},
        {"scene": {"place": "harbour"}, "items": [1, 2, 3]},
        {"note": "z" * 500},
        {"escalate": "calm quiet morning", "note": "plain water"},
        {},
    ]
    for state in states:
        off, _ = build_state_text(state, TRI, list(TRI.options),
                                  mode="off")
        minimal, report = build_state_text(state, TRI,
                                           list(TRI.options),
                                           mode="minimal")
        assert minimal == off
        assert report.dropped_fields == []
        assert report.chars_before == report.chars_after


def test_short_scalars_kept_verbatim():
    state = {"actor": "mara", "threat": 2, "armed": True}
    text, _ = _minimal(state)
    assert text == "actor=mara threat=2 armed=True"


def test_key_that_is_an_option_token_keeps_its_value():
    # Corpus M03 shape: the key itself is decision signal.
    state = {"escalate": "calm quiet morning", "note": "plain water"}
    text, _ = _minimal(state)
    assert text == "escalate=calm quiet morning note=plain water"


# -- spec-overlap veto ------------------------------------------------------

def test_spec_overlapping_noise_key_kept_via_statement():
    spec = DecisionSpec(
        type="binary",
        statement="Was this host reported as compromised?")
    state = {"host": "example.invalid", "actor": "mara"}
    text, report = trim_state_text(state, spec, ["yes", "no"],
                                   mode="minimal")
    assert text == "host=example.invalid actor=mara"
    assert report.dropped_fields == []


def test_spec_overlapping_noise_key_kept_via_option_definitions():
    spec = DecisionSpec(
        type="categorical", options=["routine", "attention", "escalate"],
        metadata={"option_definitions": {
            "routine": "the usual url stays reachable",
            "attention": "check soon", "escalate": "act now"}})
    state = {"url": "http://example.invalid/x", "actor": "mara"}
    text, report = trim_state_text(state, spec, list(spec.options),
                                   mode="minimal")
    assert text == "url=http://example.invalid/x actor=mara"
    assert report.dropped_fields == []


def test_non_overlapping_noise_key_still_dropped_with_definitions():
    spec = DecisionSpec(
        type="categorical", options=["routine", "attention", "escalate"],
        metadata={"option_definitions": {
            "routine": "all quiet", "attention": "check soon",
            "escalate": "act now"}})
    state = {"request_id": "r-1", "actor": "mara"}
    text, report = trim_state_text(state, spec, list(spec.options),
                                   mode="minimal")
    assert text == "actor=mara"
    assert report.dropped_fields == ["request_id"]


# -- purity / empty ---------------------------------------------------------

def test_state_dict_is_never_mutated():
    state = {"scene": {"place": "harbour"}, "request_id": "r-1",
             "narrative": "z" * 300}
    snapshot = copy.deepcopy(state)
    _minimal(state)
    assert state == snapshot


def test_empty_state_and_noise_only_state_render_empty():
    text, _ = _minimal({})
    assert text == ""
    text, report = _minimal({"request_id": "r-1"})
    assert text == ""
    assert report.dropped_fields == ["request_id"]
    prompt = LLMBackend._prompt({}, TRI, list(TRI.options),
                                state_trim="minimal")
    assert "\nState: \n" in prompt


def test_noise_drop_can_rescue_signal_past_the_2000_char_cap():
    # A huge noise field first, decision token after char 2000 in
    # the untrimmed rendering (the H06 boundary shape): dropping
    # the noise field brings the signal back under the cap.
    state = {"request_id": "ab" * 1500,
             "verdict_hint": "escalate"}
    prompt = LLMBackend._prompt(state, TRI, list(TRI.options),
                                state_trim="minimal")
    assert "verdict_hint=escalate" in _state_line(prompt)
    prompt_off = LLMBackend._prompt(state, TRI, list(TRI.options))
    assert "verdict_hint" not in _state_line(prompt_off)


# -- degrade honestly ------------------------------------------------------

def test_trim_exception_falls_back_to_untrimmed(monkeypatch):
    import hugrgate.state_trim as state_trim_module

    def boom(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(state_trim_module, "trim_state_text", boom)
    text, report = build_state_text({"actor": "mara"}, TRI,
                                    list(TRI.options),
                                    mode="minimal")
    assert report.trim_error is True
    assert text == "actor=mara"


# -- flag / env wiring ------------------------------------------------------

def test_flag_default_off_and_explicit_mode(monkeypatch):
    monkeypatch.delenv("HUGRGATE_STATE_TRIM", raising=False)
    assert LLMBackend(engine=CapturingEngine()).state_trim == "off"
    backend = LLMBackend(engine=CapturingEngine(),
                         state_trim="minimal")
    assert backend.state_trim == "minimal"


def test_env_override_and_explicit_beats_env(monkeypatch):
    monkeypatch.setenv("HUGRGATE_STATE_TRIM", "minimal")
    assert LLMBackend(engine=CapturingEngine()).state_trim == "minimal"
    backend = LLMBackend(engine=CapturingEngine(), state_trim="off")
    assert backend.state_trim == "off"


def test_invalid_mode_rejected(monkeypatch):
    monkeypatch.delenv("HUGRGATE_STATE_TRIM", raising=False)
    with pytest.raises(BackendError):
        LLMBackend(engine=CapturingEngine(), state_trim="brutal")


def test_t1_modes_not_carried_into_this_branch(monkeypatch):
    monkeypatch.delenv("HUGRGATE_STATE_TRIM", raising=False)
    for legacy in ("conservative", "aggressive"):
        with pytest.raises(BackendError):
            LLMBackend(engine=CapturingEngine(), state_trim=legacy)


# -- end to end through evaluate -------------------------------------------

def test_evaluate_trims_prompt_and_records_metadata():
    engine = CapturingEngine()
    backend = LLMBackend(engine=engine, state_trim="minimal")
    state = {"actor": "mara", "request_id": "r-1",
             "narrative": "z" * 400}
    result = backend.evaluate(state, TRI)
    assert result.value == "escalate"
    assert "request_id" not in engine.prompt
    # No truncation in minimal mode: the full narrative survives
    # (up to the prompt's own 2000-char state cap).
    assert "z" * 400 in engine.prompt
    assert result.metadata["trim_dropped_fields"] == ["request_id"]
    assert result.metadata["state_chars_after"] < \
        result.metadata["state_chars_before"]
    # The caller's state is untouched.
    assert state["request_id"] == "r-1"
    assert len(state["narrative"]) == 400


def test_evaluate_off_mode_metadata_unchanged():
    engine = CapturingEngine()
    backend = LLMBackend(engine=engine)
    result = backend.evaluate({"actor": "mara"}, TRI)
    assert "state_chars_before" not in result.metadata
    assert "actor=mara" in engine.prompt
