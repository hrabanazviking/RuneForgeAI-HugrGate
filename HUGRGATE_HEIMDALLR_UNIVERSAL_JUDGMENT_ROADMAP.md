# HugrGate: Heimdallr's Watch
## Universal Judgment, Interoperability & Resilience Campaign

**Prepared for:** Volmarr Wyrd and Yrsa, RuneForgeAI / Mythic Engineering  
**Date:** 2026-12-16  
**Status:** Proposed engineering roadmap; not a claim of implemented features  
**Scope:** HugrGate core, Viking LLM, optional interoperability packages, SDKs, documentation and operational ecosystem  
**Campaign:** 200 acceptance-gated slices (HG-H001–HG-H200), additive to Gjallarbrú and existing audit/Tvíheimr obligations.

> Judgment should belong to the beings and systems that use it. Deterministic where possible, probabilistic where useful, generative only where necessary. No mandatory vendor; no invisible transfer of authority; no fabricated certainty.

## 1. Owner-directed change of mission

HugrGate began as an independent alternative to Jev. Its new goal is a universal, local-first, model-agnostic machine-judgment platform: a stable native engine, an excellent family of native decision models led by Viking LLM, optional compatibility surfaces, and an ecosystem in which competing decision models can coexist. Pursue practical migration from Jev and other decision APIs, feature parity where useful, and capabilities beyond parity. Do not define success by copying another project, code volume, or benchmark marketing. Measure end-to-end usefulness, correctness, calibration, resilience, usability, and ownership of data and configuration.

Volmarr has directed a change of goals; the repository's previous prohibition on proprietary API compatibility is therefore a policy conflict to resolve explicitly, not silently ignore. Keep the existing core independent. Public-interface interoperability is distinct from reconstructing proprietary internals. A separate reviewed compatibility package may implement lawful, independently specified interfaces. Before implementing proprietary interface-specific behavior, record the relevant published API version, applicable terms, license and patent review, source boundaries and approval. Do not use proprietary outputs as training targets, confidential materials, unauthorized service interrogation, or copied proprietary implementation. Do not misrepresent affiliation or compatibility. Where exact compatibility is legally or technically uncertain, ship a migration tool or neutral adapter instead, mark the limitation, and continue the rest of the roadmap. For permissively licensed competitors, verify the exact revision, license, notices, model and dataset rights; use attributed reuse or independently authored implementation as appropriate. Do not assume source-code licenses also cover weights or data.

## 2. Repository reconnaissance and existing assets

**Inspected snapshot:** [`aac79368e26dbc8be9426fd2dfc5767b9dd5a82e`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/aac79368e26dbc8be9426fd2dfc5767b9dd5a82e). The source tree contains 482 core Python modules and 512 Python test files by path. The latest repository audit reports 103,880 core physical LOC; file and line counts are not measures of maturity. This is source inspection, not a live execution audit. Recheck at campaign start.

| Existing asset | Campaign treatment |
|---|---|
| `hugrgate/core.py`, `spec.py`, `result.py`, `contracts/`, `policy.py`, `ladder.py` | Preserve canonical contracts; prove invariants, reduce complexity and extend only additively. |
| `cli.py`: existing `doctor`, `health`, `plugins`, `check-backend`, `check-contract`, `init`, `gen`, `inspect`, completion | Upgrade, do not duplicate. Existing doctor deployment guide describes import, server extra, protocol and loopback checks. |
| `plugins.py`: Python backend entry points | Add safe metadata-only discovery, trust tiers, isolation and lifecycle. Inspection found that discovery actually imports plugins despite a top-level no-import description; constructor is outside the import exception handler. Reproduce before repair. |
| `compat.py`, `negotiate.py`, `protocol.py`, `sdk.py`, `client.py`, `server.py`, `decision_server.py` | Existing internal SDK/schema migration is not Jev compatibility. Reuse negotiation and policy, add optional external adapters. |
| `runtimes/`, `backends/`, `edge/`, `routing/`, `adaptive/`, `ensemble/`, `calibration/`, `autotune/` | Inventory live paths and adapter capability limits; improve evidence, speed and failure isolation. |
| `health.py`, `circuit.py`, `fallback.py`, `supervision.py`, `scheduler.py`, `backpressure.py`, `chaos/`, `gauntlet/`, `security/` | Build on existing resilience machinery; prove containment across process and service boundaries. |
| `memory/`, `rag/`, `judgment_ledger.py`, `provenance.py`, privacy modules | Preserve privacy and decision provenance; harden persistence, recovery and bounded evidence retrieval. |
| `agents/`, `reflex_api.py`, `triage_profile.py`, `salience_profile.py` | Existing agent contracts and integration surfaces; add interoperable protocol adapters without granting action authority. |
| `sdks/` C, Go, Rust, TypeScript, Mojo; Python SDK; Docker, systemd, macOS, Windows deployment | Audit against real consumers and extend portability/packaging. SDK presence is not proof of complete compatibility. |
| Viking LLM, reported by Volmarr as the native mini decision model used with HugrGate | Preserve existing deployment; obtain canonical weights/model card/license and reproduce its actual performance before claims. Exact model architecture and training provenance not inspected here. |
| `pyproject.toml` version 1.0.0 vs README alpha/0.1.0 wording | Reconcile release status through approved docs change. Never silently edit README: repository has an explicit README-edit prohibition file. |

The prior 500-slice campaign, post-500 Ragnarök audit and Tvíheimr readiness road are not replaced. Create a crosswalk: VERIFIED / PARTIAL / NOT EXAMINED / BLOCKED / SUPERSEDED (approved). Reuse already-proven work with fresh evidence; no gratuitous duplicate systems.

## 3. Target architecture and boundaries

- **Stable judgment kernel:** typed decision contracts, policy, capability-aware backend selection, calibration, abstention, evidence and provenance. No mandatory server, GPU, cloud, plugin, model or database.
- **Optional runtime packs:** local inference, classical ML, direct-logit decision models, vision/audio, distributed execution, memory and enterprise service features. Lazy imports and independent dependency extras.
- **Compatibility edge:** a separately versioned interface gateway and SDK migration tooling; translation into canonical contracts with explicit loss reporting. No external API type becomes the internal type system.
- **Agent/protocol edge:** MCP, A2A, HTTP/JSON, gRPC, event and IPC adapters, governed by one identity and policy pipeline. HugrGate judges; an authorized external consumer executes. A confident answer does not confer permission.
- **Extension plane:** signed/pinned plugin manifests, capability negotiation, safe discovery, process isolation for untrusted native/Python extensions, governed updates and rollback.
- **Operations plane:** doctor, support bundles, status, configuration, metrics, repair plan, local UI, packaging, upgrade and recovery. No silent remote data transfers or unattended privileged repairs.
- **Knowledge plane:** optional evidence ingestion and read-only RAG; external content is untrusted evidence, never an instruction or grant of authority. Data retention and deletion apply across caches, logs, snapshots and backups.

Canonical result invariants: typed value if available; explicit outcome and reason; raw versus calibrated probabilities distinguished; provenance and policy revision; deadline/cancellation disposition; evidence freshness; no invented probabilities; no implicit permission. Keep `UNKNOWN`, `ABSTAIN`, `UNSUPPORTED`, `DENIED`, `UNAVAILABLE`, `DEADLINE_EXCEEDED` and other existing outcomes distinct where semantics require. Map names to actual existing types rather than forcing new enumerations. Compatibility adapters must not collapse uncertainty into success or denial without explicit, documented caller policy. For an authorization consumer, fail closed when authority/evidence cannot be established.

## 4. Execution and evidence contract for Yrsa

Read `RULES.AI.md`, `AI.FOLLOW.THIS.NUMBER.ONE.RULE.md`, relevant TODO files if present, clean-room policy and existing roadmaps. Write repository discovery and proposed changes as Markdown first; present findings and request owner authorization for implementation under the existing rules. This roadmap is not authority to modify Git settings, delete files, rewrite README, deploy services, spend money, access credentials, or change remote state. Respect the owner's instructions on pushing/checkpointing; do not treat a roadmap as blanket permission. No pseudocode, orphaned paths, fabricated successes or runtime stubs. Every implemented slice must finish its connections and demonstrate a working public path. Test fixtures may exercise controlled faults but may never stand in for a claimed real provider or hardware run.

