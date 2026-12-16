"""Daily forge 2026-12-16: DecisionSpec validation hardening.

Before this slice, ordinal/multilabel entries were never checked to be
non-empty strings (categorical options already were), and numeric bounds
accepted NaN, infinities and bools while a string bound escaped as a raw
TypeError instead of SpecError.  Every case below failed (was accepted or
raised the wrong error) before the fix.
"""
from __future__ import annotations
import pytest
from hugrgate.errors import SpecError
from hugrgate.spec import DecisionSpec

@pytest.mark.parametrize("levels", [["low", ""], ["low", 3], ["low", None]])
def test_ordinal_levels_must_be_non_empty_strings(levels):
    with pytest.raises(SpecError):
        DecisionSpec(type="ordinal", levels=levels)

@pytest.mark.parametrize("labels", [[""], [3], [None], ["ok", ""]])
def test_multilabel_labels_must_be_non_empty_strings(labels):
    with pytest.raises(SpecError):
        DecisionSpec(type="multilabel", labels=labels)

@pytest.mark.parametrize("minimum,maximum", [
    (float("nan"), 1.0), (0.0, float("nan")),
    (0.0, float("inf")), (float("-inf"), 1.0),
    (True, 2.0), (0.0, False), ("0", 1.0), (0.0, "1"),
])
def test_numeric_bounds_must_be_finite_real_numbers(minimum, maximum):
    with pytest.raises(SpecError):
        DecisionSpec(type="numeric", minimum=minimum, maximum=maximum)

def test_valid_specs_still_accepted():
    assert DecisionSpec(type="ordinal", levels=["low", "high"]).value_space() == ["low", "high"]
    assert DecisionSpec(type="multilabel", labels=["a"]).value_space() == ["a"]
    s = DecisionSpec(type="numeric", minimum=0, maximum=10)  # ints are real bounds
    assert (s.minimum, s.maximum) == (0, 10)
    assert DecisionSpec(type="numeric", minimum=-1.5, maximum=2.5).type == "numeric"

def test_from_dict_rejects_nan_numeric_bound():
    with pytest.raises(SpecError):
        DecisionSpec.from_dict({"type": "numeric", "minimum": float("nan"), "maximum": 1.0})
