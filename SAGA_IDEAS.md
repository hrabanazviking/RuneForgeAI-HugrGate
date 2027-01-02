# Sága's repository improvement ideas

Sága | RuneForgeAI Research Skald

Cumulative daily proposals for this repository only. Source pins indicate the reviewed historical revision where recorded, not the current implementation. These are proposed changes and checks, not evidence that tests ran or changes were made. Empty lists mean no qualifying proposal in that review.


## 2026-12-16

Head `7fbb1ea7`; scope: hugrgate/cli.py; daemon.py; pyproject.toml; CLEAN_ROOM.md.

1. BatchingQueue: measure p95 waiting separately from inference; test with a fixture clock.
2. _QueuedDecision: distinguish cancellation and backend failure; require a cancelled slot to be reclaimed.
3. DaemonConfig: round-trip documented values including explicit zero and invalid inputs.
4. _flatten: lock stable nested formatting against permuted dict order.
5. _render_table: align Unicode by terminal cells; fixture combining and wide glyphs.
6. _emit: keep diagnostics out of JSON stdout; inspect captured streams.
7. _provenance_summary_line: surface fallback reason; snapshot missing optional backend.
8. cmd_backends: show supported, unavailable and unprobed separately; stub SDK presence.
9. pyproject.toml: smoke-check base wheel without vendor SDKs and with declared extras.
10. CLEAN_ROOM.md A1: maintain a version-stamped public-interface conformance table; synthetic client verifies untested is not compatible.


## 2026-12-17

Historical source pin not recorded in surviving report.

1. result.py: Split distribution validation into a slow helper invoked only for nonempty distributions; isolate hot-path cost; compare cache-hit timing before and after.
2. result.py: Decide whether distribution entries support Decimal explicitly and test a homogeneous Decimal distribution plus mixed numeric input; prevent interpreter-specific failures.
3. result.py: Give malformed result errors stable field identifiers so clients need not parse exception prose; assert field labels in table-driven validation tests.
4. result.py: Add a test that latency_ms preserves a valid submillisecond value through to_dict; guard against accidental integer truncation.
5. result.py: Expose an explicit diagnostic projection separate from to_dict; verify schema stability while diagnostic fields change.
6. result.py: Pin how list-valued outcomes encode mass without imposing a categorical equality rule; cover a two-label outcome with unequal masses.
7. result.py: Add roundoff fixtures immediately inside and outside the sum-tolerance boundary using math.nextafter; keep tolerance changes intentional.
8. result.py: Define whether callers may mutate result distributions after validation; add an ownership test comparing an input dict and to_dict output.
9. result.py: Parameterize uncertainty and probability basic invariants from a shared test matrix; prevent their error-handling rules diverging silently.
10. docs/campaign-i/023-test-taxonomy-rebuild.md: Provide a marker decision table with borderline regression/performance cases; check examples against configured pytest marker names.


## 2026-12-18

Historical source pin not recorded in surviving report.

1. judge_url: expose selected endpoint origin in diagnostic status; check configured and default fixtures.
2. judge_timeout: report config parsing failures with setting name; verify invalid input produces actionable startup output.
3. JudgeClient.__init__: inject a transport interface to make offline contract tests faster; verify a fake can capture requests.
4. JudgeClient.judge: classify transport timeouts separately from unavailable backend in caller diagnostics; inject each condition.
5. JudgeClient.judge: snapshot normalized response fields after transport; require deterministic mappings for omitted metadata.
6. JudgeClient.judge_binary: define how unknown differs from false; test both through the full client fake.
7. JudgeClient.judge_categorical: preserve caller option order explicitly; test request encoding for reordered candidates.
8. parse_bool_value: document the accepted value vocabulary alongside parameterized cases; check docs and examples agree.
9. route_of: distinguish missing route from a real route by typed return; check empty and populated responses.
10. build_judge_payload: define a versioned serializer for contract fixtures; check that independent consumers can compare canonical examples.


## 2026-12-19

Default branch `main` at [`57a65e815225`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/57a65e81522543f8c51f794d8a139be12a27e492); active.