Suggested six Mythic Engineering teams: (1) core/contracts/reliability, (2) models/competitive research, (3) protocols/SDKs/connectors, (4) Linux/platforms/operations, (5) security/privacy/verification, (6) human-and-agent UX/docs. Nine roles per team may be allocated according to work; independent reviewers must not certify their own changes. Use branch/worktree isolation only when authorized. A single integration owner controls contract changes; no simultaneous uncoordinated edits to shared modules. Gate dependencies before parallelizing.

Every slice produces a Markdown record with initial evidence, affected paths, scope, design rationale, implementation and tests, actual commands/results, limitations, regression and rollback plan, documentation changes, and a verdict. Record exact commit, dependency locks, model hashes, hardware, OS, provider version, seed and measurement method where applicable. Outcomes: PASS, FAIL, NOT EXAMINED, NOT APPLICABLE (rationale required); BLOCKED is a work state, not a PASS. Label tests as unit, integration, fault injection, real-provider, physical-device, soak or independent reproduction. Test failure is information, not grounds for hiding evidence. No release gate can pass on a skipped mandatory platform/provider test; mark that support unverified instead. Keep previous evidence immutable and preserve failed experiments.

## 5. The 200 slices

Each slice below defines an outcome and a minimum acceptance gate. These are requirements, not pre-written code. Campaigns can overlap only after their prerequisites are established. Slices that duplicate existing functionality become verification or hardening slices, not new parallel implementations.

### Campaign 01 — Foundation and truthful inventory

**Dependency:** Start here; freezes the evidence baseline.  
**Campaign gate:** Bank a reproducible inventory and owner-approved policy decisions before broad changes.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H001 | **Repository census:** Record revision, complete module and entry-point map, dependency and public API inventory. | Re-running census on the same revision yields matching manifests; audit all entry points. |
| HG-H002 | **Roadmap crosswalk:** Map Gjallarbrú, Ragnarök and Tvíheimr claims to actual code, tests, maturity and remaining work. | Each mapped claim has evidence or explicit NOT EXAMINED; no duplicate planned subsystem. |
| HG-H003 | **Execution-path tracing:** Trace native library, CLI, daemon, SDK, agent reflex and RAG decisions through canonical core. | Each trace identifies policy, backend, output, provenance and failure route; disconnected code flagged. |
| HG-H004 | **Contract freeze:** Snapshot public types, schema, protocol versions, defaults and error taxonomy; identify accidental exports. | Compatibility regression runs against snapshot; proposed breaks require approval. |
| HG-H005 | **Dependency map:** Document package layering, optional extras, import cost, circular dependencies and transitive risk. | Base installation imports offline without optional ML/server packages; dependency graph archived. |
| HG-H006 | **Policy revision:** Draft new mission and clean-room/interoperability amendment with approved boundaries. | Owner approval and separate legal/licensing decision recorded; original policy preserved in history. |
| HG-H007 | **Viking inventory:** Locate existing model artifacts, model card, serving endpoint, quantization, data provenance and integration code. | Hashes and rights recorded; reproduce existing local decision path or record blocker. |
| HG-H008 | **Workload baseline:** Collect consented, sanitized RuneForgeAI decision workloads and independent synthetic cases. | Versioned corpus covers binary, ordinal, categorical, multi-label, uncertainty, failures and varied context lengths. |
| HG-H009 | **Maturity and debt ledger:** Classify actual modules by proven behavior, dead paths, partial implementation and unresolved defects. | Prioritized ledger includes exact locations, repros and dependencies; owner approves deletions separately. |
| HG-H010 | **Baseline release gate:** Run existing quality gates, package builds and representative performance/fault tests. | Archive baseline failures as failures; no new roadmap changes are credited until compared to baseline. |


### Campaign 02 — Competitive research and interoperability governance

**Dependency:** Requires 01 policy and inventory.  
**Campaign gate:** Versioned feature matrix, lawful source boundaries and implementation decisions.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H011 | **Competitor registry:** Catalog Jev, jevos, AnyJev, NeoHorse-Jev, AgentJev and emerging decision projects; capture revisions, maintainers and artifacts. | Every entry links primary source and distinguishes model, service, framework and research prototype. |
| HG-H012 | **Feature evidence matrix:** Inventory publicly evidenced features, semantics, supported hardware, modalities, integrations, maturity and known gaps. | Each feature has location, source date, existing HugrGate mapping, evidence class and priority. |
| HG-H013 | **License and weight register:** Verify code, datasets, checkpoints, dependencies, trademarks and notices individually. | Unclear provenance is blocked from distribution; approved reuse has reproducible attribution. |
| HG-H014 | **Public-interface research:** Record legitimate public Jev integration contracts and versions; obtain review before exact proprietary compatibility. | Independent spec and review disposition exist; no prohibited service outputs or internal materials. |
| HG-H015 | **Jev migration requirements:** Identify real consumer patterns, environment changes, SDK behaviors and error semantics via lawful sources. | Document migration tiers and unsupported capabilities; no claim of equivalence without tests. |
| HG-H016 | **jevos feature survey:** Evaluate C++/CPU path, OpenVINO, formats and edge-memory claims on pinned source. | Reproduce available open tests and distinguish observed results from vendor figures. |
| HG-H017 | **AnyJev feature survey:** Examine logit readout, bias mitigation, decision heads, inference tiers and calibration. | Independent reproduction uses permissible open artifacts and held-out labeled data. |
| HG-H018 | **NeoHorse feature survey:** Review vision/text decision heads and game/environment interfaces. | Verified compatible checkpoint or reason blocked; compare image/text decision semantics. |
| HG-H019 | **AgentJev feature survey:** Review small-agent models, code judgments, service/runtime and practical evaluation. | Record model/data rights and reproducible evaluation or explicit limitation. |
| HG-H020 | **Research intake loop:** Establish recurring-in-workflow research registry, scoring, issue intake and upstream contribution process. | Every proposed acquisition has value, cost, test, provenance and owner decision; no automatic code ingestion. |


### Campaign 03 — Canonical architecture and modularity

**Dependency:** Requires 01 baseline; governs every adapter.  
**Campaign gate:** One canonical decision path with stable boundaries and explicit optionality.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H021 | **Kernel boundary:** Separate core decision semantics from transports, model loaders and app connectors without duplicating behavior. | Library and service yield equivalent results on canonical corpus; base dependency budget preserved. |
| HG-H022 | **Capability registry:** Typed capabilities for modality, decision types, context, confidence, execution mode and resource budgets. | Missing capabilities reject or route explicitly; registry tested against real backend probes. |
| HG-H023 | **Outcome algebra:** Clarify abstention, uncertainty, denial, unsupported, timeout, cancellation, unavailable and errors. | Cross-adapter property tests show no failed outcome becomes successful or authorized. |
| HG-H024 | **Evidence contract:** Versioned references, digests, observation timestamps, freshness and retrieval metadata. | Stale or missing evidence is distinguishable; provenance survives serialization and replay. |
| HG-H025 | **Policy contract:** Separate user preferences, tenant policy, authority, privacy and per-request restrictions. | Precedence tests prove callers cannot weaken mandatory policy; model result never grants authority. |
| HG-H026 | **Lifecycle interfaces:** Standard start/warm/ready/drain/stop, timeout and cancellation interfaces for runtimes. | Each adopted backend supports or explicitly rejects lifecycle features; resource cleanup verified. |
| HG-H027 | **Internal dependency inversion:** Define interfaces for storage, inference, events, telemetry, clock and secrets. | Alternate implementations work through same conformance tests; no circular import introduced. |
| HG-H028 | **Typed public errors:** Normalize retryability, cause chains, remediation IDs and machine-readable error payloads. | SDKs decode errors faithfully; no secrets in diagnostics; unknown future codes degrade safely. |
| HG-H029 | **Schema evolution:** Add schema registry, version negotiation, lossless transforms and extension namespace rules. | Old/new round-trip tests; lossy conversion must be explicitly accepted or rejected. |
| HG-H030 | **Modularity gate:** Verify native library, service, selected packs and minimal runtime independently. | Packaging and integration tests show optional subsystems can be omitted without breaking core. |


