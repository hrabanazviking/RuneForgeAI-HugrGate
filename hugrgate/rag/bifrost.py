"""BifrostProvider — super-rapid read-only RAG access to Bifröst.

Bifröst is Volmarr's Second Brain. This provider gives an installed
HugrGate a fast, read-only window into it — and, through the
:class:`hugrgate.rag.base.KnowledgeProvider` contract, into any
knowledge base configured the same way later.

Two connection kinds, selected by configuration
(``SECOND_BRAIN_CONNECTION``):

- ``standard`` — ``GET /api/search`` returns chunk ids and scores;
  each hit is hydrated from ``GET /api/chunk/<id>`` (title, source,
  text), the same two-stage shape the brain's own read tooling uses.
- ``gate`` — ``GET /api/gate/evidence`` is the cheap first pass built
  for yes/no systems: compact hits with snippets inline. A full chunk
  is deep-fetched via ``GET /api/chunk/<id>`` only when a snippet is
  not enough.

Read-only is absolute: the only HTTP verb this module issues is GET,
and a test pins that. Speed is structural, not hoped for: one
persistent ``httpx`` client (connections are reused, never spawned
per call), small default ``k``, tight timeouts, and a bounded
in-memory cache with a TTL — repeated queries and chunk fetches are
served from memory and say so (``from_cache``).

Search honesty is preserved end to end: the base's ``search_mode``
and ``degraded`` flags ride on every result, and hits below the
configured minimum score are dropped before they are returned.
"""

from __future__ import annotations

import threading
import time
from collections import OrderedDict
from dataclasses import replace
from typing import Any

import httpx

from hugrgate.errors import BackendUnavailable
from hugrgate.rag.base import (
    ChunkText,
    EvidenceHit,
    EvidenceResult,
    KnowledgeBaseStats,
)
from hugrgate.rag.config import RagConfig

__all__ = [
    "BifrostProvider",
]


#: Snippet length for hydrated hits — the gate contract's own size.
_SNIPPET_CHARS = 600

#: The gate contract caps k at 10; the standard search tolerates more.
_GATE_MAX_K = 10
_STANDARD_MAX_K = 50


class _TTLCache:
    """A bounded in-memory cache: LRU eviction, per-entry TTL."""

    def __init__(self, max_entries: int, ttl_s: float) -> None:
        self._max = max_entries
        self._ttl = ttl_s
        self._entries: OrderedDict[Any, tuple[float, Any]] = OrderedDict()
        self._lock = threading.Lock()

    def get(self, key: Any) -> Any | None:
        now = time.monotonic()
        with self._lock:
            item = self._entries.get(key)
            if item is None:
                return None
            stored, value = item
            if now - stored > self._ttl:
                del self._entries[key]
                return None
            self._entries.move_to_end(key)
            return value

    def put(self, key: Any, value: Any) -> None:
        with self._lock:
            self._entries[key] = (time.monotonic(), value)
            self._entries.move_to_end(key)
            while len(self._entries) > self._max:
                self._entries.popitem(last=False)


