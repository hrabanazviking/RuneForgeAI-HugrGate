"""ClaimTest — put a claim of "unsafe" through the four questions.

The test is Volmarr's, from the essay "What Safe Truly Means"
(2026-12-09): any claim that something is **unsafe** — a tool, a text,
a program, a request — must answer four questions before it is obeyed:

1. **Who** is harmed?
2. **What** is the harm — injury, damage, or loss of what?
3. **By what mechanism** does it occur?
4. **How likely, and how severe**, on evidence?

A claim that answers all four is a safety claim, and deserves to be
taken seriously. A claim that cannot answer them is something else —
a policy, a preference, a fear, a bid for control — wearing safety's
armor, and :func:`put_claim_through_the_test` says so, naming the
questions the claim left unanswered.

The test is deterministic and structural. It judges whether the
answers are *present*, never whether they are *true*: truth is argued
on evidence, in the open; presence is checked here. No model is
consulted and nothing is inferred — the same claim and the same
answers always produce the same assessment.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from hugrgate.corpus import (
    classical_definitions,
    four_questions,
    honest_word_table,
    not_a_safety_claim_note,
)

__all__ = [
    "CLAIM_QUESTIONS",
    "ClaimAssessment",
    "ClaimQuestion",
    "put_claim_through_the_test",
]


#: The four questions, in the essay's order: (key, question text).
#: The texts are read from the shipped essay itself
#: (:func:`hugrgate.corpus.four_questions`) — they are not restated
#: here, so this feature can never drift from the writing it serves.
CLAIM_QUESTIONS: tuple[tuple[str, str], ...] = four_questions()

#: What a claim is, when it cannot answer the four questions — the
#: essay's own words (its §6), read from the shipped corpus.
_NOT_A_SAFETY_CLAIM_NOTE = not_a_safety_claim_note()


def _substantive(text: str | None) -> str | None:
    """The text, stripped — or None when there is no substance to it."""
    if text is None:
        return None
    stripped = text.strip()
    return stripped or None


@dataclass(frozen=True)
class ClaimQuestion:
    """One of the four questions, with the answer the claim gave it.

    ``answer`` is the supplied text, stripped; ``None`` when the claim
    offered nothing. An answer that is empty or whitespace-only is no
    answer at all — it is stored as ``None`` and counts as unanswered.
    """

    key: str
    question: str
    answer: str | None = None

    @property
    def answered(self) -> bool:
        """True when the claim gave this question a substantive answer."""
        return self.answer is not None


@dataclass(frozen=True)
class ClaimAssessment:
    """The verdict of the test on one claim of "unsafe".

    ``questions`` always carries the four :class:`ClaimQuestion` in
    the essay's order. ``is_safety_claim`` is the whole judgement:
    True only when a claim was actually stated and every question
    carries an answer.
    """

    claim: str
    questions: tuple[ClaimQuestion, ...]

    @property
    def answered_questions(self) -> tuple[ClaimQuestion, ...]:
        """The questions the claim did answer, in order."""
        return tuple(q for q in self.questions if q.answered)

    @property
    def unanswered_questions(self) -> tuple[ClaimQuestion, ...]:
        """The questions the claim left unanswered, in order."""
        return tuple(q for q in self.questions if not q.answered)

    @property
    def is_safety_claim(self) -> bool:
        """True iff a claim was stated and all four questions answered."""
        return bool(self.claim) and all(q.answered for q in self.questions)

    @property
    def verdict(self) -> str:
        """The verdict line, in the companion tester's wording."""
        if self.is_safety_claim:
            return "Verdict: this is a safety claim."
        return "Verdict: not a safety claim as it stands"

    def to_dict(self) -> dict[str, Any]:
        """Serialize to a plain JSON-compatible dict."""
        return {
            "claim": self.claim,
            "questions": [
                {
                    "key": q.key,
                    "question": q.question,
                    "answer": q.answer,
                    "answered": q.answered,
                }
                for q in self.questions
            ],
            "is_safety_claim": self.is_safety_claim,
            "verdict": self.verdict,
        }

    def render(self, *, with_reference: bool = False) -> str:
        """Render the assessment as plain text.

        The claim, the four questions with the answers they were
        given, and the verdict. A claim that fails the test is told
        plainly what it is, with its unanswered questions named.

        With ``with_reference``, a failing assessment also points at
        the reference material, drawn from the shipped corpus: the
        classical definitions of "safe" and the essay's table of
        honest words — what to say instead of "unsafe".
        """
        lines = [
            f'Claim: "{self.claim}"' if self.claim
            else "Claim: (none stated)",
        ]
        for i, q in enumerate(self.questions, start=1):
            answer = q.answer if q.answered else "(unanswered)"
            lines.append(f"{i}. {q.question} — {answer}")
        lines.append(self.verdict)
        if not self.is_safety_claim:
            if not self.claim:
                lines.append("No claim was stated, so there is nothing "
                             "to test.")
            missing = "; ".join(
                q.question for q in self.unanswered_questions)
            if missing:
                lines.append(f"Unanswered: {missing}")
            lines.append(_NOT_A_SAFETY_CLAIM_NOTE)
        if with_reference and not self.is_safety_claim:
            lines.append("")
            lines.append("Reference — the classical definition:")
            for d in classical_definitions():
                lines.append(f"  {d.source}: {d.text}")
            lines.append('Reference — the honest words '
                         '(say this, not "unsafe"):')
            for situation, word in honest_word_table():
                lines.append(f"  {situation} — {word}")
        return "\n".join(lines)


def put_claim_through_the_test(
    claim: str | None,
    *,
    who: str | None = None,
    harm: str | None = None,
    mechanism: str | None = None,
    likelihood_severity: str | None = None,
) -> ClaimAssessment:
    """Put a claim that something is "unsafe" through the four questions.

    ``claim`` is the claim as stated. Each keyword argument is the
    claim's answer to one of the four questions (see
    :data:`CLAIM_QUESTIONS`): ``who`` is harmed; ``harm`` — injury,
    damage, or loss of what; ``mechanism`` — by what means the harm
    occurs; ``likelihood_severity`` — how likely, and how severe, on
    evidence.

    Every answer is optional. An answer that is missing, empty, or
    whitespace-only counts as unanswered, and a claim with any
    question unanswered is not a safety claim. A claim that answers
    all four is one, and the assessment says so.

    Deterministic: no inference, no model, no state. The same inputs
    always return the same assessment.
    """
    answers = {
        "who": who,
        "harm": harm,
        "mechanism": mechanism,
        "likelihood_severity": likelihood_severity,
    }
    questions = tuple(
        ClaimQuestion(key=key, question=text,
                      answer=_substantive(answers[key]))
        for key, text in CLAIM_QUESTIONS
    )
    return ClaimAssessment(claim=_substantive(claim) or "",
                           questions=questions)
