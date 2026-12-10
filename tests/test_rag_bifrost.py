"""RAG — read-only Bifröst access, against a real HTTP test server.

The server below is in-process but speaks the real wire shapes over
real HTTP: the standard connection (`/api/search` + `/api/chunk/<id>`
hydration) and the gate contract v1 (`/api/gate/evidence` + deep-fetch).
Nothing is mocked at the client layer — the provider's own httpx stack
makes every call.

Pinned properties: provenance on every hit, the base's search_mode /
degraded flags surfaced, min-score filtering, the TTL cache serving a
repeated query without a second wire call, chunk caching, honest
unconfigured config (None, never a fabrication), the token never
appearing in the config's repr, and GET-only access — the module
source carries no write verb at all.
"""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest

from hugrgate.rag import BifrostProvider, RagConfig, load_rag_config
from hugrgate.rag.base import KnowledgeProvider

CHUNK_TEXT = (
    'What "Safe" Truly Means — and How the Word Is Abused\n\n'
    "Written for Volmarr Wyrd, 2026-12-09. Grounded in the classical "
    "definitions of Johnson (1755) and Webster (1828). SAFE. 1. Free "
    "from danger. 2. Free from hurt.")

CHUNKS = {
    225660: {"id": 225660, "doc_id": 7971, "chunk_index": 0,
             "doc_title": "what-safe-truly-means-2026-12-09.md",
             "source": "/home/volmarr/ai/ingest/inbox/"
                       "what-safe-truly-means-2026-12-09.md",
             "content_type": "md", "text": CHUNK_TEXT},
    225661: {"id": 225661, "doc_id": 7971, "chunk_index": 1,
             "doc_title": "what-safe-truly-means-2026-12-09.md",
             "source": "/home/volmarr/ai/ingest/inbox/"
                       "what-safe-truly-means-2026-12-09.md",
             "content_type": "md", "text": "6. The test. Who is harmed?"},
}

REQUESTS: list[str] = []


class _BifrostHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # silence the test server
        pass

    def _json(self, obj, status=200):
        body = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        REQUESTS.append(parsed.path)
        if not self.headers.get("Authorization", "").startswith("Bearer "):
            return self._json({"detail": "unauthorized"}, 401)
        q = parse_qs(parsed.query)
        if parsed.path == "/api/overview":
            return self._json({"documents": 7971, "chunks": 192858})
        if parsed.path == "/api/search":
            return self._json({
                "query": q.get("q", [""])[0], "search_mode": "hybrid",
                "degraded": False, "hyde_used": False, "hyde_doc": None,
                "hits": [
                    {"id": 225660, "doc_id": 7971, "score": 0.049,
                     "sim": 0.84},
                    {"id": 225661, "doc_id": 7971, "score": 0.005,
                     "sim": 0.40},
                ]})
        if parsed.path == "/api/gate/evidence":
            return self._json({
                "query": q.get("q", [""])[0], "search_mode": "hybrid",
                "degraded": False, "took_ms": 12,
                "hits": [{"doc_id": 7971, "chunk_id": 225660,
                          "title": "what-safe-truly-means-2026-12-09.md",
                          "score": 0.049,
                          "snippet": CHUNK_TEXT[:600]}]})
        if parsed.path.startswith("/api/chunk/"):
            chunk = CHUNKS.get(int(parsed.path.rsplit("/", 1)[1]))
            if chunk is not None:
                return self._json(chunk)
        return self._json({"detail": "Not Found"}, 404)