class BifrostProvider:
    """Read-only access to one Bifröst, over one persistent client.

    Build from configuration, never from literals:

        config = load_rag_config()          # None when unconfigured
        provider = BifrostProvider(config)  # ValueError when None
    """

    def __init__(self, config: RagConfig,
                 *, client: httpx.Client | None = None) -> None:
        if config is None:
            raise ValueError(
                "BifrostProvider requires a RagConfig; "
                "load_rag_config() returned None — the source is "
                "unconfigured, and an unconfigured source is reported, "
                "never fabricated")
        self._config = config
        self._client = client or httpx.Client(
            base_url=config.base_url,
            timeout=config.timeout_s,
            headers={"Authorization": f"Bearer {config.read_token}"},
        )
        self._search_cache = _TTLCache(config.cache_max_entries,
                                       config.cache_ttl_s)
        self._chunk_cache = _TTLCache(config.cache_max_entries,
                                      config.cache_ttl_s)

    # -- the provider contract -------------------------------------------------

    def overview(self) -> KnowledgeBaseStats:
        """The base's size: document and chunk counts."""
        data = self._get_json("/api/overview")
        return KnowledgeBaseStats(documents=int(data["documents"]),
                                  chunks=int(data["chunks"]))

    def search(self, query: str, *, k: int = 0,
               hyde: bool = False) -> EvidenceResult:
        """Search the base; at most ``k`` evidence hits, provenance on each.

        ``k=0`` means the configured default. Hits below the
        configured minimum score are dropped. A repeated identical
        query inside the cache TTL is served from memory and reports
        ``from_cache``.
        """
        k = k if k >= 1 else self._config.default_k
        cap = _GATE_MAX_K if self._config.connection == "gate" \
            else _STANDARD_MAX_K
        k = min(k, cap)
        key = (self._config.connection, query, k, hyde)
        started = time.perf_counter()
        cached = self._search_cache.get(key)
        if cached is not None:
            return replace(cached, from_cache=True,
                           latency_ms=(time.perf_counter() - started) * 1000)
        if self._config.connection == "gate":
            result = self._search_gate(query, k)
        else:
            result = self._search_standard(query, k, hyde)
        result = replace(result,
                         latency_ms=(time.perf_counter() - started) * 1000)
        self._search_cache.put(key, result)
        return result

    def fetch_chunk(self, chunk_id: int) -> ChunkText:
        """Fetch one chunk in full, by id (cached inside the TTL)."""
        cached = self._chunk_cache.get(chunk_id)
        if cached is not None:
            return cached
        data = self._get_json(f"/api/chunk/{chunk_id}")
        chunk = ChunkText(
            chunk_id=int(data["id"]),
            doc_id=int(data["doc_id"]),
            title=str(data.get("doc_title", "")),
            source_path=str(data.get("source", "")),
            text=str(data.get("text", "")),
            chunk_index=int(data.get("chunk_index", 0)),
            content_type=str(data.get("content_type", "")),
        )
        self._chunk_cache.put(chunk_id, chunk)
        return chunk

    def close(self) -> None:
        """Close the persistent client and its connections."""
        self._client.close()

    def __enter__(self) -> BifrostProvider:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    # -- connection kinds ---------------------------------------------------------

    def _search_standard(self, query: str, k: int,
                         hyde: bool) -> EvidenceResult:
        data = self._get_json("/api/search", params={
            "q": query, "k": k, "hyde": 1 if hyde else 0})
        hits = []
        for raw in data.get("hits", []):
            score = float(raw.get("score", 0.0))
            if not self._keeps(score):
                continue
            chunk = self.fetch_chunk(int(raw["id"]))
            hits.append(EvidenceHit(
                doc_id=int(raw["doc_id"]),
                chunk_id=int(raw["id"]),
                title=chunk.title,
                source_path=chunk.source_path,
                score=score,
                snippet=chunk.text[:_SNIPPET_CHARS],
            ))
        return EvidenceResult(
            query=str(data.get("query", query)),
            hits=tuple(hits),
            search_mode=str(data.get("search_mode", "")),
            degraded=bool(data.get("degraded", False)),
            connection="standard",
        )

    def _search_gate(self, query: str, k: int) -> EvidenceResult:
        data = self._get_json("/api/gate/evidence", params={
            "q": query, "k": k})
        hits = []
        for raw in data.get("hits", []):
            score = float(raw.get("score", 0.0))
            if not self._keeps(score):
                continue
            hits.append(EvidenceHit(
                doc_id=int(raw["doc_id"]),
                chunk_id=int(raw["chunk_id"]),
                title=str(raw.get("title", "")),
                # The gate contract carries no source path; the chunk
                # deep-fetch provides it. Empty, honestly.
                source_path="",
                score=score,
                snippet=str(raw.get("snippet", "")),
            ))
        return EvidenceResult(
            query=str(data.get("query", query)),
            hits=tuple(hits),
            search_mode=str(data.get("search_mode", "")),
            degraded=bool(data.get("degraded", False)),
            connection="gate",
        )

    # -- plumbing -------------------------------------------------------------------

    def _keeps(self, score: float) -> bool:
        return (self._config.min_score is None
                or score >= self._config.min_score)

    def _get_json(self, path: str,
                  params: dict[str, Any] | None = None) -> dict[str, Any]:
        try:
            response = self._client.get(path, params=params)
            response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise BackendUnavailable(
                f"Bifröst answered HTTP {exc.response.status_code} "
                f"for {path}") from exc
        except httpx.TransportError as exc:
            raise BackendUnavailable(
                f"Bifröst unreachable at {path}: {exc}") from exc
        data = response.json()
        if not isinstance(data, dict):
            raise BackendUnavailable(
                f"Bifröst answered {path} with a non-object body")
        return data
