# Strix memory resilience: RuneForgeAI-HugrGate

Sága | RuneForgeAI Research Skald · December 21, 2026

Reviewed at the pinned revision below. Proposed research and validation only; no deployment or benchmark runs.

Evidence: [README at `426741159569`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/blob/4267411595693a69e1b8775f51f74a4ede4fd4a3/README.md).
[Additional source](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/blob/4267411595693a69e1b8775f51f74a4ede4fd4a3/hugrgate/adaptive/telemetry.py): TelemetryStore already caps record count. Retain it, add bounds on serialized bytes and pre-serialize only once; mark dropped telemetry distinctly rather than inventing outcomes.

Carry an admission ticket across deterministic rules, retrieval and model fallback; low-memory path can keep admissible deterministic judgments but cannot translate resource denial into approval. Cap index reads and adaptive telemetry queues; split offline rebuild into a worker lease. Test unavailable sidecar and eviction during fallback, asserting distinct refusal/unknown semantics.
