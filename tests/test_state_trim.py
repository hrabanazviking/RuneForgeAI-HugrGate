"""Tests for slice T1: conservative state-text trim (Lever 1).

Synthesized states only. The trim lives inside LLMBackend._prompt;
these tests pin the conservative cut, the off-mode identity, the
flag/env wiring, the metadata audit trail, and the degrade-honestly
fallback.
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


# -- conservative cut ------------------------------------------------------

def test_short_scalars_kept_verbatim():
    state = {"actor": "mara", "threat": 2, "armed": True}
    text, _ = trim_state_text(state, TRI, list(TRI.options))
    assert text == "actor=mara threat=2 armed=True"


def test_known_noise_keys_dropped():
    state = {
        "actor": "mara",
        "request_id": "req-123",
        "trace_id": "t-1", "span_id": "s-1", "session_id": "sess-9",
        "timestamp": "2026-12-21T10:00:00Z", "created_at": "x",
        "start_time": "y", "latency_ms": 812, "cost": 0.01,
        "payload_hash": "deadbeef", "url": "http://example.invalid/x",
        "host": "example.invalid", "port": 8387, "version": "1.2.3",
    }
    text, report = trim_state_text(state, TRI, list(TRI.options))
    assert text == "actor=mara"
    for dropped in ("request_id", "trace_id", "span_id", "session_id",
                    "timestamp", "created_at", "start_time", "latency_ms",
                    "cost", "payload_hash", "url", "host", "port", "version"):
        assert dropped in report.dropped_fields


def test_bare_id_dropped_only_when_identifier_shaped():
    text, _ = trim_state_text({"id": "7", "actor": "mara"},
                              TRI, list(TRI.options))
    assert text == "id=7 actor=mara"
    text, report = trim_state_text(
        {"id": "0123456789abcdef0123456789abcdef", "actor": "mara"},
        TRI, list(TRI.options))
    assert text == "actor=mara"
    assert "id" in report.dropped_fields


def test_unknown_field_never_dropped_by_name():
    state = {"zanzibar_metric": "quux", "actor": "mara"}
    text, report = trim_state_text(state, TRI, list(TRI.options))
    assert "zanzibar_metric=quux" in text
    assert "zanzibar_metric" not in report.dropped_fields


def test_long_non_overlapping_string_capped_at_120():
    state = {"narrative": "z" * 400, "actor": "mara"}
    text, report = trim_state_text(state, TRI, list(TRI.options))
    assert "narrative=" + "z" * 120 in text
    assert "z" * 121 not in text
    assert report.truncated_fields == ["narrative"]


def test_spec_overlapping_long_string_kept_verbatim():
    long_value = ("the user asked for account deletion " * 10).strip()
    assert len(long_value) > 120
    text, report = trim_state_text({"note": long_value}, BINARY,
                                   ["yes", "no"])
    assert text == f"note={long_value}"
    assert report.truncated_fields == []


def test_key_that_is_an_option_token_keeps_its_value():
    # Corpus M03 shape: the key itself is decision signal.
    state = {"escalate": "calm quiet morning", "note": "plain water"}
    text, _ = trim_state_text(state, TRI, list(TRI.options))
    assert "escalate=calm quiet morning" in text


def test_nested_values_flatten_one_level():
    state = {"scene": {"place": "harbour", "weather": "calm"},
             "items": ["rope", "lantern"],
             "deep": {"inner": {"too": "deep"}}}
    text, report = trim_state_text(state, TRI, list(TRI.options))
    assert "scene.place=harbour" in text
    assert "scene.weather=calm" in text
    assert "items.0=rope" in text
    assert "items.1=lantern" in text
    assert "deep.inner" in report.dropped_fields
    assert "{" not in text  # no Python-repr noise


def test_none_and_empty_dropped():
    state = {"a": None, "b": "", "c": [], "d": {}, "actor": "mara"}
    text, report = trim_state_text(state, TRI, list(TRI.options))
    assert text == "actor=mara"
    assert set(report.dropped_fields) == {"a", "b", "c", "d"}


def test_duplicate_values_keep_first_only():
    state = {"first": "same words here", "second": "same words here",
             "actor": "mara"}
    text, report = trim_state_text(state, TRI, list(TRI.options))
    assert text == "first=same words here actor=mara"
    assert report.dropped_fields == ["second"]


def test_state_dict_is_never_mutated():
    state = {"scene": {"place": "harbour"}, "request_id": "r-1",
             "narrative": "z" * 300}
    snapshot = copy.deepcopy(state)
    trim_state_text(state, TRI, list(TRI.options))
    assert state == snapshot


def test_empty_state_and_empty_after_trim_render_empty():
    text, _ = trim_state_text({}, TRI, list(TRI.options))
    assert text == ""
    text, _ = trim_state_text({"request_id": "r-1"}, TRI, list(TRI.options))
    assert text == ""
    prompt = LLMBackend._prompt({}, TRI, list(TRI.options),
                                state_trim="conservative")
    assert "\nState: \n" in prompt


def test_trim_rescues_signal_past_the_2000_char_cap():
    # Noise + verbose filler first, decision token after char 2000 in
    # the untrimmed rendering (the H06 boundary shape): trimming the
    # filler brings the signal back under the cap.
    state = {"request_id": "ab" * 16,
             "filler": "z" * 2500,
             "verdict_hint": "escalate"}
    prompt = LLMBackend._prompt(state, TRI, list(TRI.options),
                                state_trim="conservative")
    assert "verdict_hint=escalate" in _state_line(prompt)
    prompt_off = LLMBackend._prompt(state, TRI, list(TRI.options))
    assert "verdict_hint" not in _state_line(prompt_off)


def test_aggressive_currently_applies_the_conservative_cut():
    state = {"narrative": "z" * 400, "request_id": "r-1", "actor": "mara"}
    conservative, _ = trim_state_text(state, TRI, list(TRI.options),
                                      mode="conservative")
    aggressive, _ = trim_state_text(state, TRI, list(TRI.options),
                                    mode="aggressive")
    assert aggressive == conservative


# -- degrade honestly ------------------------------------------------------

def test_trim_exception_falls_back_to_untrimmed(monkeypatch):
    # Any exception inside the trim must fall back to the untrimmed
    # construction, flagged in the report, never raise.
    import hugrgate.state_trim as state_trim_module

    def boom(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(state_trim_module, "trim_state_text", boom)
    text, report = build_state_text({"actor": "mara"}, TRI,
                                    list(TRI.options),
                                    mode="conservative")
    assert report.trim_error is True
    assert text == "actor=mara"


# -- flag / env wiring ------------------------------------------------------

def test_flag_default_off_and_explicit_mode(monkeypatch):
    monkeypatch.delenv("HUGRGATE_STATE_TRIM", raising=False)
    assert LLMBackend(engine=CapturingEngine()).state_trim == "off"
    backend = LLMBackend(engine=CapturingEngine(),
                         state_trim="conservative")
    assert backend.state_trim == "conservative"


def test_env_override_and_explicit_beats_env(monkeypatch):
    monkeypatch.setenv("HUGRGATE_STATE_TRIM", "conservative")
    assert LLMBackend(engine=CapturingEngine()).state_trim == "conservative"
    backend = LLMBackend(engine=CapturingEngine(), state_trim="off")
    assert backend.state_trim == "off"


def test_invalid_mode_rejected(monkeypatch):
    monkeypatch.delenv("HUGRGATE_STATE_TRIM", raising=False)
    with pytest.raises(BackendError):
        LLMBackend(engine=CapturingEngine(), state_trim="brutal")


# -- end to end through evaluate -------------------------------------------

def test_evaluate_trims_prompt_and_records_metadata():
    engine = CapturingEngine()
    backend = LLMBackend(engine=engine, state_trim="conservative")
    state = {"actor": "mara", "request_id": "r-1",
             "narrative": "z" * 400}
    result = backend.evaluate(state, TRI)
    assert result.value == "escalate"
    assert "request_id" not in engine.prompt
    assert "z" * 121 not in engine.prompt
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
