"""DecisionPolicy — application-controlled thresholds. Slice 5."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

from hugrgate.errors import PolicyError
from hugrgate.result import DecisionResult

__all__ = [
    "DecisionPolicy",
]


@dataclass
class DecisionPolicy:
    """Thresholds belong to the application, not the model."""
    minimum_probability: float = 0.0
    maximum_latency_ms: float | None = None
    remote_inference: bool = False
    allowed_backends: list[str] | None = None
    preferred_backends: list[str] | None = None
    fallback_behavior: str = "abstain"  # abstain|safe_default|escalate
    # Slice 226 (privacy classification v2): five ordered classes, lowest
    # to highest sensitivity. "standard"/"strict" keep their historic
    # meaning; the new classes extend the ladder in both directions.
    privacy_class: str = "standard"
    max_cost: float | None = None
    review_band: tuple | None = None  # (low, high) → "review"

    #: The only privacy classes with defined semantics. Anything else is
    #: a typo, not a new class — rejected loudly (slice 008), because a
    #: misspelled "strict" must never silently degrade to "standard".
    #: Kept in sync with ``hugrgate.privacy.PRIVACY_CLASS_ORDER``
    #: (enforced by tests/test_privacy_classification.py).
    PRIVACY_CLASSES = ("public", "standard", "sensitive", "strict", "forbidden")

    def __post_init__(self):
        # Forge 2026-12-16: numeric thresholds must be real, finite
        # numbers. Before, a NaN maximum_latency_ms / max_cost was
        # accepted and silently disabled the corresponding guard in
        # evaluate() (every comparison with NaN is False), a bool
        # minimum_probability passed as 1.0, and a string threshold
        # escaped as a raw TypeError instead of PolicyError.
        for _name, _val in (("minimum_probability", self.minimum_probability),
                            ("maximum_latency_ms", self.maximum_latency_ms),
                            ("max_cost", self.max_cost)):
            if _val is None and _name != "minimum_probability":
                continue
            if isinstance(_val, bool) or not isinstance(_val, (int, float)) \
                    or not math.isfinite(_val):
                raise PolicyError(f"{_name} must be a finite number: {_val!r}")
        if not 0.0 <= self.minimum_probability <= 1.0:
            raise PolicyError("minimum_probability must be in [0,1]")
        if self.fallback_behavior not in ("abstain", "safe_default", "escalate"):
            raise PolicyError(
                f"unknown fallback_behavior: {self.fallback_behavior}")
        if self.privacy_class not in self.PRIVACY_CLASSES:
            raise PolicyError(
                f"unknown privacy_class: {self.privacy_class!r}; "
                f"expected one of {list(self.PRIVACY_CLASSES)}")
        if self.maximum_latency_ms is not None and self.maximum_latency_ms <= 0:
            raise PolicyError("maximum_latency_ms must be > 0")
        if self.max_cost is not None and self.max_cost < 0:
            raise PolicyError("max_cost must be >= 0")
        if self.review_band:
            band = tuple(self.review_band)
            if len(band) != 2:
                raise PolicyError(
                    f"review_band must be a (lo, hi) pair, got "
                    f"{self.review_band!r}")
            lo, hi = band
            for _bound in (lo, hi):
                if isinstance(_bound, bool) or not isinstance(_bound, (int, float)) \
                        or not math.isfinite(_bound):
                    raise PolicyError(
                        f"review_band bounds must be finite numbers: {band!r}")
            if not 0.0 <= lo <= hi <= 1.0:
                raise PolicyError("review_band must be within [0,1]")

    def to_dict(self) -> dict[str, Any]:
        """Serialize to a plain JSON-compatible dict.

        The canonical mapping; :func:`hugrgate.client.policy_to_dict`
        delegates here.
        """
        return {
            "minimum_probability": self.minimum_probability,
            "maximum_latency_ms": self.maximum_latency_ms,
            "remote_inference": self.remote_inference,
            "allowed_backends": self.allowed_backends,
            "preferred_backends": self.preferred_backends,
            "fallback_behavior": self.fallback_behavior,
            "privacy_class": self.privacy_class,
            "max_cost": self.max_cost,
            "review_band": list(self.review_band)
            if self.review_band is not None else None,
        }

    def evaluate(self, result: DecisionResult) -> str:
        """Return 'accept', 'review', or 'abstain'."""
        if self.maximum_latency_ms is not None:
            if result.latency_ms > self.maximum_latency_ms:
                return "abstain"
        p = result.probability
        if p < self.minimum_probability:
            return "abstain"
        if self.review_band:
            lo, hi = self.review_band
            if lo <= p < hi:
                return "review"
        return "accept"

    def backend_allowed(self, backend_name: str, is_remote: bool) -> bool:
        if is_remote and not self.remote_inference:
            return False
        if self.allowed_backends is not None:
            return backend_name in self.allowed_backends
        return True