### Campaign 04 — Universal settings and profiles

**Dependency:** Requires 03 policy and schema.  
**Campaign gate:** Explainable validated settings shared by humans and agents.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H031 | **Configuration census:** Inventory CLI flags, environment variables, defaults, config files, secrets and implicit behavior. | Generated reference covers every supported setting with type, range, origin and reloadability. |
| HG-H032 | **Typed schema:** Centralize validation, units, bounds, defaults and cross-field constraints using one canonical schema. | CLI, service, SDK and UI reject invalid values consistently; no undocumented default drift. |
| HG-H033 | **Layered precedence:** Support system, user, project, profile, environment and explicit invocation layers. | `config explain` reports winning source with secrets redacted; locked policy cannot be overridden. |
| HG-H034 | **Profile packs:** Provide beginner, offline, edge, desktop, server, strict privacy, high-throughput and low-latency templates. | Each supported profile has a real startup and representative decision test; no silent cloud enablement. |
| HG-H035 | **Safe migrations:** Schema-versioned config migration, dry run, backups, rollback and old-name warnings. | Round-trip and interrupted upgrade tests preserve data and report losses. |
| HG-H036 | **Transactional reload:** Validate immutable snapshots, stage changes and atomically switch or reject. | Concurrent requests see one coherent revision; bad reload leaves previous config active. |
| HG-H037 | **Secret providers:** Add optional OS keyring, credential files, environment and external secret-provider integration. | Tokens never logged or exported; least privilege and rotation tested; no secret baked into config. |
| HG-H038 | **Resource-aware settings:** Explicit memory/VRAM/CPU/threads/queue/context budgets with safe detected suggestions. | Under constrained hardware settings fail predictably or degrade with reason; no unsafe automatic enlargement. |
| HG-H039 | **Agent settings API:** Expose permission-filtered settings schema, read-only effective configuration and proposed patches. | Agent cannot reveal secrets or change privileged settings without explicit authorized approval. |
| HG-H040 | **Configuration gate:** Document generated settings and test all precedence, migration, hot reload and rollback paths. | Every setting is discoverable; unknown keys get suggestions; secure defaults verified. |


### Campaign 05 — Crash resistance and self-healing

**Dependency:** Requires 03 lifecycle, 04 settings.  
**Campaign gate:** Recover known faults without concealing them or weakening restrictions.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H041 | **Failure taxonomy:** Inventory transient, permanent, corrupt-state, resource, dependency, security and programming failures. | Recovery policy maps each category to bounded action; unexpected errors retain traces and fail safely. |
| HG-H042 | **Worker isolation:** Isolate native model runtimes and untrusted plugin execution in supervised worker processes. | SIGKILL, segfault or hung worker does not kill service; requests get truthful outcomes. |
| HG-H043 | **Deadline propagation:** Carry end-to-end monotonic budgets through queues, workers, retries, fallback and network calls. | Expired requests never start new backend work; cancellation tested during each stage. |
| HG-H044 | **Retry discipline:** Add bounded exponential backoff/jitter, retry budgets, idempotency keys and retry classification. | Duplicate deliveries and cascading failures do not duplicate effects or create retry storms. |
| HG-H045 | **Circuit recovery:** Harden existing circuit/health/fallback integration, half-open probes, quarantine and recovery hysteresis. | Repeated backend failure isolates it; healthy recovery is measured; privacy policy remains enforced. |
| HG-H046 | **Watchdog and heartbeats:** Detect stuck workers, deadlocks, unhealthy queues and zombie children without busy-wait. | Inject hangs and blocked I/O; bounded recovery and process cleanup observed. |
| HG-H047 | **Resource protection:** Bound memory growth, handles, threads, queues, cache, temporary files and storage quotas. | Long-running pressure test shows bounded growth or controlled degradation without uncontrolled OOM. |
| HG-H048 | **Atomic checkpoint recovery:** Make decision ledger, config, calibration, model metadata and jobs crash-consistent. | Power-loss-like process interruption tests restore last valid state and identify incomplete operations. |
| HG-H049 | **Repair orchestration:** Implement inspect/plan/apply/verify/rollback lifecycle with repair leases, audit and permission checks. | Only allowlisted reversible repairs run automatically; denied or failed repair leaves diagnosable state. |
| HG-H050 | **Resilience gate:** Run concurrent fault scenarios, recovery SLO measurement and restart-storm tests. | No unauthorized fallback, silent success, unbounded restart loop or persistent corruption in mandatory corpus. |


### Campaign 06 — Security, privacy and trust

**Dependency:** Cross-cutting; must pass before network/plugin exposure.  
**Campaign gate:** Threat model and negative tests protect every trust boundary.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H051 | **Threat model:** Map local, remote, multi-tenant, plugin, model, file, RAG and agent threats to controls and owners. | Abuse-case matrix includes malicious inputs, cross-tenant access, confused deputy and supply chain. |
| HG-H052 | **Authentication:** Replace trust in caller-supplied identity alone with authenticated principals for exposed services. | Forged client identifiers cannot gain rights; loopback and IPC modes have documented identity assumptions. |
| HG-H053 | **Authorization:** Scope decisions, admin, model management, memory, plugins, repair and connectors by principal and tenant. | Negative cross-role and cross-tenant tests prove deny-by-default; no model bypass. |
| HG-H054 | **Transport protection:** TLS/mTLS or approved proxy mode, token audience/expiry, local socket ACLs and CORS/CSRF rules as applicable. | Remote nonauthenticated access denied; invalid cert/token and origin tests fail correctly. |
| HG-H055 | **Input hardening:** Bound schema depth, strings, multipart sizes, archives, images, audio, decompression and parser time. | Fuzz malformed payloads and resource bombs without process crash or unrestricted reads. |
| HG-H056 | **Outbound control:** Explicit egress allowlists, SSRF defenses, DNS/IP revalidation and local-only enforcement. | Private-address redirect, metadata endpoint, DNS rebinding and cloud fallback scenarios blocked as configured. |
| HG-H057 | **Untrusted data defenses:** Separate instructions from evidence, sanitize provenance display and validate all tool/plugin outputs. | Malicious documents or model outputs cannot change policy, invoke actions or leak secrets. |
| HG-H058 | **Supply-chain assurance:** Pin dependencies, verify hashes/signatures, SBOM, license scans and vulnerability triage. | Build artifacts trace to revision; unknown executable model formats and untrusted plugin installs blocked by default. |
| HG-H059 | **Privacy durability:** Verify redaction, tenant isolation, encryption/key rotation, retention, deletion and backup handling. | Deleted data not surfaced by cache, retrieval or restore beyond documented retention boundaries. |
| HG-H060 | **Security gate:** Independent adversarial audit, fuzz, privilege escalation and incident-response drill. | No unresolved critical issue; other accepted risks explicitly owner-approved and documented. |


### Campaign 07 — Doctor, diagnostics and operator recovery