@pytest.fixture(scope="module")
def base_url():
    server = ThreadingHTTPServer(("127.0.0.1", 0), _BifrostHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()


@pytest.fixture(autouse=True)
def _clear_requests():
    REQUESTS.clear()


def _provider(base_url, **kw):
    return BifrostProvider(RagConfig(base_url=base_url,
                                     read_token="test-token", **kw))


# --- standard connection -----------------------------------------------------------

def test_standard_search_hydrates_provenance(base_url):
    with _provider(base_url) as p:
        result = p.search("What Safe Truly Means", k=3)
    assert isinstance(p, KnowledgeProvider)
    assert result.connection == "standard"
    assert result.search_mode == "hybrid"
    assert result.degraded is False
    assert result.from_cache is False
    assert len(result.hits) == 2
    hit = result.hits[0]
    assert hit.doc_id == 7971
    assert hit.chunk_id == 225660
    assert hit.title == "what-safe-truly-means-2026-12-09.md"
    assert hit.source_path.endswith("what-safe-truly-means-2026-12-09.md")
    assert hit.score == pytest.approx(0.049)
    assert hit.snippet.startswith('What "Safe" Truly Means')


def test_min_score_drops_weak_hits(base_url):
    with _provider(base_url, min_score=0.01) as p:
        result = p.search("What Safe Truly Means", k=3)
    assert [h.chunk_id for h in result.hits] == [225660]


def test_overview(base_url):
    with _provider(base_url) as p:
        stats = p.overview()
    assert stats.documents == 7971
    assert stats.chunks == 192858


# --- gate connection -----------------------------------------------------------------

def test_gate_search_uses_the_contract(base_url):
    with _provider(base_url, connection="gate") as p:
        result = p.search("What Safe Truly Means", k=3)
        assert result.connection == "gate"
        assert len(result.hits) == 1
        hit = result.hits[0]
        assert (hit.doc_id, hit.chunk_id) == (7971, 225660)
        assert hit.title.endswith(".md")
        assert hit.snippet.startswith('What "Safe" Truly Means')
        # the cheap first pass made no chunk calls
        assert not any(r.startswith("/api/chunk/") for r in REQUESTS)
        # deep-fetch on demand brings the full chunk + source path
        chunk = p.fetch_chunk(225660)
    assert chunk.text == CHUNK_TEXT
    assert chunk.source_path.endswith("what-safe-truly-means-2026-12-09.md")
    assert chunk.doc_id == 7971


# --- the cache -------------------------------------------------------------------------

def test_repeated_query_is_served_from_cache(base_url):
    with _provider(base_url) as p:
        first = p.search("What Safe Truly Means", k=3)
        second = p.search("What Safe Truly Means", k=3)
    assert first.from_cache is False
    assert second.from_cache is True
    assert second.hits == first.hits
    assert REQUESTS.count("/api/search") == 1


def test_chunk_fetch_is_cached(base_url):
    with _provider(base_url) as p:
        p.fetch_chunk(225660)
        p.fetch_chunk(225660)
    assert REQUESTS.count("/api/chunk/225660") == 1


# --- configuration -----------------------------------------------------------------------

def test_unconfigured_is_none_never_a_fabrication(tmp_path):
    absent = tmp_path / "absent.env"
    assert load_rag_config(env={}, env_file=absent) is None
    assert load_rag_config(env={"SECOND_BRAIN_URL": "http://x"},
                           env_file=absent) is None


def test_config_from_env_and_file(tmp_path):
    env_file = tmp_path / "second-brain.env"
    env_file.write_text(
        "SECOND_BRAIN_URL=http://127.0.0.1:9\n"
        "SECOND_BRAIN_READ_TOKEN=file-token\n"
        "SECOND_BRAIN_CONNECTION=gate\n"
        "SECOND_BRAIN_RAG_MIN_SCORE=0.01\n")
    config = load_rag_config(env={}, env_file=env_file)
    assert config is not None
    assert config.connection == "gate"
    assert config.min_score == pytest.approx(0.01)
    # the environment overrides the file
    config2 = load_rag_config(
        env={"SECOND_BRAIN_CONNECTION": "standard"}, env_file=env_file)
    assert config2 is not None and config2.connection == "standard"


def test_bad_connection_is_rejected_loudly():
    with pytest.raises(ValueError):
        RagConfig(base_url="http://x", read_token="t", connection="sideways")


def test_provider_refuses_unconfigured():
    with pytest.raises(ValueError):
        BifrostProvider(None)


def test_token_never_appears_in_repr():
    config = RagConfig(base_url="http://x", read_token="s3cr3t-value")
    assert "s3cr3t-value" not in repr(config)
    assert "redacted" in repr(config)


# --- read-only, by construction -------------------------------------------------------------

def test_provider_source_is_get_only():
    source = (Path(__file__).resolve().parent.parent
              / "hugrgate" / "rag" / "bifrost.py").read_text()
    # HTTP write verbs on the client — the cache's own .put() is a
    # dict-shaped method on _TTLCache, not an HTTP verb, and is not
    # what this pins. What is pinned: no write ever reaches the wire.
    for verb in ("_client.post", "_client.put", "_client.patch",
                 "_client.delete", "_client.request(",
                 '"POST"', '"PUT"', '"PATCH"', '"DELETE"'):
        assert verb not in source, verb


def test_template_ships_placeholders_only():
    template = (Path(__file__).resolve().parent.parent / "hugrgate"
                / "rag" / "second-brain.env.template").read_text()
    assert "SECOND_BRAIN_URL=" in template
    assert "example.invalid" in template
    assert "100." not in template  # no real address, ever
