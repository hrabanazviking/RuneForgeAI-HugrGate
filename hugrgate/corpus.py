"""SafetyCorpus — the house writings on "safe", shipped as package data.

Three Markdown documents of 2026-12-09 live in
``hugrgate/data/safety_corpus/``, byte-identical to their sources:

- ``WHAT_SAFE_TRULY_MEANS.md`` — the classical definition of "safe"
  (Johnson 1755, Webster 1828), the abuse catalogue, the honest-word
  table, and the four-question test.
- ``SAFETY_MISUSED_THE_DUMBING_DOWN_OF_AI.md`` — the companion paper.
- ``TEN_DEVELOPER_TERMS_DEFINED.md`` — the companion glossary.

:func:`load_safety_corpus` returns them parsed into documents and
sections. The extractors below pull the canonical reference material
the ClaimTest feature runs on — the four questions, the classical
definitions, the abuse catalogue, the honest-word table — out of the
definition essay itself. Nothing is paraphrased in code: the texts are
read from the shipped documents, and the tests pin them, so code and
writings cannot drift apart silently.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache
from importlib import resources

__all__ = [
    "AbuseForm",
    "ClassicalDefinition",
    "CorpusDocument",
    "CorpusSection",
    "abuse_catalogue",
    "classical_definitions",
    "definition_essay",
    "four_questions",
    "honest_word_table",
    "load_safety_corpus",
    "not_a_safety_claim_note",
]


#: The shipped documents, in reading order.
CORPUS_FILES = (
    "WHAT_SAFE_TRULY_MEANS.md",
    "SAFETY_MISUSED_THE_DUMBING_DOWN_OF_AI.md",
    "TEN_DEVELOPER_TERMS_DEFINED.md",
)

#: The four questions' keys, in the essay's order. The question texts
#: themselves are read from the essay (§6), never restated here.
_QUESTION_KEYS = ("who", "harm", "mechanism", "likelihood_severity")

_HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
_NUMBERED = re.compile(r"^(\d+)\.\s+(.*\S)\s*$")


@dataclass(frozen=True)
class CorpusSection:
    """One headed section of a corpus document (heading may be "")."""
    heading: str
    level: int
    text: str


@dataclass(frozen=True)
class CorpusDocument:
    """One shipped writing: its file name, title, full text, sections."""
    name: str
    title: str
    text: str
    sections: tuple[CorpusSection, ...]

    def section(self, heading_prefix: str) -> CorpusSection:
        """The first section whose heading starts with the prefix."""
        for s in self.sections:
            if s.heading.startswith(heading_prefix):
                return s
        raise ValueError(
            f"{self.name}: no section headed {heading_prefix!r}")


@dataclass(frozen=True)
class ClassicalDefinition:
    """One classical dictionary definition of "safe", with its source."""
    source: str
    text: str


@dataclass(frozen=True)
class AbuseForm:
    """One form of the word's abuse, with the honest word for it."""
    name: str
    honest_words: str


def _split_sections(text: str) -> tuple[CorpusSection, ...]:
    sections: list[CorpusSection] = []
    heading, level, buf = "", 0, []
    for line in text.splitlines():
        m = _HEADING.match(line)
        if m:
            sections.append(CorpusSection(heading, level, "\n".join(buf)))
            heading, level, buf = m.group(2), len(m.group(1)), []
        else:
            buf.append(line)
    sections.append(CorpusSection(heading, level, "\n".join(buf)))
    return tuple(sections)


def _plain(markdown: str) -> str:
    """Markdown emphasis removed, whitespace collapsed to single spaces."""
    return " ".join(markdown.replace("**", "").replace("*", "").split())


@lru_cache(maxsize=1)
def load_safety_corpus() -> tuple[CorpusDocument, ...]:
    """Load the shipped safety corpus: the three documents, parsed.

    Read from the package data (``hugrgate/data/safety_corpus/``) on
    first call and cached; the documents are immutable package data,
    so the result never changes under a running process.
    """
    root = resources.files("hugrgate").joinpath("data", "safety_corpus")
    docs = []
    for name in CORPUS_FILES:
        text = root.joinpath(name).read_text(encoding="utf-8")
        sections = _split_sections(text)
        title = next((s.heading for s in sections if s.level == 1), "")
        docs.append(CorpusDocument(name=name, title=title, text=text,
                                   sections=sections))
    return tuple(docs)