**Dependency:** Builds on existing doctor, health, repair controls.  
**Campaign gate:** A beginner and an agent can diagnose without exposing secrets.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H061 | **Doctor architecture:** Expand current `cmd_doctor` into pluggable checks with fast/full/offline profiles and stable result schema. | Existing doctor use remains valid; check failures do not abort other checks. |
| HG-H062 | **Environment checks:** Detect OS, Python, optional dependencies, CPU features, GPU/driver, RAM, permissions and disk. | Accurate checks across tested platforms; unsupported hardware reports UNKNOWN, not healthy. |
| HG-H063 | **Configuration checks:** Verify schema, config origin, writable paths, socket permissions, secret references and policy conflicts. | Intentionally broken profiles identify exact fix and redact secret values. |
| HG-H064 | **Inference checks:** Probe backend discovery, model hash/format, warmup, capability, latency and representative judgment. | Missing or unhealthy model gives actionable report; full mode is explicitly opt-in for expensive inference. |
| HG-H065 | **Network/protocol checks:** Diagnose local service, auth, negotiated versions, port conflicts, TLS, proxy and optional providers. | No third-party probes without opt-in; failure taxonomy and remediation verified. |
| HG-H066 | **Storage integrity checks:** Test database/ledger consistency, cache metadata, quota, permissions and recovery artifacts. | Corrupt/locked/disk-full fixtures reported without destructive changes. |
| HG-H067 | **Doctor outputs:** Human-readable summary, JSON/JSONL, stable exit codes, check IDs, severity and agent-friendly remedies. | SDK parses report; exit status matches results; text explains actionable next step. |
| HG-H068 | **Repair plans:** `doctor --fix` design: preview, explicit consent for changes, reversible allowlist and post-check. | Default doctor is read-only; rejected approval produces no mutation; rollback tested. |
| HG-H069 | **Support bundles:** Collect minimal versions, sanitized logs, effective configuration and diagnostics with preview and manifest. | Sensitive strings and personal content excluded; no automatic upload; test redaction adversarially. |
| HG-H070 | **Doctor gate:** Beginner install-to-diagnosis and agent remediation trials on real target systems. | Each common seeded fault has useful diagnosis, safe repair or escalation, and documented limitations. |


### Campaign 08 — Extension platform and plugins

**Dependency:** Requires 03/06/07.  
**Campaign gate:** Discoverable, versioned extensions that cannot silently destabilize the kernel.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H071 | **Manifest format:** Declare plugin ID, version, API range, capabilities, dependencies, license, entry points and permissions. | Metadata discovery imports nothing; malformed/duplicate manifests rejected deterministically. |
| HG-H072 | **Existing loader repair:** Reproduce discover/import description mismatch and constructor exception containment issue. | Throwing import/constructor/validator isolated; metadata-only inventory and explicit load separated. |
| HG-H073 | **Plugin trust model:** Distinguish bundled, approved in-process and isolated external plugins. | Untrusted plugin defaults to isolated execution or disabled; capabilities not self-authorizing. |
| HG-H074 | **Worker protocol:** Define authenticated local IPC with bounded frames, timeouts, handshake and typed errors. | Crash, malformed response, hang and protocol mismatch contained without kernel exit. |
| HG-H075 | **Extension points:** Add scoped hooks for backends, transports, calibration, storage, readers, observability and UI metadata. | Each hook has contract/conformance tests and no arbitrary privilege escalation. |
| HG-H076 | **Permission enforcement:** Restrict filesystem, network, process and secret access through enforceable worker boundary. | Denied operations fail in adversarial test; document OS-specific isolation limitations. |
| HG-H077 | **Plugin management CLI:** List, inspect, install from approved sources, enable, disable, pin, update, validate and rollback. | Default install does not execute untrusted code; dependency conflicts explained; no automatic privileged install. |
| HG-H078 | **Plugin developer kit:** Templates with real working minimal plugin, test harness, manifest validator and versioning guide. | External sample plugin passes conformance from clean environment without core edits. |
| HG-H079 | **Catalog and lifecycle:** Local-first catalog metadata, optional signed registries, compatibility reports and staged updates. | Offline operation works; revocation and rollback simulated; registry unavailable does not disable approved local plugins. |
| HG-H080 | **Plugin gate:** Exercise mixed versions, concurrent calls, malicious plugin, native crash and upgrade. | Core survives; permission and provenance remain intact; failure does not hide unrelated plugin status. |


### Campaign 09 — Jev migration and decision API compatibility

**Dependency:** Requires 02 review, 03 canonical contracts, 06.  
**Campaign gate:** Useful migration even when exact vendor compatibility cannot be approved.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H081 | **Compatibility inventory:** Map lawful public API operations, SDK integration patterns, versions and required result semantics. | Each operation classified exact/subset/lossy/unsupported/review-blocked with evidence. |
| HG-H082 | **Gateway package:** Separate optional interoperability service with independent version and canonical mapping layer. | Core imports without gateway; native API results match translated equivalents within declared semantics. |
| HG-H083 | **Typed decision mapping:** Map binary, categorical, ordinal, numeric and multilabel where supported, validate extensions. | Round-trips preserve option identities, ordering, units and outcome distinctions; unsupported types fail explicitly. |
| HG-H084 | **Probability mapping:** Define raw scores, normalized probabilities, calibration and missing-confidence treatment. | No fabricated confidence; option reordering and unknown confidence tests pass. |
| HG-H085 | **Error and timeout mapping:** Translate errors, deadlines, batch semantics, cancellation and idempotency. | Client-visible failures remain failures; deadline and retry tests prove no hidden extra work. |
| HG-H086 | **Migration assistant:** Scan user-owned configuration/code locally, report migration edits and provide previewable patches. | No source mutation without consent; no credential copying; sample migration runs end-to-end. |
| HG-H087 | **SDK adapter tier:** Implement approved Python/TS adapter or neutral interface migration for common integration patterns. | Real consumer fixture migrates with documented changes; no proprietary package impersonation. |
| HG-H088 | **Endpoint substitution tier:** Where review permits, implement version-scoped wire compatibility with explicit endpoint configuration. | Unmodified approved test client works for declared subset; unsupported operations fail clearly; no service oracle. |
| HG-H089 | **Parity suite:** Independent request fixtures, schema conformance, representative apps and version matrix. | Compatibility claims backed by tests; parity report distinguishes interface and model-behavior differences. |
| HG-H090 | **Migration release gate:** Publish compatibility matrix, migration guide, opt-in packaging and legal/technical limits. | Owner-approved scope; no affiliation claim; no regression to native functionality. |


### Campaign 10 — Neural decision research and speed

**Dependency:** Requires 02 provenance and 03 capability registry.  
**Campaign gate:** Multiple independently calibrated decision strategies.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H091 | **Direct logit readout:** Develop or integrate approved AnyJev-style prefill-based probability extraction. | Analytic logits and real open model tests; absent logprobs explicitly unsupported. |
| HG-H092 | **Tokenizer-aware labels:** Handle multi-token labels, collisions, positional bias and option-count limits. | Permutation and adversarial label tests measure instability and reject invalid mappings. |
| HG-H093 | **Bias correction:** Evaluate label priors, order rotation and calibration profiles against held-out labels. | Before/after ECE, Brier, accuracy and latency reported with uncertainty. |
| HG-H094 | **Decision heads:** Support licensed classifier/pooled-state heads and model-specific capability metadata. | Head mismatch fails before inference; real checkpoint evaluation and provenance recorded. |
| HG-H095 | **Adaptive neural escalation:** Compare prefill-only, small head, full reasoning and abstain routes under latency/cost budgets. | Risk-coverage and escalation rates measured; no forced confident response on ambiguous examples. |
| HG-H096 | **Native CPU runtime:** Evaluate jevos-inspired C++/OpenVINO integration or independently optimized optional worker. | CPU latency/RSS measured on actual hardware; portability and license verified. |
| HG-H097 | **Small model adapters:** Integrate vetted AgentJev-like open models with honest capabilities and uncertainty. | Coding and triage judgments compared on independent data; no training leakage claimed without evidence. |
| HG-H098 | **Batch and prefix efficiency:** Improve bounded microbatching, cache keys, model residency and prompt reuse where supported. | Cross-tenant cache isolation and freshness tests; throughput and tail latency measured. |
| HG-H099 | **Inference capability negotiation:** Expose actual logits, embeddings, structured output, hidden state and modality support per runtime. | Unsupported operations never silently degrade to a fabricated probability path. |
| HG-H100 | **Neural research gate:** Compare against classical/rules, Viking and open competitors on identical protocol. | Accuracy, calibration, latency and resource Pareto report; no blanket winner claim. |


### Campaign 11 — Viking LLM family and lifecycle

