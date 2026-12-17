"""Daily forge 2026-12-17: RagConfig numeric-field hardening.

Before this slice, RagConfig validated only emptiness, the connection
kind, timeout_s <= 0 and default_k < 1 with plain comparisons:
- min_score was never validated: NaN made BifrostProvider._keeps drop
  EVERY hit (score >= NaN is always False) and inf dropped all too --
  a silent accuracy failure from one bad env value.
- timeout_s=float('nan') passed (nan <= 0 is False), cache_ttl_s=nan
  made _TTLCache entries never expire, cache_max_entries=-1 made
  _TTLCache.put raise KeyError on an empty cache.
- load_rag_config let float('abc') escape with a message that never
  named SECOND_BRAIN_RAG_MIN_SCORE.
"""
from __future__ import annotations

import pytest

from hugrgate.rag import RagConfig, load_rag_config

BASE = {"base_url": "http://x", "read_token": "t"}


@pytest.mark.parametrize("kw", [
    {"min_score": float("nan")}, {"min_score": float("inf")},
    {"min_score": float("-inf")}, {"min_score": "0.5"},
    {"min_score": True},
    {"timeout_s": float("nan")}, {"timeout_s": float("inf")},
    {"timeout_s": "5"}, {"timeout_s": True}, {"timeout_s": 0},
    {"cache_ttl_s": float("nan")}, {"cache_ttl_s": float("inf")},
    {"cache_ttl_s": -1.0}, {"cache_ttl_s": "60"},
    {"cache_max_entries": 0}, {"cache_max_entries": -1},
    {"cache_max_entries": 2.5}, {"cache_max_entries": True},
    {"default_k": 0}, {"default_k": 2.5}, {"default_k": True},
])
def test_rag_config_rejects_non_real_or_non_finite_numbers(kw):
    with pytest.raises(ValueError):
        RagConfig(**{**BASE, **kw})


def test_valid_rag_config_still_accepted():
    c = RagConfig(**BASE, min_score=0.01, timeout_s=2, cache_ttl_s=0,
                  cache_max_entries=1, default_k=1)
    assert c.min_score == pytest.approx(0.01)
    c2 = RagConfig(**BASE)
    assert c2.min_score is None and c2.timeout_s == 5.0


def test_load_rag_config_bad_min_score_names_the_variable(tmp_path):
    absent = tmp_path / "absent.env"
    env = {"SECOND_BRAIN_URL": "http://x", "SECOND_BRAIN_READ_TOKEN": "t",
           "SECOND_BRAIN_RAG_MIN_SCORE": "abc"}
    with pytest.raises(ValueError, match="SECOND_BRAIN_RAG_MIN_SCORE"):
        load_rag_config(env=env, env_file=absent)
    env["SECOND_BRAIN_RAG_MIN_SCORE"] = "nan"
    with pytest.raises(ValueError, match="SECOND_BRAIN_RAG_MIN_SCORE|min_score"):
        load_rag_config(env=env, env_file=absent)
