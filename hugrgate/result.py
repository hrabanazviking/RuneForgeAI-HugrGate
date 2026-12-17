"""DecisionResult — typed value + probability distribution. Slice 4."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from hugrgate.errors import SpecError

__all__ = [
    "DecisionResult",
]


@dataclass
class DecisionResult:
    """The outcome of a HugrGate decision.

    Invariants:
    - probability ∈ [0, 1]
    - distribution keys ⊆ spec value space, values ∈ [0,1], sum ≈ 1
    - value ∈ spec value space (or None for abstention)
    """
    value: Any | None
    probability: float
    distribution: dict[str, float] = field(default_factory=dict)
    uncertainty: float = 0.0
    accepted: bool = True
    backend: str = "unknown"
    model: str = "unknown"
    latency_ms: float = 0.0
    calibration_profile: str = "none"
    fallback_used: bool = False
    metadata: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        # Forge 2026-12-16 (perf-gate revision): this runs on every
        # DecisionCache hit (the cache copies results via replace()),
        # so validation stays at the original comparisons' cost on the
        # happy path. Added coverage, all near-free: a non-numeric
        # probability/uncertainty now raises SpecError instead of a raw
        # TypeError (try/except costs nothing when nothing raises), and
        # latency_ms rejects NaN (``x != x``) and infinity, which the
        # original ``< 0`` check let through. Bools remain numbers by
        # house contract (test_result_invariants pins bool probability
        # coercing to 1.0/0.0). An earlier, heavier version of this
        # validation regressed cache.get_hit_us by +27% and was caught
        # by tests/test_perf_298_perfgate.py -- keep this lean.
        try:
            if not 0.0 <= self.probability <= 1.0:
                raise SpecError(f"probability out of bounds: {self.probability}")
        except TypeError:
            raise SpecError(
                f"probability out of bounds: {self.probability}") from None
        try:
            if not 0.0 <= self.uncertainty <= 1.0:
                raise SpecError(f"uncertainty out of bounds: {self.uncertainty}")
        except TypeError:
            raise SpecError(
                f"uncertainty out of bounds: {self.uncertainty}") from None
        try:
            _lat = self.latency_ms
            if _lat < 0 or _lat != _lat or _lat == float("inf"):
                raise SpecError(f"latency_ms must be >= 0: {self.latency_ms}")
        except TypeError:
            raise SpecError(
                f"latency_ms must be >= 0: {self.latency_ms}") from None
        if self.distribution:
            # Forge 2026-12-17: non-numeric distribution masses used
            # to escape as raw TypeError from sum()/comparisons,
            # unlike probability/uncertainty/latency above, which
            # raise SpecError. The try/except costs nothing on the
            # happy path (same lean pattern as above; this block is
            # re-run by replace() on cache hits, so no new per-value
            # work is added).
            try:
                self._validate_distribution()
            except TypeError:
                raise SpecError(
                    "distribution values must be real numbers in "
                    f"[0, 1], got {self.distribution!r}") from None

    def _validate_distribution(self):
        if self.distribution:
            total = sum(self.distribution.values())
            if abs(total - 1.0) > 1e-6:
                raise SpecError(
                    f"distribution must sum to 1, got {total}")
            for k, v in self.distribution.items():
                if not isinstance(k, str) or not k:
                    raise SpecError(
                        f"distribution keys must be non-empty strings, "
                        f"got {k!r}")
                if not 0.0 <= v <= 1.0:
                    raise SpecError(
                        f"distribution[{k!r}] out of bounds: {v}")
            # The chosen value's mass must equal the reported probability:
            # otherwise the result contradicts itself. (Multilabel values
            # are lists of labels; each label carries its own mass, so the
            # equality check applies to single-value results only.)
            if (self.value is not None
                    and not isinstance(self.value, list)
                    and self.value in self.distribution):
                mass = self.distribution[self.value]
                if abs(mass - self.probability) > 1e-6:
                    raise SpecError(
                        f"distribution[{self.value!r}]={mass} != "
                        f"probability={self.probability}")

    def summarize(self) -> str:
        """One human-readable summary line for this result.

        Stable, simple format covering the chosen value (or abstention),
        probability, backend, latency, and accepted/abstained status.
        Handles value=None (abstention) without crashing.
        """
        if self.value is None:
            value_part = "abstained (no value)"
        else:
            value_part = f"value={self.value!r}"
        status = "accepted" if self.accepted else "rejected"
        return (
            f"decision {value_part} prob={self.probability:.2f} "
            f"backend={self.backend!r} latency={self.latency_ms:.1f}ms "
            f"{status}"
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "value": self.value,
            "probability": self.probability,
            "distribution": dict(self.distribution),
            "uncertainty": self.uncertainty,
            "accepted": self.accepted,
            "backend": self.backend,
            "model": self.model,
            "latency_ms": self.latency_ms,
            "calibration_profile": self.calibration_profile,
            "fallback_used": self.fallback_used,
            "metadata": dict(self.metadata),
        }