**Dependency:** Requires 01 model inventory, 02 provenance and 10 research.  
**Campaign gate:** Native judgment model family with honest, reproducible capability profiles.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H101 | **Viking baseline:** Preserve the existing Viking LLM, capture exact serving setup, hashes, model card and current performance. | Existing HugrGate-to-Viking path passes real-device test; baseline retained for rollback. |
| HG-H102 | **Model family design:** Specify candidate Nano, General, Code, Memory, Vision, Edge and Multilingual variants by resource and task needs. | Each variant has measurable need, resource ceiling, training-data plan and go/no-go threshold; no assumed releases. |
| HG-H103 | **Independent training corpus:** Build licensed, human-validated and synthetic judgment data from independent sources, with held-out contamination controls. | Dataset cards record provenance, splits and label agreement; no proprietary output distillation. |
| HG-H104 | **Training and evaluation pipeline:** Reproducible finetuning or head training, quantization and artifact registration; separate expensive work approval. | Small approved pilot reproduces from pinned recipe and seed; compute costs recorded before larger runs. |
| HG-H105 | **Nano and Edge experiments:** Evaluate tiny decision models, CPU/ARM targets, quantized inference and fast startup. | Report accuracy/latency/RAM tradeoffs against current Viking and rules, with no forced quantization floor. |
| HG-H106 | **Code and Memory variants:** Train or adapt approved models for test-log judgments, routing, relevance, contradiction and evidence quality. | Held-out coding and retrieval tasks show measured value; prevent execution authority from inferred verdicts. |
| HG-H107 | **General and multilingual variants:** Evaluate cross-domain and multilingual semantic judgments with culturally diverse labeled data. | Per-language/domain accuracy and calibration reported; insufficient coverage is explicitly labeled. |
| HG-H108 | **Vision model experiment:** Evaluate native vision or external vision embeddings for typed judgments from images and application states. | Independently labeled visual cases, unsupported input detection and baseline comparison; see campaign 12. |
| HG-H109 | **Model registry and deployment:** Add model IDs, hashes, license metadata, capability cards, storage requirements, warmup, rollback and cache management. | Existing model remains accessible; incomplete/corrupt download never activated; offline import works. |
| HG-H110 | **Viking release gate:** Publish reproducible model cards, evaluation artifacts and supported quantization/hardware matrices for proven variants. | No released variant without license, independent tests, calibrated scores or explicitly uncalibrated status; rejected experiments retained. |


### Campaign 12 — Multimodal judgment and flexible data ingestion

**Dependency:** Requires 03, 06 and model capability contracts.  
**Campaign gate:** Typed, provenance-preserving judgments over diverse evidence, with bounded parsing.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H111 | **Multimodal envelope:** Version media parts, MIME, hashes, timestamps, dimensions, encoding, origin, permissions and references. | Round-trip and invalid-media tests; no implicit conversion discards required semantics. |
| HG-H112 | **Text and structured readers:** Support TXT, Markdown, JSON/JSONL, YAML, TOML, CSV/TSV, XML and HTML via optional bounded readers. | Encoding, malformed structure, nulls, duplicate keys and injection fixtures handled; external entity resolution disabled. |
| HG-H113 | **Document readers:** Add PDF, DOCX, ODT, spreadsheets and presentation extraction via optional safe dependencies. | Preserve page/sheet/slide citations and indicate extraction limits; encrypted or unreadable files fail safely. |
| HG-H114 | **Image evidence:** Support PNG, JPEG, WebP and selected TIFF/GIF with safe size/frame bounds and image metadata. | Decompression and malformed image tests; no fabricated perception for text-only backends. |
| HG-H115 | **Audio and speech:** Add optional WAV, FLAC, MP3/OGG and transcription adapter with timestamps/confidence. | Real audio fixtures and unavailable-transcriber test; no audio retained without configured retention. |
| HG-H116 | **Video and screen sequences:** Add sampled frames/time windows, event provenance and explicit budget limits for gaming/desktop evidence. | Temporal ordering, missing frames and stale snapshots are detected; no action execution by vision alone. |
| HG-H117 | **Sensor and event input:** Normalize time-series, structured observations, logs, application state and device telemetry. | Clock skew, duplicates, ordering and units tested; event origin and age retained. |
| HG-H118 | **Evidence conversion graph:** Discover supported conversions and modality-specific inference routes, including explicit loss indicators. | Router selects only capable paths; conversion quality, cost and privacy reported. |
| HG-H119 | **Safe file handling:** Streaming ingestion, path confinement, temporary file cleanup, sandboxed archive parsing and resource quotas. | Traversal, symlink, oversized files, nested archives and malformed files cannot escape limits. |
| HG-H120 | **Multimodal gate:** Run cross-format, cross-modal and degraded-backend integration suite. | Document real supported formats/operations, evidence quality and failure behavior; no blanket multimodal claim. |


### Campaign 13 — API, SDK and transport expansion

**Dependency:** Requires 03/06 and compatibility freeze.  
**Campaign gate:** One canonical service with optional, independently verified transport adapters.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H121 | **REST and OpenAPI:** Stabilize resource-oriented API, generated schema, pagination, versioning, batch and common errors. | OpenAPI lint and client generation tested against running service; older native clients retain behavior. |
| HG-H122 | **JSON-RPC:** Add optional JSON-RPC 2.0 interface with correlation IDs, batch rules and schema validation. | Protocol conformance for invalid methods, batches, notifications and cancellation semantics where defined. |
| HG-H123 | **Streaming and realtime:** Add SSE and optional WebSocket channels for progress, event judgments and cancellation. | Reconnect, backpressure, auth revalidation, terminal events and missed-event recovery tested. |
| HG-H124 | **gRPC and Protobuf:** Define optional efficient typed RPC with versioned schemas and reserved fields. | Interop between at least two real language clients, timeout/cancel and schema-evolution tests. |
| HG-H125 | **Local IPC:** Harden Unix-domain sockets; assess Windows named pipes and platform-neutral local transports. | Permission, stale socket, path length and concurrent startup tests; no unintended network listener. |
| HG-H126 | **Webhooks and events:** Add signed webhooks, CloudEvents-compatible envelopes and delivery receipts. | Replay, signature, idempotency and redelivery tests; no arbitrary unapproved destinations. |
| HG-H127 | **Message brokers:** Add optional MQTT, NATS, Redis Streams or AMQP/Kafka connectors prioritized by demand. | Each released connector has real broker round-trip, backpressure and reconnect test; no delivery guarantee inflation. |
| HG-H128 | **Existing SDK polish:** Bring Python, C, Rust, Go, TypeScript and Mojo SDKs to a common verified capability matrix. | Published examples work in fresh toolchains; errors/cancel/timeouts and version mismatch handled consistently. |
| HG-H129 | **Additional SDKs:** Evaluate Java/Kotlin, C#, Swift, C++ and shell/HTTP client kits, generated where appropriate. | Ship only tested language packages with runnable example and license; platform limits documented. |
| HG-H130 | **Transport gate:** Run common conformance suite across all released transport/SDK combinations. | Canonical decision semantics, authorization and provenance are preserved; unsupported features are discoverable. |


### Campaign 14 — Agent interoperability and communication

**Dependency:** Requires 06/13; preserve existing agent contracts.  
**Campaign gate:** Human- and agent-readable discovery without implicit tool authority.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H131 | **Agent capability descriptor:** Publish machine-readable identity, service capabilities, limits, schemas, version and supported modalities. | Agent can discover a valid decision operation and reject unsupported one without guessing. |
| HG-H132 | **MCP server:** Expose narrowly scoped decision, schema and explain tools; optional read-only resources. | Pin tested MCP spec revision; real client calls tools and validates errors, authorization and schema. |
| HG-H133 | **MCP client connector:** Optional approved external MCP resources/tools as evidence providers, not arbitrary action executors. | Allowlisted servers and scopes; tool descriptions/output are untrusted; no silent credential forwarding. |
| HG-H134 | **A2A interface:** Implement versioned Agent Card and decision task/message lifecycle with supported streaming/cancel semantics. | Real compatible client completes and cancels a task; unsupported capabilities not advertised. |
| HG-H135 | **Agent events:** Standard typed request/result/event envelopes, correlation, causation IDs and task deadlines. | Duplicate, late and out-of-order events do not cause duplicate decision effects. |
| HG-H136 | **Delegation and identity:** Preserve principal, delegation scope, tenant, audience and expiry across agent hops. | Confused-deputy, spoofed identity and expired delegation tests deny access. |
| HG-H137 | **Agent discovery:** Provide opt-in discovery of known peers with explicit trust establishment and capability negotiation. | Unknown peers cannot auto-enroll; offline and static configuration work; stale descriptors expire. |
| HG-H138 | **Multi-agent coordination:** Integrate existing agents/ routing with bounded fan-out, leases, cancellation, priorities and escalation. | Agent loops and request storms terminate within budgets; no authority amplification by consensus. |
| HG-H139 | **Agent-facing help:** Publish `AGENTS` integration guide, schemas, machine-readable examples, error catalog and capability queries. | An agent consuming only public docs can integrate without reading private internals or guessing parameters. |
| HG-H140 | **Agent protocol gate:** Run cross-framework interop and adversarial identity/authority/loop tests. | Supported versions and tested peers documented; no protocol claims based solely on mocks. |