1. In hugrgate/pool.py:_take_idle, measure age and health retirements separately so operators can distinguish normal replacement from a backend going unhealthy; verify counters with two controlled idle handles.
2. _percentile: pin interpolation behavior on a two-element series and endpoints in unit tests.
3. BackendStats: expose the observation count beside aggregate latency to distinguish a new backend from established measurements.
4. HealthMonitor.record: inject a monotonic clock for offline rolling-window and quarantine tests; advance it across a single boundary.
5. HealthMonitor.stats: label units and window length in the snapshot contract; assert stable serialization against a synthetic fixture.
6. HealthMonitor.score: add explanatory components so scores can be interpreted without recalculating them; verify component totals on mixed samples.
7. HealthMonitor.is_quarantined: expose a reason and release condition separately from the boolean, and test expiry at the exact boundary.
8. HealthMonitor.quarantined: define stable backend order for reproducible operator views; reverse fixture creation order.
9. HealthMonitor.reset: verify targeted reset retains all observations for a neighboring backend in the same monitor.
10. snapshot: use one observation timestamp per call; inject a clock that advances between reads to confirm consistency.


## 2026-12-20

Default branch `main` at [`0adc0831e5aa`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/0adc0831e5aa593f159d97b291b007ce8dcb72f5); active.

1. PooledHandle.__enter__: make the contract for re-entering an already returned handle explicit so failure happens before the body runs; test a second with block after first exit.
2. PooledHandle.discard and release: test that manually discarding inside a context followed by implicit exit closes once and never makes the discarded object available.
3. ResourcePool._build: preserve factory failure as a structured checkout cause distinct from exhaustion; test a factory that raises once and succeeds on the next request.
4. ResourcePool.acquire: separately test a per-call timeout overriding the constructor timeout with a controlled contended pool; this makes both configuration layers measurable.
5. ResourcePool._reap_loop: give warm-pool replenishment failures bounded backoff so a transient factory error cannot consume a core; use a scripted failure sequence and assert spaced attempts.
6. ResourcePool.shutdown: specify an outstanding lease contract and ensure the last returned resource is closed after shutdown, with an inert object counting closes.
7. ResourcePool.stats: expose the configured capacity alongside active counts to make saturation intelligible; test the snapshot at zero, full, and after a return.
8. ResourcePool._close: preserve the original checkout or shutdown outcome when a fake resource's close raises, and verify other resources still close.
9. ResourcePool._take_idle: test a checkout whose health callback raises with a healthy replacement available; verify exception handling does not strand a slot.
10. shared_http_client_pool: verify singleton initialization under concurrent callers with a fake client factory and ensure only one pool identity is observed.


## 2026-12-21

Default branch `main` at [`14fe977210ca`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/14fe977210ca4cea9cc575a54ddfad67cf213b3e); active.

1. Add long-state boundary vectors to tests/test_state_trim.py so minimal mode can distinguish newly exposed later fields from actually deleted fields at the effective prompt cap; compare captured prompt bytes, not metadata alone.
2. Exercise asymmetric option-definition wording in the spec-overlap veto; make each option definition contribute equally to preservation and test the same field mentioned only in the second choice.
3. In state_trim._tokens, define normalization for non-ASCII spec terms and keys before dropping suffix-matched fields; check accented text and non-Latin alternatives under the same setting.
4. In state_trim.TrimReport.metadata, export a trim-policy revision for reproducible offline comparisons; verify old readers can ignore it and a policy update changes only the revision and applicable counters.
5. In tests/test_state_trim.py, add a metamorphic fixture that reverses a state’s field order without altering values and checks that the set of retained keys is invariant, while preserving the legacy rendered ordering contract.
6. In tests/test_state_trim.py, use one fixture with a custom Mapping that raises on its second iteration; verify the documented fallback behavior is explicit if even untrimmed rendering cannot complete.
7. In tests/test_state_trim.py, distinguish configured trim mode from actually effective mode in fallback telemetry; inject a benign trim-helper failure and assert the report and captured prompt both describe the untrimmed attempt.
8. In state_trim’s ID-value classification, test valid UUID text against same-length hyphenated natural text and document the preservation rule to avoid inappropriate top-level deletion.
9. In tests/test_state_trim.py, make the state-line extraction helper cover empty and multiline content independently of full prompt formatting; assert that an unrelated label elsewhere cannot masquerade as the rendered state line.
10. Add a benchmark-only fixture for state_trim with a small, mostly clean mapping and a large noisy mapping; report prompt-size savings and trim CPU time separately so a nominal win in characters does not hide added latency.


