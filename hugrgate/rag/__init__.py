"""hugrgate.rag — read-only RAG access to configured knowledge bases.

A small provider contract (:class:`KnowledgeProvider`) for read-only
knowledge sources, with Bifröst — Volmarr's Second Brain — as the
first provider. Configuration comes only from the environment or a
config file; see :mod:`hugrgate.rag.config`.
"""

from hugrgate.rag.base import (
    ChunkText,
    EvidenceHit,
    EvidenceResult,
    KnowledgeBaseStats,
    KnowledgeProvider,
)
from hugrgate.rag.bifrost import BifrostProvider
from hugrgate.rag.config import RagConfig, load_rag_config

__all__ = [
    "BifrostProvider",
    "ChunkText",
    "EvidenceHit",
    "EvidenceResult",
    "KnowledgeBaseStats",
    "KnowledgeProvider",
    "RagConfig",
    "load_rag_config",
]
