# HTTP API

Localhost-only by default (`hugrgate serve` binds `127.0.0.1:8377`;
binding elsewhere prints a warning — the API has no auth).

## Endpoints

### POST /decide

```json
{
  "state": {"temperature": 95},
  "spec": {"type": "categorical", "options": ["ignore", "escalate"]},
  "policy": {"minimum_probability": 0.8},
  "backend_name": "rules",
  "context": {}
}
```

→ the `DecisionResult` JSON directly on success. Abstention is HTTP 200
with `{"abstained": true, "reason": ..., "code": "abstention"}` —
not an error.

Status codes: `400` malformed JSON · `422` invalid spec/policy ·
`429` daemon queue full · `502` backend failed · `503` no backend
available.

### GET /health

Liveness probe: status, version, backends, uptime, decisions served.

### GET /protocol

Wire-protocol advertisement (stable protocol v1): canonical
`protocol_version`, every `supported_versions` this service
accepts, and the `service_version`. Clients call this first and
fail fast on version skew; requests without a version are
treated as 1.0.

### GET /backends

List of registered backends: name, capabilities, latency/cost
estimates, calibration info, privacy properties, health.

### GET /models

Known model catalogue entries (`hugrgate.server.register_model`).

### GET /daemon (daemon mode only)

Batching stats, configured client policies, warm pool contents.

## Daemon mode

`hugrgate-server` (or `hugrgate serve`) runs the long-lived daemon:

```bash
hugrgate serve --port 8377 --unix-socket /tmp/hugrgate.sock \
    --batch-window-ms 5 --max-batch 32 \
    --client-policies policies.json
```

- **Unix socket + localhost HTTP** from one process.
- **Model warm pool**: every backend's `warmup()` runs at startup.
- **Request batching**: `/decide` calls are coalesced over a short
  window and executed concurrently.
- **Per-client policies**: the `X-Client-Id` header selects a
  server-side policy from the JSON policy file; it overrides any policy
  in the request body.
- **Back-pressure**: a bounded queue; overload returns HTTP 429.
- **Graceful shutdown**: SIGINT/SIGTERM drains the queue first.

## Python Client

```python
# noexec: illustrative fragment — needs a live service or gate in scope
from hugrgate.client import HugrGateClient

client = HugrGateClient(url="http://127.0.0.1:8377")
result = client.decide(state, spec, policy)
# Falls back to an in-process gate if the service is unreachable.
# Or skip HTTP entirely:
client = HugrGateClient(gate=my_gate)
```

## CLI

```bash
hugrgate decide --spec spec.yaml --state state.json [--backend rules]
hugrgate backends
hugrgate models
hugrgate health
hugrgate serve --port 8377
hugrgate bench --dataset benchmarks/triage_500.json \
    --backends keyword,uniform --out /tmp/bench.json
hugrgate report --report /tmp/bench.json --out /tmp/bench.md
```

## Decision server: POST /judge

The decision-server form (`hugrgate.decision_server`, HG-T1) serves a
simpler request/response judgment endpoint beside the full service:
`POST /judge` with `{state, spec, backend?}` (also `GET /events`,
`GET /health`, `GET /backends`). Contracts every consumer must know,
learned by a real consumer campaign (Norse Saga Engine, 2026-11) and
now encoded in the reference client `hugrgate.judge_client`:

- **Name the backend.** An unnamed call may be served by the built-in
  uniform baseline (a coin flip). The reference client pins
  `backend="model-assisted"` on every call.
- **Categorical candidates go under `options`.** The key
  `categories` is rejected by spec validation; fail-open consumers
  will not notice unless their client pins the right key.
- **State serialisation is capped at 2000 chars**
  (`hugrgate.backends.llm.MAX_STATE_CHARS`); the reference client's
  `shape_state` shapes payloads to the cap deterministically.
- **`accepted: false` means no verdict** (abstention/rejection), not
  a negative answer.
- **Latency differs by route by orders of magnitude**: the rules
  route answers in ~18 ms; the model route measured ~2.3 s mean under
  load in the consumer campaign. Set client timeouts for the route
  you expect.

## Spec types vs backend capabilities

`SPEC_TYPES` declares five spec types (`binary`, `categorical`,
`ordinal`, `numeric`, `multilabel`) and spec validation enforces all
five — but, as of the 2026-12-16 consolidation, **no bundled backend
claims `numeric` or `multilabel`** in its `capabilities()`. Specs of
those types validate, then find no serving backend. Consumers must
check `capabilities()` (e.g. via `GET /backends`) rather than assume
a declared type is servable. (Finding first recorded by the Hermes
X13 consumer audit, 2026-11-14, and re-verified on merged main.)