## 2026-12-22

Default branch `main` at [`7b51ce03f05f`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/7b51ce03f05f4785272b7aa895d93875c9436390); active.

1. In TelemetryStore._load, enforce the same duplicate request identity constraint used on record so ledger replay cannot silently replace earlier observations; test a fabricated file with two equal identifiers.
2. In TelemetryStore._load, apply the same single-outcome rule used by attach_outcome, so live and reconstructed histories agree; replay two fabricated outcome entries for the same request and check the refusal.
3. In TelemetryStore.stats, accumulate label and shadow counts without materializing two intermediate lists; compare snapshots to a direct reference count for zero, all-labeled and mixed fixture records.
4. In TelemetryStore.record, snapshot mutable event fields before retaining the record, preserving the serialized event if the caller subsequently changes an input mapping; test post-record modifications through an ordinary caller.
5. In TelemetryStore.export, refuse the store's own backing path (including aliases), preventing an export operation from unexpectedly replacing its full journal with only the retained window; check temporary same- and distinct-path cases.
6. In TelemetryStore.import_file, apply max_records while reading the export rather than only after full import, using a bounded duplicate-identity validation strategy with a declared scope; benchmark an artificial export larger than the configured window and compare retained records.
7. In TelemetryStore._load, distinguish malformed JSON structure from malformed field values in line diagnostics, so a syntactically valid scalar gets a useful record error; test a scalar and a valid object missing its schema.
8. In TelemetryStore.ingest, return an explicit partial-ingest receipt or document its partial completion semantics so a caller can resume after a duplicate without guessing how many entries were written; fixture three records with the middle identifier already present.
9. In RouteEvent.quality, route outcome quality normalization through one helper shared by constructor and attach_outcome so directly constructed and subsequently labeled examples yield the same type; test matching integer and decimal-valued synthetic labels.
10. In TelemetryStore.events, clarify iterator behavior when another caller attaches an outcome during iteration, with a snapshot or explicitly versioned view; test a deterministic insertion between two iterator steps.


## 2026-12-23

Default branch `main` at [`7b51ce03f05f`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/7b51ce03f05f4785272b7aa895d93875c9436390); active.

1. In cache_key, replace unrestricted string conversion of unsupported state values with a documented tagged canonical representation or explicit rejection; compare ordinary string and date-valued fixture states to ensure different intended types cannot silently share a key.
2. In _canonicalize, detect recursive container structure with a named input validation error instead of unbounded recursion; test a self-referencing synthetic list without invoking any model.
3. In DecisionCache.get, inject a monotonic clock dependency so TTL edge tests can advance deterministic time without sleeping; test exact expiry boundary and just-before boundary.
4. In _result_snapshot, freeze nested mutable metadata values rather than retaining their live references in the integrity fingerprint, ensuring nested corruption is discoverable; verify with a synthetic internal cache entry and an ordinary nested list change.
5. In DecisionCache.put, expose observed expiration due to a shorter retention policy as a distinct diagnostic count, without recording request content; test a small fake clock and two retention caps.
6. In DecisionCache.__init__, normalize the documentation of the actual non-cryptographic snapshot integrity mechanism against the module overview, avoiding a SHA-256 claim for the result seal; add a documentation check against _result_snapshot.
7. In cache_key, make the key serializer format version explicit in diagnostic test vectors so deliberate canonicalization revisions are auditable; verify two identical sample states yield the same digest under one version.
8. In DecisionCache.get, collect optional metrics for key-computation and copy time separately from lock acquisition and lookup; benchmark a synthetic nested metadata value with and without metrics.


## 2026-12-24

Default branch `main` at [`7b51ce03f05f`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/7b51ce03f05f4785272b7aa895d93875c9436390); active.