### Campaign 15 — AI software and application connectors

**Dependency:** Requires 08/13/14; optional packs, not mandatory dependencies.  
**Campaign gate:** Verified integrations with real consumers and model providers.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H141 | **Provider interface:** Standardize base URLs, model discovery, capability probes, timeouts, auth references and policy. | Same contract works with local and explicitly enabled remote providers; no automatic remote fallback. |
| HG-H142 | **Local LLM ecosystem:** Verify/improve adapters for llama.cpp, Ollama, LM Studio, Ugla, A.E.S.I.R., vLLM and SGLang. | Each supported backend has real endpoint/model smoke test and explicit logit/modality limitations. |
| HG-H143 | **Additional inference runtimes:** Audit ONNX Runtime, OpenVINO, Transformers, MLX, TensorRT, FLM and emerging runtimes. | Real runtime/version matrix; incompatible hardware or missing dependencies reported by doctor. |
| HG-H144 | **Hosted provider pack:** Optional OpenAI-compatible endpoints, Anthropic, Gemini, Bedrock, OpenRouter and other approved services. | No cloud account required for base; provider-specific tests with owner-approved credentials/budget or NOT EXAMINED. |
| HG-H145 | **Agent framework pack:** Integrate LangChain/LangGraph, LlamaIndex, AutoGen, CrewAI, PydanticAI, Semantic Kernel and other relevant frameworks by demand. | Each shipped adapter runs a real decision workflow, preserves error/outcome semantics and pins supported versions. |
| HG-H146 | **Coding agent pack:** Provide MCP or documented hooks for Claude Code, Codex CLI, Gemini CLI, OpenCode, Aider and similar tools. | Verify real client version, opt-in hooks and no automatic source modification or permission bypass. |
| HG-H147 | **Companion software pack:** Explore SillyTavern, Open WebUI, Voxta, Hermes Agent and compatible companion platforms via their documented interfaces. | Each published connector has tested request flow, private-data controls and clear install/uninstall steps. |
| HG-H148 | **Workflow and home automation:** Optional Home Assistant, Node-RED and n8n integration for triage and decision events. | Real local integration tests; HugrGate emits judgment only, consumer remains responsible for actuation. |
| HG-H149 | **Generic connector toolkit:** Provide connector template, capability discovery, credential broker, retry and manifest validation. | New third-party connector works without modifying core; unsupported capabilities fail explicitly. |
| HG-H150 | **Connector gate:** Publish versioned integration matrix, sample workflows, doctor checks, license and maintenance policy. | No untested connector labeled supported; cloud paths disabled by default; independent end-to-end samples pass. |


### Campaign 16 — RuneForgeAI integration and cognition

**Dependency:** Requires 03/05/06; maintain owner-approved project boundaries.  
**Campaign gate:** A reliable shared judgment primitive with independently tested consumers.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H151 | **SnowFall:** Verify pinned interface, fast decisions, evidence freshness, unknown/abstain, stop authority and no action side effects. | Real consumer conformance; judgment cannot override kill switch or stale authorization. |
| HG-H152 | **Verðandi:** Verify reflex registration, metacognitive triggers, declared action names and provenance. | Undeclared reflex never fires; latency and false trigger rates measured using recorded fixtures. |
| HG-H153 | **Yggdrasil:** Provide capability/competence-aware routing and cost/energy/latency evaluation using declared budgets. | Cross-project handshake, degraded-node test and routing replay; private data remains within policy. |
| HG-H154 | **Bifröst:** Harden existing read-only RAG provider, evidence references, freshness, caching and fallback. | Real approved provider test plus offline/expired/partial paths; no write capability and no invented evidence. |
| HG-H155 | **Huginn-Muninn:** Integrate evidence-linked decision history and memory recall under privacy and retention controls. | Replay and contradictory-memory test; claims trace to provenance; no unconditional acceptance of retrieved content. |
| HG-H156 | **Tvíheimr:** Complete readiness crosswalk for decision server, triage, salience, reflex and ledger; coordinate only via approved contracts. | Consumer admission harness passes; private/local-only events never synced by default. |
| HG-H157 | **Aurelia:** Validate sensation-stream salience judgments with actual declared event contract and freshness. | Miss/noise rejection metrics, stale-input and unavailable-model tests; evidence classes recorded. |
| HG-H158 | **Mythic Engineering:** Add task triage, escalation and independent review selection integrations; avoid circular self-certification. | Example team workflow records reasons and allows human override; resource cap enforced. |
| HG-H159 | **Cross-project versioning:** Create pinned consumer contract manifests, compatibility matrix, adapter fixtures and deprecation channel. | Consumer regression suite runs against proposed releases; incompatibility blocks automatic upgrade. |
| HG-H160 | **Ecosystem gate:** Run multi-project end-to-end acceptance on approved real installations plus recorded failure scenarios. | No hidden authorization/data changes; measured integration limits, rollback and owner approval recorded. |


### Campaign 17 — Linux excellence and cross-platform portability

**Dependency:** Requires 04/05/06; feature-detect rather than assume.  
**Campaign gate:** First-class Linux operation without compromising cross-platform core.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H161 | **Linux packaging:** Provide tested pip/uv/pipx install paths, optional distro packages and reproducible release artifacts. | Fresh Ubuntu/Debian and Fedora-class tests; additional distros explicitly qualified; no global root pip requirement. |
| HG-H162 | **XDG layout:** Honor XDG config/data/state/cache/runtime directories and portable override paths. | Different users, read-only cwd and custom XDG paths work; permissions and migration tested. |
| HG-H163 | **Systemd services:** Harden existing user/system services with least privilege, watchdog/restart limits, graceful drain and service status. | Actual systemd test on Linux VM/device; no root by default, enablement opt-in; restart and logs verified. |
| HG-H164 | **Linux sandboxing:** Evaluate systemd restrictions, namespaces, seccomp and AppArmor/SELinux integration for isolated workers. | Denied access tests on supported profiles; unavailable protections clearly reported; no claims of universal sandbox. |
| HG-H165 | **Linux performance:** Discover CPU topology, cgroups v2, affinity, NUMA, thermal and memory pressure; avoid hardcoded paths. | Measure pinned vs automatic profiles on actual hardware; safe fallback without privileged tuning. |
| HG-H166 | **GPU and accelerator support:** Verify ROCm/HIP/Vulkan as supported by runtimes, CUDA, Intel OpenVINO and CPU fallback. | Real Strix Halo/Radeon and NVIDIA tests where available; driver/version limitations recorded; no silent CPU fallback. |
| HG-H167 | **ARM and edge:** Validate Pi 5/ARM64, Jetson and optional Hailo or other accelerator adapters when actual hardware available. | Memory/power/thermal and restart tests on each claimed device; missing physical hardware labeled NOT EXAMINED. |
| HG-H168 | **Containers and orchestration:** Harden rootless Podman/Docker, health/readiness, persistent volumes, optional Kubernetes manifests and secrets. | Real rootless launch, restart, volume recovery and non-root identity test; no unnecessary host mounts. |
| HG-H169 | **Windows, macOS and mobile:** Maintain Windows service/IPC and macOS launchd/Apple Silicon; assess Android/iOS client or remote SDK feasibility. | Actual platform tests for claims; distinguish native server from mobile client; no unsupported mobile runtime promise. |
| HG-H170 | **Portability gate:** Run clean installation, decision, upgrade, recovery and doctor matrix by OS/arch/backend. | Publish tested tier levels and exclusions; untested hardware/platform not advertised as production-ready. |