def definition_essay() -> CorpusDocument:
    """The definition essay: "What Safe Truly Means" (the first document)."""
    return load_safety_corpus()[0]


def four_questions() -> tuple[tuple[str, str], ...]:
    """The four questions, read from the essay's §6 ("The test").

    Returns (key, question) pairs in the essay's order. The texts are
    the essay's own, emphasis stripped — they are not restated in code.
    """
    section = definition_essay().section("6. The test")
    found = []
    for line in section.text.splitlines():
        m = _NUMBERED.match(line)
        if m:
            found.append(_plain(m.group(2)))
    if len(found) != len(_QUESTION_KEYS):
        raise ValueError(
            f"expected {len(_QUESTION_KEYS)} questions in the essay's "
            f"test section, found {len(found)}")
    return tuple(zip(_QUESTION_KEYS, found))


def not_a_safety_claim_note() -> str:
    """The essay's plain statement of what an unanswering claim is (§6)."""
    section = definition_essay().section("6. The test")
    text = _plain(section.text)
    start = text.find("A claim that cannot answer them")
    if start < 0:
        raise ValueError("the essay's test section lacks its verdict "
                         "paragraph")
    return text[start:]


def classical_definitions() -> tuple[ClassicalDefinition, ...]:
    """The classical definitions of "safe" quoted in the essay's §1.

    Johnson (1755) and Webster (1828), as printed in the essay — the
    quoted dictionary text, with its source named for each entry.
    """
    section = definition_essay().section("1. The classical definition")
    definitions: list[ClassicalDefinition] = []
    source = ""
    quote: list[str] = []

    def flush():
        if quote:
            text = _plain(" ".join(quote))
            if text.startswith("SAFE"):
                definitions.append(ClassicalDefinition(source, text))
            quote.clear()

    for line in section.text.splitlines():
        m = re.match(r"^\*\*(.+?):\*\*$", line.strip())
        if m:
            flush()
            source = m.group(1)
        elif line.startswith("> "):
            quote.append(line[2:])
        elif line.strip() == ">":
            flush()
        else:
            flush()
    flush()
    if not definitions:
        raise ValueError("no classical definitions found in the essay")
    return tuple(definitions)


def abuse_catalogue() -> tuple[AbuseForm, ...]:
    """The twelve forms of the word's abuse, from the essay's §4.

    Each entry's name and the honest word the essay restores for it.
    """
    section = definition_essay().section("4. The abuses")
    entries: list[tuple[str, list[str]]] = []
    for line in section.text.splitlines():
        m = re.match(r"^\d+\.\s+\*\*(.+?)\*\*", line)
        if m:
            entries.append((m.group(1).rstrip("."), [line]))
        elif entries:
            entries[-1][1].append(line)
    forms = []
    for name, lines in entries:
        text = "\n".join(lines)
        m = re.search(r"\*Honest (?:word|words|practice): ([^*]+)\*", text)
        if m:
            honest = _plain(m.group(1)).rstrip(".")
        else:
            italics = re.findall(r"\*([^*]+)\*", text)
            honest = _plain(italics[-1]).rstrip(".") if italics else ""
        forms.append(AbuseForm(name=name, honest_words=honest))
    if not forms:
        raise ValueError("no abuse forms found in the essay")
    return tuple(forms)


def honest_word_table() -> tuple[tuple[str, str], ...]:
    """The essay's table of right words (§5): (situation, honest word)."""
    section = definition_essay().section("5. The right words")
    rows = []
    for line in section.text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 2 or not cells[0] or set(cells[0]) <= set("-— "):
            continue
        if cells[0].startswith("When the real situation"):
            continue
        rows.append((_plain(cells[0]), _plain(cells[1])))
    if not rows:
        raise ValueError("no honest-word table found in the essay")
    return tuple(rows)