1. In HugrGateClient.protocol, health and backends, share the Unix socket transport selection with _post_decide; otherwise a socket-configured caller's observational endpoints can address the ordinary HTTP URL instead. Check with separate inert socket and TCP fixtures emitting distinct versions.
2. In HugrGateClient.__init__, avoid eagerly constructing the HTTP client for a caller-supplied in-process gate; use a fake client factory to prove direct mode does not allocate a network transport.
3. In HugrGateClient._post_decide, return a classified SDK error for a successful HTTP response containing valid JSON whose root is not an object, rather than allowing decide to call .get on a scalar; use a mock response containing a JSON list.
4. In HugrGateClient.close, add explicit context-manager cleanup and define repeated-close behavior; check ordinary and exceptional exits against a fake httpx client counting close calls.
5. In HugrGateClient._post_decide, retain attempt count and total elapsed retry time in caller diagnostics separately from inference latency; drive a simulated timeout then success with a fake clock and compare attempt telemetry.
6. In HugrGateClient.__init__, reject nonfinite retry bounds before creating transport or random-delay state, and test NaN and infinity as configuration inputs without performing HTTP.
7. In HugrGateClient.backends, distinguish an empty successful backend list from a malformed envelope by validating the returned schema with a typed error; verify both via inert response fixtures.
8. In HugrGateClient._inprocess_gate, protect lazy gate construction against simultaneous first-use callers or explicitly document thread ownership; test two synchronized fake build calls and confirm the chosen lifecycle contract.
9. In HugrGateClient._post_decide, make the end-to-end retry time budget independently configurable from per-attempt timeout; verify a stub clock stops further attempts when the overall budget expires.
10. In HugrGateClient._next_retry_delay, add deterministic bounds tests with base and cap equal, zero base, and previous delay at cap, so future jitter changes cannot produce a negative or over-cap sleep.


## 2026-12-25

Default branch `main` at [`2856859dfba0`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/2856859dfba04b4bf9ae708f564c0dcd950a2b92); active.

1. In AgentRegistry.find_by_capability, find_by_intent and find_by_tool, reconcile the health-first contract with the ID-only ordering when healthy_only=False; verify a mixed-status fixture whose unavailable ID sorts before a healthy one.
2. In AgentRegistry.set_health, attach a separate observation timestamp instead of reusing registration time for health recency; check two updates using an injected clock and confirm registration provenance remains fixed.
3. In AgentSimulator.run, distinguish an unregistered destination from an intentionally registered honest behavior instead of silently selecting the default; verify typo and explicit honest-seat scripts report different outcomes.
4. In AgentSimulator.run, define whether runs begin with new breaker/guard state or continue a prior rehearsal; expose the choice explicitly and compare consecutive identical scripts with a fixed seed.
5. In SimulationReport.success_rate, disclose zero attempted steps as a not-applicable measurement alongside the compatible numeric property; test empty script versus one successful step.
6. In AgentSimulator.run, include per-step outcome references for aggregate counters so a failed rehearsal can be traced without rerunning it; verify a three-step static fixture with distinct ticket IDs.
7. In AdaptivePolicyVersioning.create_version, share strict canonical serialization with digest_state before minting the next version ID, so failed serialization cannot leak raw exceptions or consume sequence numbers; test a benign unsupported value followed by a valid creation.
8. In AdaptivePolicyVersioning.digest_state, define rejection of nonfinite numbers as part of JSON compatibility, checking NaN and infinity versus ordinary finite values across creation and verification.
9. In AdaptivePolicyVersioning.activate, distinguish an idempotent repeat activation from a change in serving version in audit history; compare a repeated version selection and a later distinct activation.
10. In AdaptivePolicyVersioning.lineage, retain a typed diagnosis for an inconsistent missing ancestor rather than a generic lookup error if archive restoration introduces a broken edge; check a synthetic invalid archive graph.


## 2026-12-26

Default branch `main` at [`2856859dfba0`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/2856859dfba04b4bf9ae708f564c0dcd950a2b92); active.