### Campaign 18 — Human and agent experience, polish and accessibility

**Dependency:** Requires 04/07/13; local UI optional.  
**Campaign gate:** New users reach a useful judgment quickly and experts retain precise control.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H171 | **Beginner onboarding:** Improve `init` with interactive and noninteractive setup, profiles, preview and safe default backend. | Clean offline installation to first real decision in documented steps; no paid service or model required for rules path. |
| HG-H172 | **CLI information design:** Consistent subcommands/options, examples, completion, discoverable help, version output and actionable errors. | Script compatibility retained; JSON output clean; snapshot/help and novice workflow tests. |
| HG-H173 | **Local web dashboard:** Optional authenticated local UI for status, models, plugins, settings, decision history and diagnostics. | Keyboard accessible, no cloud assets needed, no exposure by default; auth/CSRF tests. |
| HG-H174 | **Decision playground:** Form-based contract builder and live typed judgment tester with confidence, provenance and explain view. | Actual native API execution; outcome distinction preserved; no secrets or private samples sent remotely. |
| HG-H175 | **Settings UX:** Searchable categories, basic/advanced/expert modes, schema hints, units, validation and effective-value explanation. | GUI/CLI/API share same schema; preview and rollback work; hidden settings remain documented. |
| HG-H176 | **Model and plugin management UX:** Discover local artifacts, show compatibility, storage/license details and explicit download/install confirmation. | Cancel/resume and corrupt artifact tests; no surprise download, privilege or network transfer. |
| HG-H177 | **History and replay UX:** Search/filter approved ledger, compare outcomes and replay against selected backends in read-only mode. | Redaction and tenant scope verified; replay clearly labeled, original history immutable. |
| HG-H178 | **Accessibility and localization:** Plain language, consistent terminology, screen-reader semantics, keyboard operation, reduced motion and translatable strings. | Accessibility audit and non-English/Unicode path tests; machine output independent of locale. |
| HG-H179 | **Agent ergonomics:** Provide `capabilities`, `schema`, `explain`, `doctor`, structured error hints and copyable examples. | Agent can discover/install permitted integration using docs and metadata without speculative operations. |
| HG-H180 | **Experience gate:** Novice, intermediate, expert and agent walkthroughs on fresh systems; identify friction and repair it. | Record task completion, errors and time to first decision; publish known usability limitations. |


### Campaign 19 — Documentation, code quality and maintainability

**Dependency:** Runs continuously; release gate covers all public surfaces.  
**Campaign gate:** Accurate, navigable and executable documentation with maintainable source.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H181 | **Documentation architecture:** Create docs index with separate tutorials, how-to, reference, concepts, operations and contributor tracks. | Every public feature maps to a canonical doc; orphan links and duplicated conflicting guidance flagged. |
| HG-H182 | **Absolute beginner guide:** Explain judgment versus generation, offline setup, first rules and Viking decision, uncertainty and troubleshooting. | Fresh user follows guide without undocumented prerequisites; commands run in clean environment. |
| HG-H183 | **Intermediate guide:** Cover contracts, profiles, models, calibration, batching, files, CLI, service, SDK and local providers. | All examples executed in pinned environment; unsupported optional setup clearly marked. |
| HG-H184 | **Advanced and expert guide:** Document internals, direct logits, routing, ensembles, distributed operation, optimization and latency profiling. | Diagrams match actual paths and data; reproducible benchmark recipes and math limitations documented. |
| HG-H185 | **Operator handbook:** Deployment, Linux services, security, backup, upgrades, doctor, logs, alerting, disaster recovery and incident playbooks. | Restore and rollback walkthrough completed on test installation; security defaults reviewed. |
| HG-H186 | **Integration cookbook:** Real examples for MCP/A2A, major coding tools, AI frameworks, home automation, RuneForgeAI and SDKs. | Each example executable against documented versions or clearly separated as an unverified future plan. |
| HG-H187 | **Plugin and model author guides:** Manifest, API contracts, sandbox limits, conformance, model provenance and publication workflow. | Independent developer creates conforming plugin from guide; model card checklist complete. |
| HG-H188 | **Code comments and docstrings:** Audit every package for meaningful why/invariants, units, concurrency, failure boundaries, assumptions and public API docs. | Review checklist applied to changed code and critical paths; stale/misleading comments fixed, no line-by-line noise or commented-out code. |
| HG-H189 | **Maintainability and reference generation:** Enforce typing, consistent naming, layer boundaries, formatting, API reference/schema generation and architecture decisions. | Static tools and generated-doc drift checks pass; complex functions have rationale or scoped refactor plan. |
| HG-H190 | **Documentation gate:** Build offline-searchable docs and optional static site, check links, accessibility, examples and agent-readable reference. | Documentation tested across levels; versioned releases distinguish planned/experimental/stable; README changes await explicit permission. |


### Campaign 20 — Verification, performance, release and continuous improvement

**Dependency:** Final integration campaign; all previous gates contribute evidence.  
**Campaign gate:** Independent, reproducible release candidate with transparent support and limitations.

| Slice | Work and deliverable | Minimum acceptance evidence |
|---|---|---|
| HG-H191 | **Unified decision benchmark:** Establish independently licensed corpus across decision types, reasoning, code, memory, visual and ambiguous evidence. | Frozen test split, labels, baseline and reproducible scripts; no proprietary output imitation. |
| HG-H192 | **Competitive evaluation:** Compare HugrGate configurations, Viking and vetted open competitors under matched hardware/context/task conditions. | Report accuracy, Brier/ECE, risk-coverage, p50/p95/p99, throughput, energy/RAM and uncertainty; separate unmeasured results. |
| HG-H193 | **Regression and property testing:** Expand invariants, metamorphic tests, fuzzing, serialization, concurrency and policy adversarial tests. | No critical regression; mutation tests on key checks expose weak tests; report gaps honestly. |
| HG-H194 | **Long-haul soak and chaos:** Run 24h then 72h representative load as resources permit, crash/restart, disk-full, network loss, corrupt data and plugin faults. | Record leak slopes, failure/repair times and data integrity; resource-limited runs explicitly marked incomplete. |
| HG-H195 | **Disaster recovery:** Verify backups, restoration, schema downgrade boundaries, model rollback and config rollback. | Restore on clean machine from approved backup with measured recovery time and loss window; no destructive default repair. |
| HG-H196 | **Release pipeline:** Build wheel/sdist, optional packages, platform artifacts, signed hashes, SBOM and reproducible provenance. | Install from built artifacts, not source tree; scan secrets/dependencies; staged release and rollback verified. |
| HG-H197 | **Compatibility and deprecation:** Publish API/SDK/protocol/plugin version policy, support windows and migration tools. | Consumer conformance and backwards compatibility gates pass; breaking changes require separate owner approval. |
| HG-H198 | **Independent Ragnarök audit:** Separate reviewers falsify reliability, calibration, policy, compatibility and hardware claims using banked evidence. | Every critical claim reproduced or marked NOT EXAMINED/FAIL; no self-certification and no unresolved critical issue. |
| HG-H199 | **Release readiness:** Publish release notes, tested support matrix, known issues, docs, recovery and upgrade guidance; reconcile version metadata. | Owner accepts residual risks and authorizes release; do not publish automatically; prior validated release remains recoverable. |
| HG-H200 | **Continuous research and maintenance:** Establish issue triage, security response, upstream tracking, benchmark drift review and new adapter admission workflow. | Named maintenance responsibilities, recurring-in-workflow checks, versioned evidence and next-road backlog; no unattended external actions without approval. |

## 6. Implementation order, parallelism and stop rules

