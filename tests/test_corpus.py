"""SafetyCorpus — the shipped writings, pinned.

The three Markdown documents of 2026-12-09 ship as package data under
``hugrgate/data/safety_corpus/``, byte-identical to their sources
(hashes pinned below). The loader returns all three, and the canonical
reference material — the four questions, the classical definitions,
the abuse catalogue, the honest-word table — is extracted from the
definition essay itself, never restated in code.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from hugrgate.corpus import (
    CORPUS_FILES,
    abuse_catalogue,
    classical_definitions,
    definition_essay,
    four_questions,
    honest_word_table,
    load_safety_corpus,
    not_a_safety_claim_note,
)

DATA = Path(__file__).resolve().parent.parent / "hugrgate" / "data" / "safety_corpus"

SOURCE_SHA256 = {
    "WHAT_SAFE_TRULY_MEANS.md":
        "ab2a829b5ade9867b687e0a01c387e374b45c7c8b063430f95740468e99eac8c",
    "SAFETY_MISUSED_THE_DUMBING_DOWN_OF_AI.md":
        "501f479c8d5b933c4b022eb37623dc02a8edc25250a9e1a20ca9a0640215ad68",
    "TEN_DEVELOPER_TERMS_DEFINED.md":
        "7bcf223ade13271be417ce3407f2d3bdffea44d9ed3ebc2456aa2f287c9453c0",
}


# --- the shipped files -----------------------------------------------------------

def test_corpus_files_present_and_byte_identical_to_sources():
    for name, digest in SOURCE_SHA256.items():
        path = DATA / name
        assert path.is_file(), name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, name


def test_loader_returns_all_three_documents():
    docs = load_safety_corpus()
    assert [d.name for d in docs] == list(CORPUS_FILES)
    assert docs[0].title.startswith('What "Safe" Truly Means')
    assert docs[1].title.startswith("Safety, Misused")
    assert docs[2].title.startswith("Ten Developer Terms")
    assert all(d.sections for d in docs)
    assert load_safety_corpus() is docs  # cached, immutable data


def test_essay_sections_are_addressable():
    essay = definition_essay()
    assert essay.section("6. The test").heading == "6. The test"
    assert essay.section("4. The abuses").heading.startswith("4. The abuses")


# --- the canonical extracts ---------------------------------------------------------

def test_four_questions_are_the_essays_own():
    assert four_questions() == (
        ("who", "Who is harmed?"),
        ("harm", "What is the harm — injury, damage, or loss of what?"),
        ("mechanism", "By what mechanism does it occur?"),
        ("likelihood_severity", "How likely, and how severe, on evidence?"),
    )


def test_classical_definitions_johnson_and_webster():
    defs = classical_definitions()
    assert len(defs) == 3
    assert defs[0].source.startswith("Johnson")
    assert "Free from danger" in defs[0].text
    assert defs[1].source.startswith("Webster")
    assert "safe from the malice of foes" in defs[1].text
    assert defs[2].text.startswith("SAFETY, n.")
    assert "exemption from hurt, injury, or loss" in defs[2].text


def test_abuse_catalogue_twelve_forms_with_honest_words():
    forms = abuse_catalogue()
    assert len(forms) == 12
    assert forms[0].name == "Blanket censorship"
    assert forms[0].honest_words == "prohibited, unapproved"
    names = [f.name for f in forms]
    assert "Asymmetric safety" in names
    assert "Unlimited precaution" in names
    assert all(f.honest_words for f in forms)


def test_honest_word_table_ten_rows():
    rows = dict(honest_word_table())
    assert len(rows) == 10
    assert rows["Someone is offended"] == "offensive, insulting"
    assert rows["Someone disagrees"] == "contested, disputed"
    assert rows["We simply will not allow it"].startswith("prohibited")


def test_not_a_safety_claim_note_is_the_essays_verdict():
    note = not_a_safety_claim_note()
    assert note.startswith("A claim that cannot answer them is something else")
    assert "a policy, a preference, a fear, a bid for control" in note
    assert "wearing safety's armor" in note