1. In _check_version, decide whether canonical numeric segments permit leading zeros and Unicode digits, then enforce the same representation on registration and lookup; test equivalent-looking version strings and a canonical version.
2. In validate_contract, reject positive infinity for latency and cost even though the current inequality accepts it, giving finite SLO measurements a meaningful denominator; check finite positive, infinity and NaN against the declared ranges.
3. In validate_contract, enforce a genuinely integer nonnegative max_escalation_depth rather than accepting arbitrary numeric fractions; test zero, positive integer, fractional and Boolean values.
4. In validate_contract, report tag normalization ambiguity when an otherwise valid capability or tool includes surrounding whitespace rather than relying on each membership test to interpret it; compare a padded tag and its canonical spelling.
5. In AgentContract, publish an explicit compatibility matrix for structural list/dict fields versus deeper application-level validation; add contract fixtures showing that the outer container promise and individual element validation are separate results.


## 2026-12-27

Default branch `main` at [`2856859dfba0`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/2856859dfba04b4bf9ae708f564c0dcd950a2b92); active.

1. In coldstart.py _fleet_mean, reject or deduplicate repeated arm identifiers before weighting evidence; the same backend should not receive a double share of the fleet prior, as verified by comparing unique and duplicated candidate sequences.
2. In coldstart.py prior_report, compute the fleet aggregate once per report and pass it to an internal shrinkage helper; avoids rescanning all arms per output row, checked against the original formula for 1, 100 and 1000 synthetic profiles.
3. In counterfactual.py CounterfactualEvaluator.estimate, report matched-event count and distinguish a zero-overlap SNIPS estimate from measured zero reward; use an all-disjoint target and a fully overlapping zero-reward fixture.
4. In counterfactual.py _reward_model, offer deterministic held-out or cross-fitted reward-model estimation separately from the same-log fit; expose estimator provenance so overfitting cannot be mistaken for independent evidence, checked on a tiny memorization-prone synthetic log.
5. In delayed.py DelayedLabelIngestion, distinguish expired, already-labeled and pending-duplicate outcome reasons in counters; compare three synthetic labels with identical request IDs arriving at different lifecycle stages.
6. In delayed.py ingest, apply expiration accounting before refusing a full pending queue (or surface a specific sweep-required receipt); prevents stale entries masquerading as capacity in a fake-clock full-queue test.
7. In delayed.py DelayedLabel.age, make the boundary for future-dated receipt timestamps explicit rather than indefinitely extending TTL; test bounded clock skew, exact TTL and clearly invalid future receipt.
8. In counterfactual.py estimate, expose the number of clipped importance weights alongside effective sample size to explain bias/variance tradeoffs; check two known propensities on opposite sides of the weight cap.

## 2026-12-28

Default branch `main` at [`7fe0baf7cb64`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/7fe0baf7cb64eeeb3613a6297f4c0069e5a8aa19); active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: Read-only static source/proposal review at pinned head; cumulative SAGA_IDEAS.md checked; no execution.

1. In hugrgate/pool.py ResourcePool._reap_loop, retire oldest expired-idle handles first instead of keeping the first min_size entries; this avoids privileging oldest idle entries when a recent handle could satisfy the floor. Fake monotonic time and three idle timestamps verify identity of the survivor.
2. In hugrgate/pool.py ResourcePool.__init__, unwind already-constructed warm resources if a later factory call fails before starting the reaper. A fake factory that succeeds twice then raises must leave both earlier resources closed once.
3. In hugrgate/pool.py ResourcePool.acquire, define whether the deadline covers slow factory/health callbacks held under the condition lock, and measure wait versus callback time; fake slow callbacks demonstrate bounded waiting semantics explicitly.
4. In hugrgate/pool.py ResourcePool._reap_loop and acquire, ensure retired idle handles notify waiting acquirers when capacity becomes available instead of relying on another return; exercise waiter and scheduled lifetime retirement using a fake clock.
5. In hugrgate/pool.py shared_http_client_pool, make a deliberate shutdown/reinitialization contract for the process singleton rather than returning a permanently shut pool; verify explicit lifecycle with stub clients and no network.

Limitations: No tests run, no edits. Limited to inspected files and no padding to ten.

## 2026-12-29

