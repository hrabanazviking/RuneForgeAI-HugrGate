"""RagConfig — configuration for read-only knowledge sources.

Configuration comes only from the environment or from a config file
in the same KEY=VALUE shape — never from code. No address, URL, or
secret is written in this repository; the repo ships only a
placeholder template (``second-brain.env.template`` beside this
module's package).

The variable names are the Second Brain's own, as used by its tooling
on the house machines:

- ``SECOND_BRAIN_URL`` — the base's base URL.
- ``SECOND_BRAIN_READ_TOKEN`` — the read-scoped token.
- ``SECOND_BRAIN_CONNECTION`` — ``standard`` (default) or ``gate``.
- ``SECOND_BRAIN_RAG_MIN_SCORE`` — optional minimum RRF score; hits
  below it are dropped.

The house config-file location is ``~/.config/hugrgate/second-brain.env``
(mode 600). :func:`load_rag_config` returns ``None`` when the source
is not configured — an honest unconfigured state the caller can
report, never a crash and never a fabricated result.
"""

from __future__ import annotations

import math
import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

__all__ = [
    "RagConfig",
    "load_rag_config",
    "parse_env_file",
]


#: Where the house keeps the provisioned config, when one exists.
_DEFAULT_ENV_FILE = Path.home() / ".config" / "hugrgate" / "second-brain.env"

#: The connection kinds a Bifröst provider can speak.
CONNECTIONS = ("standard", "gate")


@dataclass(frozen=True)
class RagConfig:
    """One read-only knowledge source, fully configured."""
    base_url: str
    read_token: str
    connection: str = "standard"
    min_score: float | None = None
    timeout_s: float = 5.0
    default_k: int = 3
    cache_ttl_s: float = 60.0
    cache_max_entries: int = 256

    def __post_init__(self):
        if not self.base_url:
            raise ValueError("base_url must not be empty")
        if not self.read_token:
            raise ValueError("read_token must not be empty")
        if self.connection not in CONNECTIONS:
            raise ValueError(
                f"unknown connection: {self.connection!r}; "
                f"expected one of {list(CONNECTIONS)}")
        # Forge 2026-12-17: plain comparisons let non-finite values
        # through (nan <= 0 is False): a NaN timeout, a NaN min_score
        # (which made _keeps drop every hit, since score >= nan is
        # always False), a NaN cache TTL (entries never expired) and
        # a negative cache bound (put() KeyError on an empty cache)
        # all configured "successfully". Reject bools, non-numbers
        # and non-finite values loudly, like every other bad config.
        for name in ("min_score", "timeout_s", "cache_ttl_s"):
            value = getattr(self, name)
            if value is None and name == "min_score":
                continue
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{name} must be a real number")
            if not math.isfinite(value):
                raise ValueError(f"{name} must be finite")
        if self.timeout_s <= 0:
            raise ValueError("timeout_s must be > 0")
        if self.cache_ttl_s < 0:
            raise ValueError("cache_ttl_s must be >= 0")
        for name in ("default_k", "cache_max_entries"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(f"{name} must be an integer")
            if value < 1:
                raise ValueError(f"{name} must be >= 1")
        object.__setattr__(self, "base_url", self.base_url.rstrip("/"))

    def __repr__(self) -> str:
        # The token is redacted, always: a config that can be printed
        # safely can be logged safely, and a token that never prints
        # can never leak through a log.
        return (
            f"RagConfig(base_url={self.base_url!r}, "
            f"read_token=<redacted, {len(self.read_token)} chars>, "
            f"connection={self.connection!r}, "
            f"min_score={self.min_score!r}, "
            f"timeout_s={self.timeout_s!r}, "
            f"default_k={self.default_k!r}, "
            f"cache_ttl_s={self.cache_ttl_s!r}, "
            f"cache_max_entries={self.cache_max_entries!r})")


def parse_env_file(path: str | Path) -> dict[str, str]:
    """Parse a KEY=VALUE config file; comments and blanks are ignored."""
    values: dict[str, str] = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def load_rag_config(env: Mapping[str, str] | None = None,
                    *, env_file: str | Path | None = None
                    ) -> RagConfig | None:
    """Load the Bifröst configuration, or None when unconfigured.

    Resolution order: the config file (``env_file``, or the house
    default when it exists) provides the base values; the environment
    (``env``, or ``os.environ``) overrides them. When the URL or the
    read token is missing or empty the source is unconfigured and
    ``None`` is returned — the caller reports that state honestly
    instead of reaching for a default that would fabricate a source.
    """
    values: dict[str, str] = {}
    file_path = Path(env_file) if env_file is not None else _DEFAULT_ENV_FILE
    if file_path.is_file():
        values.update(parse_env_file(file_path))
    values.update(env if env is not None else os.environ)
    base_url = values.get("SECOND_BRAIN_URL", "").strip()
    token = values.get("SECOND_BRAIN_READ_TOKEN", "").strip()
    if not base_url or not token:
        return None
    min_score_raw = values.get("SECOND_BRAIN_RAG_MIN_SCORE", "").strip()
    min_score: float | None = None
    if min_score_raw:
        try:
            min_score = float(min_score_raw)
        except ValueError:
            raise ValueError(
                f"SECOND_BRAIN_RAG_MIN_SCORE must be a number, "
                f"got {min_score_raw!r}") from None
    return RagConfig(
        base_url=base_url,
        read_token=token,
        connection=values.get(
            "SECOND_BRAIN_CONNECTION", "standard").strip() or "standard",
        min_score=min_score,
    )
