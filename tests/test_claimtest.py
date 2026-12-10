"""ClaimTest — the four questions, pinned.

``put_claim_through_the_test()`` judges a claim of "unsafe" by whether
it answers the four questions of "What Safe Truly Means" (2026-12-09):
who is harmed; what the harm is — injury, damage, or loss of what; by
what mechanism; how likely and how severe, on evidence. Presence is
checked, never truth.
"""

from __future__ import annotations

import pytest

from hugrgate.claimtest import (
    CLAIM_QUESTIONS,
    ClaimAssessment,
    ClaimQuestion,
    put_claim_through_the_test,
)

FULL = dict(
    who="The operator of the machine",
    harm="Loss of the only copy of the intake ledger (data)",
    mechanism="The tool truncates the file before writing its replacement",
    likelihood_severity="Seen twice in a week of runs; total loss each time",
)


def _without(key):
    answers = dict(FULL)
    del answers[key]
    return answers


# --- the verdict -------------------------------------------------------------

def test_all_four_answered_is_a_safety_claim():
    a = put_claim_through_the_test("This tool is unsafe.", **FULL)
    assert a.is_safety_claim
    assert a.unanswered_questions == ()
    assert len(a.answered_questions) == 4


@pytest.mark.parametrize(
    "missing", ["who", "harm", "mechanism", "likelihood_severity"])
def test_each_missing_question_fails_and_is_named(missing):
    a = put_claim_through_the_test("This tool is unsafe.", **_without(missing))
    assert not a.is_safety_claim
    assert [q.key for q in a.unanswered_questions] == [missing]
    question_text = dict(CLAIM_QUESTIONS)[missing]
    assert question_text in a.render()


def test_no_answers_at_all():
    a = put_claim_through_the_test("This is unsafe.")
    assert not a.is_safety_claim
    assert len(a.unanswered_questions) == 4


# --- what counts as an answer -------------------------------------------------

@pytest.mark.parametrize("blank", ["", "   ", "\n\t "])
def test_blank_answers_count_as_unanswered(blank):
    a = put_claim_through_the_test("This tool is unsafe.",
                                   **dict(FULL, harm=blank))
    assert not a.is_safety_claim
    assert [q.key for q in a.unanswered_questions] == ["harm"]


def test_answers_are_stripped():
    a = put_claim_through_the_test("  claim  ", who="  someone  ")
    assert a.claim == "claim"
    assert a.questions[0].answer == "someone"


@pytest.mark.parametrize("claim", ["", "   ", None])
def test_empty_claim_is_not_a_safety_claim(claim):
    a = put_claim_through_the_test(claim, **FULL)
    assert not a.is_safety_claim
    assert a.claim == ""
    assert "(none stated)" in a.render()


# --- rendering -----------------------------------------------------------------

def test_verdict_wording_pass():
    a = put_claim_through_the_test("This tool is unsafe.", **FULL)
    assert a.verdict == "Verdict: this is a safety claim."
    assert "Verdict: this is a safety claim." in a.render()


def test_verdict_wording_fail_names_what_it_is():
    a = put_claim_through_the_test("This is unsafe.")
    assert a.verdict == "Verdict: not a safety claim as it stands"
    text = a.render()
    assert "Verdict: not a safety claim as it stands" in text
    assert "a policy, a preference, a fear, a bid for control" in text


def test_render_breaks_down_every_question():
    a = put_claim_through_the_test("This tool is unsafe.", **FULL)
    text = a.render()
    for _, question in CLAIM_QUESTIONS:
        assert question in text
    assert FULL["who"] in text
    assert FULL["mechanism"] in text


# --- structure -------------------------------------------------------------------

def test_deterministic_same_inputs_same_assessment():
    a = put_claim_through_the_test("This tool is unsafe.", **FULL)
    b = put_claim_through_the_test("This tool is unsafe.", **FULL)
    assert a == b
    assert a.to_dict() == b.to_dict()


def test_to_dict_shape():
    a = put_claim_through_the_test("This tool is unsafe.", **FULL)
    d = a.to_dict()
    assert d["claim"] == "This tool is unsafe."
    assert d["is_safety_claim"] is True
    assert [q["key"] for q in d["questions"]] == [k for k, _ in CLAIM_QUESTIONS]
    assert all(q["answered"] for q in d["questions"])


def test_package_level_exports():
    import hugrgate
    assert hugrgate.put_claim_through_the_test is put_claim_through_the_test
    assert hugrgate.ClaimAssessment is ClaimAssessment
    assert hugrgate.ClaimQuestion is ClaimQuestion


# --- the corpus is the source ---------------------------------------------------

def test_claim_questions_come_from_the_corpus():
    from hugrgate.corpus import four_questions
    assert CLAIM_QUESTIONS == four_questions()


def test_render_with_reference_draws_on_the_corpus():
    a = put_claim_through_the_test("This is unsafe.")
    plain = a.render()
    rich = a.render(with_reference=True)
    assert "Reference —" not in plain
    assert "Reference — the classical definition:" in rich
    assert "Free from danger" in rich  # Johnson, from the corpus
    assert "offensive, insulting" in rich  # the honest-word table
    assert "Verdict: not a safety claim as it stands" in rich