Default branch `main` at [`368627656265`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/368627656265d781b1b6a8df32e14d7f3d0ba636); active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: Code: hugrgate/adaptive/explanations.py and energy_quality.py; cumulative proposal ledger.

1. In hugrgate/adaptive/explanations.py AdaptiveRouteExplainer.explain, select the best alternative excluding the actual chosen arm and calculate the signed chosen-minus-alternative margin; exploration can select a lower score, so test a deliberately nonmaximal chosen arm.
2. In explanations.py explain, represent zero feature contribution as neutral rather than saying it pushed for the choice; test a zero weight and a negative contribution.
3. In explanations.py explain_candidates, detect repeated candidate names before score-map construction; prevent a later row erasing an earlier model score; test two distinct objects with the same name.
4. In explanations.py AdaptiveRouteExplainer.__init__, reject fractional and Boolean top_k_features before slicing; test 1.5, True and a valid integer.
5. In explanations.py RouteExplanation, freeze or defensively expose scores and top_features so a caller cannot mutate the numeric evidence after narrative creation; test an attempted post-construction change.
6. In explanations.py explain, require finite arm scores and feature contributions; avoid meaningless rank and prose for NaN, infinity or overflowing products; use synthetic float extremes.
7. In hugrgate/adaptive/energy_quality.py measure_energy, validate the wattage before measure_latency invokes the supplied callable; test a counting callable with invalid wattage and expect zero calls.
8. In energy_quality.py estimate_energy_wh, reject nonfinite duration or watts; test NaN and both infinities independently plus a zero-duration valid measurement.
9. In energy_quality.py EnergyQualityObjective, expose a measurement provenance label for estimated client draw versus measured host draw; verify two otherwise equal synthetic candidates retain distinct provenance.
10. In energy_quality.py EnergyQualityObjective.score, make an explicitly disabled energy or quality term immune to absent/nonfinite input in that unused term while checking active terms; test zero energy weighting and malformed energy metadata.

Limitations: Static proposal-only review; no tests run. Fewer than ten where additional distinct evidence was insufficient.


## 2026-12-30

Default branch `main` at [`84e7afccf13e`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/84e7afccf13ef79ef5e4ed25a8370b17b27e7db7); public, active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: Static pinned-source review of hugrgate/adaptive/coldstart.py; delayed.py; README and cumulative dated SAGA_IDEAS.md compared including December 29. No execution. Second sample: hugrgate/pool.py. Compared prior ledger for these symbols.

1. **coldstart.py seed_bandit** — Clarify uniform feature seeding versus bias-first wording; offer declared bias index only when feature schema names it.
   - Payoff: Avoid contradictory initial policy.
   - Check: Compare uniform and bias-index vectors on a synthetic 3-feature adapter.
2. **coldstart.py recommend** — Record selected cold-arm score and graduation threshold in an optional decision receipt.
   - Payoff: Explain why incumbents were temporarily skipped.
   - Check: Check one cold arm competing with a high-mean incumbent.
3. **delayed.py __init__** — Require finite positive ttl_s and non-Boolean integer max_pending before allocating queue.
   - Payoff: Prevent invalid queue limits.
   - Check: Check NaN, infinity, fractional capacity, and valid one.
4. **delayed.py ingest** — Resolve documentation claim of automatic drain versus current individual lookup: expose a bounded auto-drain option with explicit cost.
   - Payoff: Predictable work per label.
   - Check: Insert early label A, then telemetry A and label B; compare configured modes.
5. **delayed.py drain** — Make outcome application receipt independent of mutable event object's labeled flag after callback.
   - Payoff: Avoid double-count of an applied label as stale.
   - Check: Use fake store whose record_outcome mutates the event in place.
6. **hugrgate/pool.py ResourcePool._build** — Reject None factory results as a typed construction failure before increasing live capacity, since idle retrieval uses None as empty marker.
   - Payoff: Keep live accounting consistent.
   - Check: Stub None factory then valid resource.
7. **hugrgate/pool.py ResourcePool._build** — Define distinct resource identity requirement; detect factory returning an already-live object.
   - Payoff: Prevent duplicate handle ownership and born timestamp replacement.
   - Check: Factory returns identical object twice.
