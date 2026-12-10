"""Read-only knowledge access — the provider contract and result types.

A :class:`KnowledgeProvider` is a read-only window into a knowledge
base HugrGate has been given access to: it can report the base's size,
search it for evidence, and fetch one chunk in full. There is no verb
in this contract that can write, ingest, or delete — read-only is a
property of the interface, not a promise in a docstring.

Further databases join by implementing this protocol and registering
in configuration; the first provider is Bifröst, Volmarr's Second
Brain (:mod:`hugrgate.rag.bifrost`).

Every result carries its provenance — document id, chunk id, title,
source path, score — and its honesty flags: the search mode the base
reported and whether it answered in degraded mode. A degraded answer
is labelled degraded, never dressed as a full one.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

__all__ = [
    "ChunkText",
    "EvidenceHit",
    "EvidenceResult",
    "KnowledgeBaseStats",
    "KnowledgeProvider",
]


@dataclass(frozen=True)
class EvidenceHit:
    """One piece of evidence: where it lives, and how strongly it hit.

    ``snippet`` is a short excerpt (about 600 characters) — enough to
    judge relevance before paying for a full chunk fetch. On the gate
    connection the contract carries no source path; ``source_path`` is
    then empty until the chunk is deep-fetched, and says so by being
    empty rather than by inventing one.
    """
    doc_id: int
    chunk_id: int
    title: str
    source_path: str
    score: float
    snippet: str


@dataclass(frozen=True)
class EvidenceResult:
    """The answer to one search: hits plus the base's own honesty flags."""
    query: str
    hits: tuple[EvidenceHit, ...]
    search_mode: str
    degraded: bool
    connection: str
    from_cache: bool = False
    latency_ms: float = 0.0


@dataclass(frozen=True)
class ChunkText:
    """One chunk in full, with its provenance."""
    chunk_id: int
    doc_id: int
    title: str
    source_path: str
    text: str
    chunk_index: int = 0
    content_type: str = ""


@dataclass(frozen=True)
class KnowledgeBaseStats:
    """The size of a knowledge base: documents and chunks."""
    documents: int
    chunks: int


@runtime_checkable
class KnowledgeProvider(Protocol):
    """A read-only knowledge source. GET-shaped by construction."""

    def overview(self) -> KnowledgeBaseStats:
        """The base's size: document and chunk counts."""
        ...

    def search(self, query: str, *, k: int = 3,
               hyde: bool = False) -> EvidenceResult:
        """Search the base; at most ``k`` evidence hits, provenance on each."""
        ...

    def fetch_chunk(self, chunk_id: int) -> ChunkText:
        """Fetch one chunk in full, by id."""
        ...

    def close(self) -> None:
        """Release the provider's connections."""
        ...