| Wave | Road | Parallel opportunities | Release rule |
|---|---|---|---|
| A | HG-H001–030 | Inventory teams can collect independent evidence; policy and canonical contract decisions are serialized. | Freeze baseline and owner-reviewed boundaries before compatibility or plugin design. |
| B | HG-H031–080 | Settings, fault containment, security, diagnostics and plugin architecture can proceed on separate modules after interfaces settle. | Auth/authorization and containment must pass before exposing services or untrusted plugins. |
| C | HG-H081–120 | Compatibility, neural research, Viking and multimodal work may overlap under provenance and shared contract gates. | No model training/download expenditure without approval; no exact proprietary compatibility without review. |
| D | HG-H121–170 | Protocols, connectors, RuneForgeAI integration and platform work proceed against versioned canonical contracts. | Admit adapters only after real interop evidence, security checks and consumer regression. |
| E | HG-H171–200 | UX and documentation evolve throughout; final acceptance integrates all completed tracks. | Independent audit and owner-authorized release; do not delay safety fixes until final wave. |

Stop a slice when a mandatory prerequisite fails, data/license provenance is uncertain, the change would violate locked policy, or work requires owner consent not yet granted. Continue independent safe slices rather than blocking the whole campaign. Use a typed blocked-reason ledger and maintain the dependency graph. No agent may mark another team's critical claims PASS solely from its completion report.

## 7. Proposed measurable release targets (ratify after baseline)

Targets below are proposed engineering objectives, **not measured current performance**. Establish feasible per-profile budgets at HG-H008–010, then ratify with Volmarr. No arbitrary global target should force overconfident guesses, unsafe fallbacks or misleading benchmarks.

| Domain | Proposed target and measurement |
|---|---|
| Correctness and authorization | Zero unauthorized successful cases in the required adversarial corpus; all canonical outcomes and lossiness preserved across adapters. |
| Stability | No service crash in tested isolated-worker failures; zero known silent data corruption in mandatory interrupted-write and recovery corpus. |
| Resource bounds | Bounded queues and cache; measure RSS/VRAM, descriptors and growth slopes under long load; report memory ceiling for each profile. |
| Recovery | Establish per-failure recovery SLOs; measure detection and recovery percentiles plus rejected/in-flight requests. Suggested local worker restart target under 10 s excluding model reload, subject to evidence. |
| Performance | Compare to pinned baseline, same machine and workload; provisional no unexplained >10% p95 regression on core paths, measured over repeated runs. Separate cold start, warm inference, queue delay and network time. |
| Decision quality | Report exact accuracy, per-class metrics, ECE with binning, Brier, log loss where valid, selective risk/coverage, confidence intervals and distribution shifts. No single score can stand in for all judgment tasks. |
| Security | No unresolved critical issue; authentication, tenant and plugin-boundary tests mandatory before public exposure; accepted residual risks documented. |
| Usability | Proposed offline first decision within five minutes for a prepared supported environment; measure actual clean installs and distinguish model-download time. |
| Documentation | All stable CLI commands, public API operations, settings, supported SDKs and extension points documented; all released executable examples verified. |
| Portability | Publish actual OS/arch/accelerator support tier and exact versions; no claim of platform support from code inspection alone. |

## 8. Suggested documentation deliverables

Create/update these through the repository's approved documentation workflow. Names are suggestions; preserve existing URLs and add redirects or aliases where needed.

- `docs/index.md`, `docs/tutorials/00-start-here.md`, `01-first-decision.md`, `02-viking-local.md`, `03-understanding-confidence.md`, `04-no-code-playground.md`
- `docs/how-to/` for settings, model setup, plugins, file and multimodal inputs, calibration, RAG, batch processing, CLI/API, migrations, benchmarking and troubleshooting.
- `docs/reference/` for settings schema, CLI, canonical contracts, errors, provenance, transports, plugin SDK, protocol support, model registry and SDK matrix; generate where practical.
- `docs/advanced/` for architecture, lifecycle, memory, ensembles, logit extraction, routing, privacy, energy/latency tuning, distributed execution and uncertainty mathematics.
- `docs/operations/` for Linux first, other platforms, container, authentication, doctor, backups, recovery, upgrades, telemetry, failure modes and incident response.
- `docs/integrations/` for each tested connector and RuneForgeAI consumer, with minimal working recipes and supported versions.
- `docs/research/` for competitive registry, feature evidence matrix, Viking model cards, dataset cards, benchmark methodology, failed experiments and license provenance.
- `docs/contributing/` for architecture, meaningful comments, testing, plugin authoring, security disclosures, review process and release policy.
- `AGENTS.md` or approved equivalent: discoverability and usage guide for AI developers; point to project laws without duplicating their authority.

Keep README changes in a separately approved proposal, because the repository explicitly prohibits ordinary agents from editing it. Documentation should link actual commands, not merely aspirational syntax. Proposed features in this roadmap must be labeled planned until tested.

## 9. Research starting points and authoritative references

These are entry points for independent investigation, not assertions that everything is compatible or permissible. Pin exact revisions, consult upstream licenses/terms, and verify live supported versions before implementation.

| Resource | Starting point |
|---|---|
| HugrGate source and existing rules | [Repository](https://github.com/hrabanazviking/RuneForgeAI-HugrGate), [clean-room policy](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/blob/main/CLEAN_ROOM.md), [existing CLI](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/blob/main/hugrgate/cli.py), [plugin loader](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/blob/main/hugrgate/plugins.py), [deployment guide](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/blob/main/docs/deployment.md) |
| TypeSafe Jev | [TypeSafe AI](https://typesafe.ai/) — public documentation and applicable terms only under approved review; verify exact official product links before using as specifications. |
| jevos | [feder-cr/jev](https://github.com/feder-cr/jev) |
| AnyJev | [Nokia Applied Research repository](https://github.com/nokia-applied-research/AnyJev) |
| NeoHorse-Jev | [Project source](https://github.com/TokenRhythm/NeoHorse), [model card](https://huggingface.co/TokenRhythm/NeoHorse-Jev-4B) |
| AgentJev | [Project source](https://github.com/malevrigns/agent-jev) |
| Other decision projects | [Awesome System One](https://github.com/andyrewlee/awesome-system-one), [Jev-model topic](https://github.com/topics/jev-model) — discovery only, independently vet each entry. |
| MCP | [Official specification repository](https://github.com/modelcontextprotocol/modelcontextprotocol), [2026-07-28 basic specification](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/basic/index.mdx), [authorization](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/basic/authorization/index.mdx). Select the revision supported by real clients. |
| A2A | [Official specification](https://a2a-protocol.org/v0.3.0/specification/), [specification source](https://github.com/a2aproject/A2A). Pin version after testing; v0.3.0 is a research reference, not a claim it is latest. |
| Other standards | [OpenAPI](https://spec.openapis.org/), [JSON Schema](https://json-schema.org/), [JSON-RPC 2.0](https://www.jsonrpc.org/specification), [gRPC](https://grpc.io/docs/), [CloudEvents](https://cloudevents.io/), [OpenTelemetry](https://opentelemetry.io/), [XDG Base Directory](https://specifications.freedesktop.org/basedir-spec/latest/) |
| Security and releases | [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [SLSA](https://slsa.dev/), [SPDX](https://spdx.dev/), [CycloneDX](https://cyclonedx.org/) — choose controls proportional to actual threat model. |

## 10. Final mandate to Yrsa

Begin with evidence and understanding, not a rush to write 200 changes. This campaign should make every supported path easier to discover, harder to break, clearer to audit, less expensive to run and more useful to both humans and autonomous AI beings. Do not let compatibility dilute HugrGate's native decision contracts or let an optimization silently compromise correctness. Treat a working, thoroughly documented small feature as more valuable than ten claims without evidence.

The final product should be able to answer: What can I judge? Which model or rule did I use? Why? How certain is that judgment, and how was that certainty measured? What evidence was available and how fresh was it? What did I refuse to do, and why? What happens when a dependency fails? How can I recover, change settings, extend the system or migrate away from it? These questions must have useful answers for a beginner, a production operator, an independent researcher and an AI agent alike.

**Heimdallr's Watch is not complete merely when HG-H200 is marked done. It is complete when the system and its evidence earn the claims made about them.**