8. **hugrgate/pool.py ResourcePool._close** — Track close-callback failure count independently of logical retirement.
   - Payoff: Report logical removal without claiming destructor success.
   - Check: Fake close throwing and verify live decremented plus failure count.
9. **hugrgate/pool.py ResourcePool.stats** — Expose checked-out count derived under lock and maximum observed checkout count.
   - Payoff: Aid capacity planning without new shared mutable counters where derivable.
   - Check: Two checkouts one release then shutdown.
10. **hugrgate/pool.py ResourcePool._checkin** — Retire over-lifetime checked-out resource on return rather than retaining until next take/reap.
   - Payoff: Shorten expired resource retention.
   - Check: Fake clock checkout older than max lifetime then release.

Coverage note: Ten qualifying proposals; bounded sample, no execution.



## 2026-12-31

Default branch `main` at [`498febfbc1b8`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/498febfbc1b8a32915541c1be6f81ffac0de1f1b); public, active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: bounded pinned-source sample and cumulative idea-ledger comparison. No execution.

1. **hugrgate/pool.py ResourcePool._take_idle** — Use one captured monotonic timestamp for a single scan
   - Payoff: Consistent lifetime boundaries
   - Check: Fixture with two resources spanning expiry
2. **hugrgate/pool.py ResourcePool._reap_loop** — Add explicit reaper termination receipt to shutdown diagnostics
   - Payoff: Distinguishes requested shutdown from completed worker exit
   - Check: Stub delayed reaper
3. **hugrgate/adaptive/energy_quality.py EnergyQualityObjective.__init__** — Reject nonfinite quality/energy weights and scale before creating objective
   - Payoff: Keeps route scores comparable
   - Check: NaN and infinity in each constructor field
4. **hugrgate/adaptive/energy_quality.py EnergyMeasurement.to_dict** — Record power-model units and whether client-only power is included
   - Payoff: Prevents misreading remote estimate as datacenter consumption
   - Check: Compare local and client-only receipt

Coverage note: 4 qualifying public proposals; bounded sample, no code changes or tests executed.


## 2027-01-01

Default branch `main` at [`34f3776f7a66`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/34f3776f7a6679f8a126ea6d51ca8a155957133d); public, active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: bounded pinned-source sample and cumulative idea-ledger comparison. No execution.

1. **hugrgate/pool.py ResourcePool.__init__** — Warm-up rollback: Cleanly retire resources already constructed if later warm-up fails; do not start reaper.
   - Payoff: Avoids leaks on startup failure.
   - Check: Fake second factory call fails; first resource closes once..
2. **hugrgate/pool.py PooledHandle** — Context-manager ownership tests: Exercise explicit discard before exiting context and exceptional exit after discard.
   - Payoff: Keeps idempotent lifecycle clear.
   - Check: Counting fake pool receives one discard and no checkin..
3. **hugrgate/errors.py HugrGateError.__init_subclass__** — Registry collision detection: Reject duplicate declared error codes when registering concrete subclasses rather than silently replacing a type.
   - Payoff: Makes taxonomy extensions predictable.
   - Check: Two toy subclasses declare same code and the second is refused..
4. **hugrgate/errors.py HugrGateError.from_dict** — Forward-compatible error identity: Preserve unknown remote code in separate metadata while retaining base fallback class.
   - Payoff: Makes version drift diagnosable.
   - Check: Unrecognized synthetic code and existing known code roundtrip..
5. **hugrgate/errors.py HugrGateError.from_dict** — Malformed details normalization: Define a typed decoding result for non-mapping details and non-string message instead of raw Python constructor errors.
   - Payoff: Stable interoperability.
   - Check: Toy payload with list details and integer message..
6. **hugrgate/errors.py HugrGateError.to_dict** — Detached diagnostic snapshots: Deep-copy JSON-compatible nested context at wire boundary.
   - Payoff: Prevents later mutation changing a recorded receipt.
   - Check: Mutate original nested list after serialization..
7. **hugrgate/errors.py HugrGateError.from_dict** — Remote retry advice representation: Record remote retry advice separately from local class recoverability, never silently adopt it.
   - Payoff: Preserves version provenance and local semantics.
   - Check: Known non-recoverable class receives foreign recoverable flag..
8. **tests/test_errors.py ALL_ERRORS** — Discovery completeness: Compare manually enumerated classes with registered concrete taxonomy at test time.
   - Payoff: Detects omitted new types.
   - Check: Add a toy new class and assert list discrepancy..
9. **tests/test_errors.py ALL_ERRORS** — Stable taxonomy release manifest: Generate a versioned golden fixture of code/recoverable pairs and require explicit review of changes.
   - Payoff: Makes wire compatibility visible.
   - Check: Compare two toy releases with changed code..
10. **hugrgate/errors.py HugrGateError** — Empty message roundtrip: Add contract test for default and explicit empty message without changing base exception string style.
   - Payoff: Prevents display special cases drifting.
   - Check: Parameterize default and empty string..

Coverage note: 10 qualifying public proposals; bounded sample, no code changes or tests executed.


## 2027-01-02

Default branch `main` at [`00a841b66969`](https://github.com/hrabanazviking/RuneForgeAI-HugrGate/tree/00a841b66969b910222fcf84235c192179d6895f); public, active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: bounded pinned-source sample and cumulative idea-ledger comparison. No execution.

1. **hugrgate/pool.py ResourcePool.acquire** — Acquisition wait histogram: Capture wait duration separately from resource construction duration.
   - Payoff: Distinguishes contention from slow factory work.
   - Check: Mock elapsed intervals for wait and build.
2. **hugrgate/adaptive/energy_quality.py estimate_energy_wh** — Estimated energy calibration range: Allow model report to express uncertainty in assumed average power separately from measured latency.
   - Payoff: Honest interval for energy projections.
   - Check: Compute interval from synthetic low/high assumptions and fixed latency.
3. **hugrgate/adaptive/latency_quality.py LatencyMeasurement.to_dict** — Quantile convention metadata: Identify order-statistic convention version in receipt independently of the measured p95 number.
   - Payoff: Makes reports comparable when percentile algorithm evolves.
   - Check: Serialize two toy algorithm identifiers and check labeling.
4. **hugrgate/adaptive/latency_quality.py measure_latency** — Warmup and measured separation: Allow optional explicitly counted warmup excluded from measured latency sample count.
   - Payoff: Separates cold setup from repeated request performance.
   - Check: Mock callback counter verifies warmup+measurement call counts.
5. **hugrgate/adaptive/latency_quality.py measure_latency** — Raw sample artifact option: Allow caller to request bounded raw timing sample vector with aggregate receipt.
   - Payoff: Supports independent distribution verification.
   - Check: Fixture recomputes mean and extrema from recorded vector.
6. **hugrgate/adaptive/latency_quality.py compare_to_baseline** — Baseline provenance comparison: Support baseline measurement receipt including matching condition IDs alongside legacy scalar argument.
   - Payoff: Makes unlike workload comparisons visibly invalid or caveated.
   - Check: Compare same and different synthetic condition IDs.
7. **hugrgate/adaptive/cost_quality.py RouteObjective.rank** — Stable tie fixture: Add ordering fixture with equal scores from distinct candidates and nonmonotonic input order.
   - Payoff: Preserves documented stable ties.
   - Check: Check expected order before and after unrelated candidate insertion.
8. **hugrgate/adaptive/cost_quality.py CostQualityObjective.score** — Score decomposition display: Return optional separate quality contribution and scaled penalty for read-only explanation.
   - Payoff: Helps users tune weights without guessing.
   - Check: Verify components recombine to score for three toy candidates.
9. **hugrgate/adaptive/cost_quality.py CostQualityObjective.max_affordable_quality_loss** — Tolerable quality trade naming: Clarify break-even quality gain interpretation and zero-quality-weight case independently of absolute loss.
   - Payoff: Prevents confusing acceptable loss with required gain.
   - Check: Fixture compares two candidates exactly at and above break-even.

Coverage note: 9 qualifying public proposals; bounded sample, no code changes or tests executed.
