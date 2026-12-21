# Slice 001 — Repository truth audit

**Generated:** 2026-12-21T21:20:17.094118+00:00 (deterministic re-runnable via `tools/audit_repo.py`)

## Inventory

- **Modules:** 483 Python files under `hugrgate/`
- **Total LOC:** 104564
- **pyproject version:** 1.0.0
- **Test files:** test_adaptive_bandit.py, test_adaptive_benchmark.py, test_adaptive_coldstart.py, test_adaptive_competence.py, test_adaptive_contract_competence.py, test_adaptive_cost_quality.py, test_adaptive_counterfactual.py, test_adaptive_delayed.py, test_adaptive_domain_competence.py, test_adaptive_drift.py, test_adaptive_energy_quality.py, test_adaptive_explanations.py, test_adaptive_exploration.py, test_adaptive_feedback.py, test_adaptive_latency_quality.py, test_adaptive_multiobjective.py, test_adaptive_offline.py, test_adaptive_privacy_objective.py, test_adaptive_rollback.py, test_adaptive_router_features.py, test_adaptive_safe_exploration.py, test_adaptive_shadow.py, test_adaptive_telemetry.py, test_adaptive_versioning.py, test_agents_376_contract.py, test_agents_377_triage.py, test_agents_378_intent.py, test_agents_379_tools.py, test_agents_380_memory_write.py, test_agents_381_memory_read.py, test_agents_382_notify.py, test_agents_383_attention.py, test_agents_384_escalation.py, test_agents_385_human_review.py, test_agents_386_dispatch.py, test_agents_387_registry.py, test_agents_388_health.py, test_agents_389_cost.py, test_agents_390_privacy.py, test_agents_391_fusion.py, test_agents_392_disagreement.py, test_agents_393_loopbreak.py, test_agents_394_runaway.py, test_agents_395_budgets.py, test_agents_396_provenance.py, test_agents_397_replay.py, test_agents_398_simulator.py, test_agents_399_benchmark.py, test_agents_400_release.py, test_agents_bus_dead_letters.py, test_api_inventory.py, test_arch_map.py, test_async_readiness.py, test_attention_validation_hardening.py, test_autotune_451_controller.py, test_autotune_452_objectives.py, test_autotune_453_constraints.py, test_autotune_454_thresholds.py, test_autotune_455_gates.py, test_autotune_456_latency.py, test_autotune_457_cache.py, test_autotune_458_batching.py, test_autotune_459_backends.py, test_autotune_460_weights.py, test_autotune_461_calibration.py, test_autotune_462_hardware.py, test_autotune_463_energy.py, test_autotune_464_cost.py, test_autotune_465_privacy.py, test_autotune_466_offline.py, test_autotune_467_shadow.py, test_autotune_468_canary.py, test_autotune_469_rollback.py, test_autotune_470_provenance.py, test_autotune_471_repro.py, test_autotune_472_limits.py, test_autotune_473_adversarial.py, test_autotune_474_benchmark.py, test_autotune_475_release.py, test_autotune_dryrun_dusk_c17.py, test_autotune_limits_validation_hardening.py, test_backend_registry.py, test_backpressure_validation_hardening.py, test_benchmark_determinism_dusk_s11.py, test_budget_validation_hardening.py, test_cache_config_errors_dusk_d2.py, test_cache_validation_hardening.py, test_calib_adversarial.py, test_calib_aleatoric.py, test_calib_autoselect.py, test_calib_bayes.py, test_calib_bench.py, test_calib_conformal.py, test_calib_conformal_reg.py, test_calib_coverage.py, test_calib_decomposition.py, test_calib_drift.py, test_calib_ensemble.py, test_calib_epistemic.py, test_calib_group.py, test_calib_imbalance.py, test_calib_online.py, test_calib_perclass.py, test_calib_pipeline.py, test_calib_registry.py, test_calib_risk_coverage.py, test_calib_selective.py, test_calib_sets.py, test_calib_shift.py, test_calib_viz.py, test_calib_window.py, test_chaos_backend_crash.py, test_chaos_backend_hang.py, test_chaos_bulkhead.py, test_chaos_cache_corruption.py, test_chaos_clock_skew.py, test_chaos_corrupt_model.py, test_chaos_cpu_starvation.py, test_chaos_crash.py, test_chaos_degradation.py, test_chaos_dependency_matrix.py, test_chaos_disk_full.py, test_chaos_error_rate.py, test_chaos_framework.py, test_chaos_latency.py, test_chaos_malformed.py, test_chaos_memory_pressure.py, test_chaos_network_flap.py, test_chaos_network_loss.py, test_chaos_partial_service.py, test_chaos_readonly_fs.py, test_chaos_recovery.py, test_chaos_retry_budget.py, test_chaos_scorecard.py, test_chaos_soak.py, test_circuit_validation_hardening.py, test_claimtest.py, test_cluster_auth.py, test_cluster_backpressure.py, test_cluster_bench.py, test_cluster_capabilities.py, test_cluster_chaos.py, test_cluster_discovery.py, test_cluster_distributed_batch.py, test_cluster_identity.py, test_cluster_lan.py, test_cluster_node_cost.py, test_cluster_node_health.py, test_cluster_node_latency.py, test_cluster_partition.py, test_cluster_policy_sync.py, test_cluster_privacy_boundary.py, test_cluster_protocol.py, test_cluster_provenance_dist.py, test_cluster_recovery.py, test_cluster_release_gate.py, test_cluster_routing.py, test_cluster_rpc.py, test_cluster_static_config.py, test_cluster_trace.py, test_cluster_transport.py, test_cluster_work_stealing.py, test_config.py, test_configgen_didyoumean.py, test_configgen_dusk_s14_explain.py, test_contracts_026.py, test_contracts_027.py, test_contracts_028.py, test_contracts_029.py, test_contracts_030.py, test_contracts_031.py, test_contracts_032.py, test_contracts_033.py, test_contracts_034.py, test_contracts_035.py, test_contracts_036.py, test_contracts_037.py, test_contracts_038.py, test_contracts_039.py, test_contracts_040.py, test_contracts_041.py, test_contracts_042.py, test_contracts_043.py, test_contracts_044.py, test_contracts_045.py, test_contracts_046.py, test_contracts_047.py, test_contracts_048.py, test_contracts_049.py, test_contracts_050.py, test_contracts_entropy_validation_hardening.py, test_corpus.py, test_cost_validation_hardening.py, test_coverage_attack.py, test_daemon_shutdown_regression.py, test_dead_code.py, test_demo_profile_hygiene.py, test_dependency_rules.py, test_determinism_contract.py, test_deterministic.py, test_deveco_426_protocol.py, test_deveco_427_openapi.py, test_deveco_428_sdk.py, test_deveco_429_ts_sdk.py, test_deveco_430_rust_sdk.py, test_deveco_431_go_sdk.py, test_deveco_432_c_abi.py, test_deveco_433_c_client.py, test_deveco_434_mojo.py, test_deveco_435_cli_ux.py, test_deveco_435_doctor_live.py, test_deveco_436_inspect.py, test_deveco_437_configgen.py, test_deveco_438_scaffold.py, test_deveco_439_plugins.py, test_deveco_440_backend_conformance.py, test_deveco_441_contract_conformance.py, test_deveco_442_gallery.py, test_deveco_443_cookbook.py, test_deveco_444_compat.py, test_deveco_447_systemd.py, test_deveco_448_windows.py, test_deveco_449_macos.py, test_deveco_450_release_gate.py, test_disagreement_validation_hardening.py, test_drift_validation_hardening.py, test_dusk_18_decide_provenance_summary.py, test_edge_affinity.py, test_edge_bench.py, test_edge_bootstrap.py, test_edge_cachetune.py, test_edge_chaos.py, test_edge_gate.py, test_edge_memory.py, test_edge_npu.py, test_edge_platform.py, test_edge_power.py, test_edge_quant.py, test_edge_recovery.py, test_edge_residency.py, test_edge_storage.py, test_edge_telemetry.py, test_edge_thermal.py, test_edge_watchdog.py, test_ensemble_101_api.py, test_ensemble_102_hard_voting.py, test_ensemble_103_soft_voting.py, test_ensemble_104_weighted_voting.py, test_ensemble_105_confidence_voting.py, test_ensemble_106_bma.py, test_ensemble_107_stacking.py, test_ensemble_108_blending.py, test_ensemble_109_moe.py, test_ensemble_110_diversity.py, test_ensemble_111_disagreement.py, test_ensemble_112_escalation.py, test_ensemble_113_consensus.py, test_ensemble_114_minority.py, test_ensemble_115_correlation.py, test_ensemble_116_reliability.py, test_ensemble_117_membership.py, test_ensemble_118_calibration.py, test_ensemble_119_provenance.py, test_ensemble_120_explanations.py, test_ensemble_121_caching.py, test_ensemble_122_batch.py, test_ensemble_123_adversarial.py, test_ensemble_124_benchmarks.py, test_ensemble_125_release.py, test_ensemble_weight_validation_hardening.py, test_entropy_validation_hardening.py, test_errors.py, test_escalation_validation_hardening.py, test_evlab_351_api.py, test_evlab_352_manifest.py, test_evlab_353_versioning.py, test_evlab_354_provenance.py, test_evlab_355_splits.py, test_evlab_356_stratified.py, test_evlab_357_crossval.py, test_evlab_358_bootstrap.py, test_evlab_359_significance.py, test_evlab_360_compare.py, test_evlab_361_calibration.py, test_evlab_362_selective.py, test_evlab_363_costaware.py, test_evlab_364_latency.py, test_evlab_365_energy.py, test_evlab_366_privacy.py, test_evlab_367_robustness.py, test_evlab_368_shift.py, test_evlab_369_fairness.py, test_evlab_370_history.py, test_evlab_371_artifacts.py, test_evlab_372_repro.py, test_evlab_373_gates.py, test_evlab_374_report.py, test_evlab_375_release.py, test_exploration_validation_hardening.py, test_fallback_explain.py, test_fallback_safe_default_hardening.py, test_foundation.py, test_fusion_validation_hardening.py, test_gauntlet_476_freeze.py, test_gauntlet_477_install.py, test_gauntlet_478_pymatrix.py, test_gauntlet_479_linux.py, test_gauntlet_480_windows.py, test_gauntlet_481_macos.py, test_gauntlet_482_arm64.py, test_gauntlet_483_depmin.py, test_gauntlet_484_deplat.py, test_gauntlet_485_migration.py, test_gauntlet_486_api_audit.py, test_gauntlet_487_racehunt.py, test_gauntlet_488_soak.py, test_gauntlet_489_fuzz.py, test_gauntlet_490_hostile.py, test_gauntlet_491_partition.py, test_gauntlet_492_exhaustion.py, test_gauntlet_493_leakscan.py, test_gauntlet_494_calibration_audit.py, test_gauntlet_495_repro.py, test_gauntlet_496_docsaudit.py, test_gauntlet_497_license.py, test_gauntlet_498_rcbuild.py, test_gauntlet_499_handoff.py, test_gauntlet_500_release.py, test_health_quarantine_recovery.py, test_health_snapshot.py, test_health_validation_hardening.py, test_hugrgate_npu_flm_backend.py, test_human_review_validation_hardening.py, test_import_cycles.py, test_judge_client.py, test_judge_timeout_hardening.py, test_ladder.py, test_ledger_latency_hardening.py, test_localrt_151_interface.py, test_localrt_152_llamacpp.py, test_localrt_153_ollama.py, test_localrt_154_onnx.py, test_localrt_155_transformers.py, test_localrt_156_vllm.py, test_localrt_157_mlx.py, test_localrt_158_openvino.py, test_localrt_159_tensorrt.py, test_localrt_160_gguf.py, test_localrt_161_metadata.py, test_localrt_162_probe.py, test_localrt_163_structured.py, test_localrt_164_grammar.py, test_localrt_165_jsonschema.py, test_localrt_166_nli_packs.py, test_localrt_167_embedding_packs.py, test_localrt_168_classifier_packs.py, test_localrt_169_warmup.py, test_localrt_170_residency.py, test_localrt_171_eviction.py, test_localrt_172_health_probes.py, test_localrt_173_conformance.py, test_localrt_174_bench_matrix.py, test_logging.py, test_logschema_coverage.py, test_loopbreak_validation_hardening.py, test_memory_access.py, test_memory_adversarial.py, test_memory_assisted_calibration.py, test_memory_assisted_routing.py, test_memory_backend_history.py, test_memory_benchmarks.py, test_memory_compaction.py, test_memory_conditioned.py, test_memory_contract_history.py, test_memory_counterfactuals.py, test_memory_decay.py, test_memory_domain_profiles.py, test_memory_frequency.py, test_memory_groundtruth.py, test_memory_history.py, test_memory_io.py, test_memory_outcomes.py, test_memory_policies.py, test_memory_query.py, test_memory_recall_pagination.py, test_memory_recency.py, test_memory_replay.py, test_memory_retention.py, test_memory_retention_describe.py, test_memory_retrieval.py, test_memory_similarity.py, test_ml_calibration.py, test_observability_alerts_slo.py, test_observability_dashboard.py, test_observability_domain_metrics.py, test_observability_explain_replay.py, test_observability_histograms.py, test_observability_load.py, test_observability_logschema.py, test_observability_metrics.py, test_observability_otel.py, test_observability_prometheus.py, test_observability_prometheus_circuit.py, test_observability_spans.py, test_observability_trace.py, test_package_boundaries.py, test_perf_276_profiling.py, test_perf_277_flame.py, test_perf_278_hotpaths.py, test_perf_279_allocprof.py, test_perf_280_zerocopy.py, test_perf_281_serde.py, test_perf_282_async_core.py, test_perf_283_async_api.py, test_perf_284_ladder_concurrent.py, test_perf_285_scheduler.py, test_perf_286_dynamic_batch.py, test_perf_287_priority.py, test_perf_288_deadline.py, test_perf_289_backpressure.py, test_perf_290_pool.py, test_perf_291_session_pool.py, test_perf_292_cache_tuning.py, test_perf_293_lockaudit.py, test_perf_294_multiproc.py, test_perf_295_supervision.py, test_perf_296_numa.py, test_perf_297_gpusched.py, test_perf_298_perfgate.py, test_perf_299_millionbench.py, test_policy_invariants.py, test_policy_validation_hardening.py, test_pool_validation_hardening.py, test_privacy_audit.py, test_privacy_bench_249.py, test_privacy_classification.py, test_privacy_crypto.py, test_privacy_deletion.py, test_privacy_dryrun.py, test_privacy_exfil.py, test_privacy_explain.py, test_privacy_flow.py, test_privacy_fortress_gate.py, test_privacy_fuzz.py, test_privacy_jurisdiction.py, test_privacy_keys.py, test_privacy_labels.py, test_privacy_localonly.py, test_privacy_minimize.py, test_privacy_payload.py, test_privacy_pii.py, test_privacy_provenance.py, test_privacy_redact.py, test_privacy_retention.py, test_privacy_sealed.py, test_privacy_secrets.py, test_privacy_tokens.py, test_privacy_trust.py, test_provenance_integrity.py, test_rag_bifrost.py, test_rag_config_validation_hardening.py, test_release_gate.py, test_repo_truth.py, test_resource_lifecycle.py, test_result_distribution_hardening.py, test_result_invariants.py, test_result_summarize.py, test_result_validation_hardening.py, test_rollback_validation_hardening.py, test_routing_051.py, test_routing_052.py, test_routing_053.py, test_routing_054.py, test_routing_055.py, test_routing_056.py, test_routing_057.py, test_routing_058.py, test_routing_059.py, test_routing_060.py, test_routing_061.py, test_routing_062.py, test_routing_063.py, test_routing_064.py, test_routing_065.py, test_routing_066.py, test_routing_067.py, test_routing_068.py, test_routing_069.py, test_routing_070.py, test_routing_071.py, test_routing_072.py, test_routing_073.py, test_routing_074.py, test_routing_latency_errors.py, test_runaway_validation_hardening.py, test_scheduler_validation_hardening.py, test_sec_401_threat_model.py, test_sec_402_attack_surface.py, test_sec_403_depscan.py, test_sec_404_supply_chain.py, test_sec_405_model_signing.py, test_sec_406_checksums.py, test_sec_407_plugins.py, test_sec_408_sandbox.py, test_sec_409_input_limits.py, test_sec_410_resource_guards.py, test_sec_411_serde_guards.py, test_sec_412_path_guards.py, test_sec_413_injection_corpus.py, test_sec_414_prompt_injection.py, test_sec_415_malicious_backend.py, test_sec_416_provenance_tamper.py, test_sec_417_cache_poisoning.py, test_sec_418_replay.py, test_sec_419_authz.py, test_sec_420_rate_limit.py, test_sec_421_secret_audit.py, test_sec_422_fuzzing.py, test_sec_423_secscan.py, test_sec_424_gauntlet.py, test_serde_d3_canonical_json.py, test_serialization_contracts.py, test_server_request_id_dusk_c15.py, test_service.py, test_slice_009_client_retry.py, test_spec_validation_hardening.py, test_state_trim.py, test_state_validation.py, test_static_analysis.py, test_supervision_escalation_payload_dusk.py, test_supervision_validation_hardening.py, test_taxonomy.py, test_telemetry_validation_hardening.py, test_thread_safety.py, test_threshold_validation_hardening.py, test_timeout_deadline_explain.py, test_timeout_validation_hardening.py, test_tviheimr_hg_t1_decision_server.py, test_tviheimr_hg_t2_model_backend.py, test_tviheimr_hg_t3_triage.py, test_tviheimr_hg_t4_reflex.py, test_tviheimr_hg_t5_salience.py, test_tviheimr_hg_t6_ledger.py, test_typecheck.py, test_workloads_v1.py

## Module table

| Module | LOC | Docstring | Internal imports |
|---|---|---|---|
| `hugrgate.__init__` | 53 | HugrGate — local-first, model-agnostic probabilistic decision runtime. | hugrgate |
| `hugrgate.abstain` | 111 | Abstention — typed "I don't know" results and review banding. Slice 15. | hugrgate |
| `hugrgate.adaptive.__init__` | 211 | Adaptive routing (Campaign VI) — learn which inference path fits each wo | hugrgate |
| `hugrgate.adaptive.bandit` | 278 | Contextual bandit adapter. Slice 130. | hugrgate |
| `hugrgate.adaptive.benchmark` | 192 | Adaptive routing benchmark. Slice 149. | hugrgate |
| `hugrgate.adaptive.coldstart` | 154 | Cold-start routing. Slice 140. | hugrgate |
| `hugrgate.adaptive.competence` | 215 | Backend competence profiles. Slice 137. | hugrgate |
| `hugrgate.adaptive.contract_competence` | 172 | Per-contract competence. Slice 139. | hugrgate |
| `hugrgate.adaptive.cost_quality` | 139 | Cost-quality objective. Slice 132. | hugrgate |
| `hugrgate.adaptive.counterfactual` | 178 | Counterfactual route evaluation. Slice 144. | hugrgate |
| `hugrgate.adaptive.delayed` | 171 | Delayed-label ingestion. Slice 128. | hugrgate |
| `hugrgate.adaptive.domain_competence` | 169 | Per-domain competence. Slice 138. | hugrgate |
| `hugrgate.adaptive.drift_detect` | 184 | Adaptive-route drift detection. Slice 148. | hugrgate |
| `hugrgate.adaptive.energy_quality` | 127 | Energy-quality objective. Slice 134. | hugrgate |
| `hugrgate.adaptive.explanations` | 189 | Adaptive-route explanations. Slice 147. | hugrgate |
| `hugrgate.adaptive.exploration` | 182 | Exploration controls. Slice 141. | hugrgate |
| `hugrgate.adaptive.feedback` | 165 | Outcome feedback API. Slice 127. | hugrgate |
| `hugrgate.adaptive.latency_quality` | 153 | Latency-quality objective. Slice 133. | hugrgate |
| `hugrgate.adaptive.multiobjective` | 137 | Multi-objective routing. Slice 136. | hugrgate |
| `hugrgate.adaptive.offline` | 149 | Offline policy learning. Slice 131. | hugrgate |
| `hugrgate.adaptive.privacy_objective` | 114 | Privacy-constrained objective. Slice 135. | hugrgate |
| `hugrgate.adaptive.rollback` | 150 | Router rollback. Slice 145. | hugrgate |
| `hugrgate.adaptive.router_features` | 192 | Router feature extraction. Slice 129. | hugrgate |
| `hugrgate.adaptive.safe_exploration` | 127 | Safe exploration. Slice 142. | hugrgate |
| `hugrgate.adaptive.shadow` | 136 | Router shadow mode. Slice 143. | hugrgate |
| `hugrgate.adaptive.telemetry` | 377 | Routing telemetry dataset. Slice 126. | hugrgate |
| `hugrgate.adaptive.versioning` | 175 | Adaptive policy versioning. Slice 146. | hugrgate |
| `hugrgate.agents.__init__` | 21 | HugrGate agent nervous system (Campaign XVI) — connective tissue | — |
| `hugrgate.agents.attention` | 223 | Agent Nervous System (Campaign XVI) — attention prioritization. | hugrgate |
| `hugrgate.agents.benchmark` | 163 | Agent Nervous System (Campaign XVI) — agent-system benchmark. | hugrgate |
| `hugrgate.agents.budgets` | 175 | Agent Nervous System (Campaign XVI) — decision budgets per agent. | hugrgate |
| `hugrgate.agents.bus` | 248 | Agent Nervous System (Campaign XVI) — the event bus. | hugrgate |
| `hugrgate.agents.contract` | 200 | Agent Nervous System (Campaign XVI) — the agent integration contract. | hugrgate |
| `hugrgate.agents.cost` | 181 | Agent Nervous System (Campaign XVI) — agent cost routing. | hugrgate |
| `hugrgate.agents.disagreement` | 168 | Agent Nervous System (Campaign XVI) — agent disagreement handling. | hugrgate |
| `hugrgate.agents.dispatch` | 184 | Agent Nervous System (Campaign XVI) — multi-agent dispatch. | hugrgate |
| `hugrgate.agents.escalation` | 185 | Agent Nervous System (Campaign XVI) — agent escalation policy. | hugrgate |
| `hugrgate.agents.fusion` | 140 | Agent Nervous System (Campaign XVI) — agent confidence fusion. | — |
| `hugrgate.agents.health` | 188 | Agent Nervous System (Campaign XVI) — agent health routing. | hugrgate |
| `hugrgate.agents.human_review` | 225 | Agent Nervous System (Campaign XVI) — human-review routing. | hugrgate |
| `hugrgate.agents.intent` | 160 | Agent Nervous System (Campaign XVI) — intent routing. | hugrgate |
| `hugrgate.agents.loopbreak` | 154 | Agent Nervous System (Campaign XVI) — agent loop-breaker. | hugrgate |
| `hugrgate.agents.memory_read` | 206 | Agent Nervous System (Campaign XVI) — memory-read gating. | hugrgate |
| `hugrgate.agents.memory_write` | 198 | Agent Nervous System (Campaign XVI) — memory-write gating. | hugrgate |
| `hugrgate.agents.notify` | 227 | Agent Nervous System (Campaign XVI) — notification gating. | hugrgate |
| `hugrgate.agents.privacy` | 106 | Agent Nervous System (Campaign XVI) — agent privacy routing. | hugrgate |
| `hugrgate.agents.provenance` | 199 | Agent Nervous System (Campaign XVI) — agent provenance graph. | — |
| `hugrgate.agents.registry` | 145 | Agent Nervous System (Campaign XVI) — agent capability registry. | hugrgate |
| `hugrgate.agents.release_gate` | 289 | Agent Nervous System (Campaign XVI) — release gate. | hugrgate |
| `hugrgate.agents.replay` | 178 | Agent Nervous System (Campaign XVI) — agent replay. | — |
| `hugrgate.agents.runaway` | 210 | Agent Nervous System (Campaign XVI) — runaway escalation guard. | hugrgate |
| `hugrgate.agents.simulator` | 232 | Agent Nervous System (Campaign XVI) — agent simulator. | hugrgate |
| `hugrgate.agents.tools` | 190 | Agent Nervous System (Campaign XVI) — tool routing. | hugrgate |
| `hugrgate.agents.triage` | 240 | Agent Nervous System (Campaign XVI) — event triage API. | hugrgate |
| `hugrgate.agents.types` | 130 | Agent Nervous System (Campaign XVI) — shared nervous-system types. | — |
| `hugrgate.allocprof` | 281 | Allocation profiling — tracemalloc integration for decisions. Slice 279. | hugrgate |
| `hugrgate.async_backend` | 229 | Public async API surface. Slice 283. | hugrgate |
| `hugrgate.asyncx` | 106 | True-async backend evaluation for the decide path. Slice 282. | hugrgate |
| `hugrgate.autotune.__init__` | 38 | Autonomous optimization for HugrGate. Campaign XIX, slices 451-475. | — |
| `hugrgate.autotune.adversarial` | 264 | Optimizer adversarial tests. Slice 473. | hugrgate |
| `hugrgate.autotune.benchmark` | 181 | Autotuning benchmark. Slice 474. | hugrgate |
| `hugrgate.autotune.constraints` | 208 | Constraint specification. Slice 453. | hugrgate |
| `hugrgate.autotune.controller` | 495 | Optimization controller. Slice 451. | hugrgate |
| `hugrgate.autotune.limits` | 164 | Optimizer safety limits. Slice 472. | hugrgate |
| `hugrgate.autotune.modes` | 287 | Optimization modes: offline, shadow, canary. Campaign XIX. | hugrgate |
| `hugrgate.autotune.objectives` | 254 | Objective specification. Slice 452. | hugrgate |
| `hugrgate.autotune.provenance` | 237 | Optimization provenance. Slice 470. | hugrgate |
| `hugrgate.autotune.release` | 291 | Autonomous Optimization release gate. Slice 475. | hugrgate |
| `hugrgate.autotune.repro` | 216 | Optimization reproducibility. Slice 471. | hugrgate |
| `hugrgate.autotune.rollback` | 175 | Rollback triggers. Slice 469. | hugrgate |
| `hugrgate.autotune.tuners.__init__` | 5 | Tuner subpackage. Campaign XIX, slices 454-465. | — |
| `hugrgate.autotune.tuners._base` | 108 | Shared tuner machinery. Slice 454. | hugrgate |
| `hugrgate.autotune.tuners.backends` | 116 | Backend-order tuner. Slice 459. | hugrgate |
| `hugrgate.autotune.tuners.batching` | 149 | Batch-size tuner. Slice 458. | hugrgate |
| `hugrgate.autotune.tuners.cache` | 157 | Cache-policy tuner. Slice 457. | hugrgate |
| `hugrgate.autotune.tuners.calibration_select` | 95 | Calibration selector tuner. Slice 461. | hugrgate |
| `hugrgate.autotune.tuners.cost` | 137 | Cost-aware tuner. Slice 464. | hugrgate |
| `hugrgate.autotune.tuners.energy` | 146 | Energy-aware tuner. Slice 463. | hugrgate |
| `hugrgate.autotune.tuners.gates` | 226 | Confidence-gate tuner. Slice 455. | hugrgate |
| `hugrgate.autotune.tuners.hardware` | 147 | Hardware-aware tuner. Slice 462. | hugrgate |
| `hugrgate.autotune.tuners.latency` | 163 | Latency-budget tuner. Slice 456. | hugrgate |
| `hugrgate.autotune.tuners.privacy` | 162 | Privacy-constrained tuner. Slice 465. | hugrgate |
| `hugrgate.autotune.tuners.thresholds` | 172 | Threshold tuner. Slice 454. | hugrgate |
| `hugrgate.autotune.tuners.weights` | 159 | Ensemble-weight tuner. Slice 460. | hugrgate |
| `hugrgate.backend` | 151 | Backend interface + registry. Slice 6. | hugrgate |
| `hugrgate.backends.boosting` | 69 | Gradient boosting backend. Slice 24. | hugrgate |
| `hugrgate.backends.embedding` | 260 | Embedding backend — prototype classifier. Slice 33. | hugrgate |
| `hugrgate.backends.forest` | 74 | Random forest backend. Slice 23. | hugrgate |
| `hugrgate.backends.llm` | 276 | Local LLM backend — constrained decoding. Slice 35; slice 152 rewire. | hugrgate |
| `hugrgate.backends.logreg` | 317 | Logistic regression backend. Slice 22. | hugrgate |
| `hugrgate.backends.nli` | 153 | NLI backend — statement entailment as a binary decision. Slice 34. | hugrgate |
| `hugrgate.backends.rules` | 381 | Rule backend — predicates, decision tables, confidence distributions. | hugrgate |
| `hugrgate.backpressure` | 215 | Local backpressure engine — admission control for hot paths. Slice 289. | hugrgate |
| `hugrgate.bench` | 345 | Benchmark harness — datasets → backends → metrics. Slice 45. | hugrgate |
| `hugrgate.bench_report` | 146 | Benchmark report — markdown rendering of benchmark JSON. Slice 47. | — |
| `hugrgate.cache` | 333 | Decision cache — request-hash keyed result memoization. Slice 38; | hugrgate |
| `hugrgate.calibration.__init__` | 106 | Probability calibration package. Slices 26-29. | hugrgate |
| `hugrgate.calibration._base` | 121 | Calibration base classes (private). | hugrgate |
| `hugrgate.calibration.adversarial` | 170 | Calibration adversarial tests. Slice 098. | hugrgate |
| `hugrgate.calibration.aleatoric` | 133 | Aleatoric uncertainty adapters. Slice 096. | hugrgate |
| `hugrgate.calibration.autoselect` | 247 | Calibration auto-selection. Slice 092, hardened in slice 461. | hugrgate |
| `hugrgate.calibration.bayes` | 181 | Bayesian calibration research adapter. Slice 081. | hugrgate |
| `hugrgate.calibration.bench` | 157 | Calibration benchmark suite. Slice 099. | hugrgate |
| `hugrgate.calibration.conformal` | 156 | Split-conformal classification. Slice 082. | hugrgate |
| `hugrgate.calibration.conformal_regression` | 143 | Split-conformal regression. Slice 083. | hugrgate |
| `hugrgate.calibration.coverage` | 168 | Coverage guarantees tooling. Slice 085. | hugrgate |
| `hugrgate.calibration.decomposition` | 113 | Uncertainty decomposition. Slice 094. | hugrgate |
| `hugrgate.calibration.drift` | 182 | Calibration under drift. Slice 088. | hugrgate |
| `hugrgate.calibration.ensemble` | 134 | Calibration ensemble. Slice 093. | hugrgate |
| `hugrgate.calibration.epistemic` | 138 | Epistemic uncertainty adapters. Slice 095. | hugrgate |
| `hugrgate.calibration.group` | 157 | Group calibration. Slice 078. | hugrgate |
| `hugrgate.calibration.imbalance` | 178 | Calibration under class imbalance. Slice 089. | hugrgate |
| `hugrgate.calibration.isotonic` | 112 | Isotonic regression via the Pool Adjacent Violators (PAV) algorithm. | hugrgate |
| `hugrgate.calibration.metrics` | 149 | Calibration metrics. Slice 28. | hugrgate |
| `hugrgate.calibration.online` | 179 | Online (incremental) calibration. Slice 079. | hugrgate |
| `hugrgate.calibration.perclass` | 233 | Per-class calibration. Slice 077. | hugrgate |
| `hugrgate.calibration.pipeline` | 245 | Calibration pipeline (architecture v2). Slice 076. | hugrgate |
| `hugrgate.calibration.platt` | 131 | Platt scaling. Slice 26. | hugrgate |
| `hugrgate.calibration.profiles` | 277 | Calibration profiles. Slice 29. | hugrgate |
| `hugrgate.calibration.registry` | 172 | Calibration registry (rich catalog). Slice 091. | hugrgate |
| `hugrgate.calibration.risk_coverage` | 147 | Risk-coverage curves. Slice 087. | hugrgate |
| `hugrgate.calibration.selective` | 125 | Selective prediction curves. Slice 086. | hugrgate |
| `hugrgate.calibration.sets` | 188 | Prediction sets. Slice 084. | hugrgate |
| `hugrgate.calibration.shift` | 165 | Calibration under distribution shift. Slice 090. | hugrgate |
| `hugrgate.calibration.temperature` | 137 | Temperature scaling. Slice 27. | hugrgate |
| `hugrgate.calibration.viz` | 171 | Calibration visualization data. Slice 097. | hugrgate |
| `hugrgate.calibration.window` | 160 | Sliding-window calibration. Slice 080. | hugrgate |
| `hugrgate.chaos.__init__` | 172 | Reliability & chaos engineering. Campaign XI (slices 251-275). | hugrgate |
| `hugrgate.chaos.backend_faults` | 311 | Backend fault injection — crash, hang, latency, error-rate, and | hugrgate |
| `hugrgate.chaos.bulkhead` | 126 | Bulkheads: per-backend concurrency caps (slice 269). | hugrgate |
| `hugrgate.chaos.cache_faults` | 77 | Cache corruption simulation. Slice 258. | hugrgate |
| `hugrgate.chaos.clock` | 142 | Clock-skew simulation and audit. Slice 265. | hugrgate |
| `hugrgate.chaos.crash` | 192 | Crash-only restart: kill -9 the worker, recover from the journal (slice  | hugrgate |
| `hugrgate.chaos.degradation` | 272 | Degradation plans: ordered playbooks for failure modes (slice 270). | hugrgate |
| `hugrgate.chaos.experiments` | 499 | Ready-made chaos experiments. Slices 266-267. | hugrgate |
| `hugrgate.chaos.filesystem` | 81 | Filesystem fault simulation. Slices 259-260. | — |
| `hugrgate.chaos.framework` | 314 | Chaos experiment framework. Slice 251. | hugrgate |
| `hugrgate.chaos.model_faults` | 159 | Corrupt-model simulation. Slice 257. | hugrgate |
| `hugrgate.chaos.network` | 205 | Network fault simulation. Slices 263-264. | hugrgate |
| `hugrgate.chaos.recovery` | 224 | Recovery verification: post-fault probes (slice 271). | hugrgate |
| `hugrgate.chaos.resources` | 272 | Resource-pressure simulation and guards. Slices 261-262. | hugrgate |
| `hugrgate.chaos.retry` | 150 | Retry budgets: bounded retries for recoverable failures (slice 268). | hugrgate |
| `hugrgate.chaos.scorecard` | 273 | Reliability scorecard: one graded view over experiment reports (slice 27 | hugrgate |
| `hugrgate.chaos.soak` | 195 | Long soak: sustained load + scheduled faults + invariants (slice 273). | hugrgate |
| `hugrgate.circuit` | 203 | Circuit breaker — per-backend failure containment. Slice 18. | hugrgate |
| `hugrgate.claimtest` | 213 | ClaimTest — put a claim of "unsafe" through the four questions. | hugrgate |
| `hugrgate.cli` | 815 | HugrGate command-line interface. Slice 44. | hugrgate |
| `hugrgate.client` | 310 | HugrGate Python SDK — client for the HTTP service. Slice 43. | hugrgate |
| `hugrgate.cluster.__init__` | 222 | Cluster package for distributed HugrGate. Campaign IX (slices 201-225). | hugrgate |
| `hugrgate.cluster.auth` | 155 | Mutual authentication for cluster RPC. Slice 208. | hugrgate |
| `hugrgate.cluster.backpressure` | 103 | Backpressure protocol. Slice 218. | hugrgate |
| `hugrgate.cluster.bench` | 304 | Cluster benchmark suite. Slice 224. | hugrgate |
| `hugrgate.cluster.bench_support` | 142 | Loopback cluster harness for benchmarks (and chaos rehearsals). | hugrgate |
| `hugrgate.cluster.capabilities` | 168 | Node capability advertisement. Slice 203. | hugrgate |
| `hugrgate.cluster.chaos` | 138 | Distributed chaos tests. Slice 223. | hugrgate |
| `hugrgate.cluster.discovery` | 175 | Node discovery — finding peers. Slice 204. | hugrgate |
| `hugrgate.cluster.distributed_batch` | 211 | Distributed batching. Slice 217. | hugrgate |
| `hugrgate.cluster.identity` | 123 | Node identity — stable, unforgeable node ids. Slice 202. | hugrgate |
| `hugrgate.cluster.lan` | 286 | LAN discovery adapter — UDP multicast HELLOs. Slice 206. | hugrgate |
| `hugrgate.cluster.node` | 692 | ClusterNode — one HugrGate node in a cluster. Slice 207 (grows). | hugrgate |
| `hugrgate.cluster.node_cost` | 70 | Node cost scoring. Slice 215. | hugrgate |
| `hugrgate.cluster.node_health` | 144 | Node health scoring. Slice 213. | hugrgate |
| `hugrgate.cluster.node_latency` | 133 | Node latency scoring. Slice 214. | hugrgate |
| `hugrgate.cluster.partition` | 98 | Network partition handling. Slice 219. | hugrgate |
| `hugrgate.cluster.policy_sync` | 189 | Policy propagation across the cluster. Slice 210. | hugrgate |
| `hugrgate.cluster.privacy_boundary` | 96 | Privacy boundary enforcement. Slice 211. | hugrgate |
| `hugrgate.cluster.protocol` | 196 | Gjallarbrú node wire protocol. Slice 201. | hugrgate |
| `hugrgate.cluster.provenance_dist` | 139 | Distributed provenance. Slice 221. | hugrgate |
| `hugrgate.cluster.recovery` | 103 | Offline peer recovery. Slice 220. | hugrgate |
| `hugrgate.cluster.release_gate` | 244 | Distributed release gate. Slice 225 (Campaign IX capstone). | hugrgate |
| `hugrgate.cluster.routes` | 99 | Cluster HTTP routes — ``/cluster/*``. Slice 207. | hugrgate |
| `hugrgate.cluster.routing` | 255 | Distributed ladder routing. Slice 212. | hugrgate |
| `hugrgate.cluster.rpc` | 483 | Remote decision RPC. Slice 207. | hugrgate |
| `hugrgate.cluster.static_config` | 182 | Static peer configuration. Slice 205. | hugrgate |
| `hugrgate.cluster.trace` | 247 | Trace correlation. Slice 222. | hugrgate |
| `hugrgate.cluster.transport` | 235 | Encrypted transport for cluster RPC. Slice 209. | hugrgate |
| `hugrgate.cluster.work_stealing` | 127 | Work stealing. Slice 216. | hugrgate |
| `hugrgate.compat` | 94 | Developer-facing compatibility helpers. Gjallarbrú slice 444. | hugrgate |
| `hugrgate.configgen` | 267 | Configuration generator. Slice 437. | hugrgate |
| `hugrgate.conformance` | 228 | Backend conformance kit. Slice 440. | hugrgate |
| `hugrgate.contracts.__init__` | 81 | Decision contracts — versioned, self-describing decision specifications. | hugrgate |
| `hugrgate.contracts.composite` | 188 | Structured composite decisions. Gjallarbrú slice 030. | hugrgate |
| `hugrgate.contracts.composition` | 167 | Contract composition — combining contracts. Gjallarbrú slice 045. | hugrgate |
| `hugrgate.contracts.conditional` | 269 | Conditional decision fields. Gjallarbrú slice 031. | hugrgate |
| `hugrgate.contracts.conformance` | 333 | Contract conformance kit — behavioral checks for templates. | hugrgate |
| `hugrgate.contracts.context` | 275 | Context schemas — typed contracts for decision context. | hugrgate |
| `hugrgate.contracts.cost` | 257 | Cost-sensitive decisions — when mistakes have different prices. | hugrgate |
| `hugrgate.contracts.crossfield` | 289 | Cross-field constraints — invariants over whole decisions. | hugrgate |
| `hugrgate.contracts.deadlines` | 209 | Decision deadlines — temporal bounds on decisions. Gjallarbrú slice 040. | hugrgate |
| `hugrgate.contracts.distributions` | 335 | Distribution constraints — what a healthy distribution looks like. | hugrgate |
| `hugrgate.contracts.explanations` | 228 | Output explanation contracts — decisions must show their work. | hugrgate |
| `hugrgate.contracts.features` | 289 | Input feature contracts — what the model may assume. | hugrgate |
| `hugrgate.contracts.fuzz` | 340 | Contract fuzzing — seeded random contracts, invariant checking. | hugrgate |
| `hugrgate.contracts.hierarchy` | 371 | Hierarchical labels — label forests with ancestor semantics. | hugrgate |
| `hugrgate.contracts.inheritance` | 377 | Contract inheritance — derive, specialize, and check compatibility. | hugrgate |
| `hugrgate.contracts.lint` | 346 | Contract linting — static checks with severities. | hugrgate |
| `hugrgate.contracts.migration` | 239 | Contract migration engine — v1 DecisionSpec ↔ v2 contracts. | hugrgate |
| `hugrgate.contracts.multilabel` | 270 | Multilabel cardinality constraints — how many, which, with what. | hugrgate |
| `hugrgate.contracts.negotiation` | 212 | Contract version negotiation. Gjallarbrú slice 027. | hugrgate |
| `hugrgate.contracts.nested` | 196 | Nested categorical contracts — decision trees. Gjallarbrú slice 028. | hugrgate |
| `hugrgate.contracts.ordinal` | 195 | Rich ordinal semantics — ordinals you can measure. Gjallarbrú slice 033. | hugrgate |
| `hugrgate.contracts.risk` | 242 | Risk matrices — deciding under risk aversion. Gjallarbrú slice 039. | hugrgate |
| `hugrgate.contracts.schema` | 242 | Decision contract schema v2. Gjallarbrú slice 026. | hugrgate |
| `hugrgate.contracts.templates` | 331 | Contract templates — reusable parameterized contracts. | hugrgate |
| `hugrgate.contracts.uncertainty` | 233 | Numeric uncertainty intervals. Gjallarbrú slice 034. | hugrgate |
| `hugrgate.contracts.utility` | 274 | Utility matrices — decisions as gains, not just losses. | hugrgate |
| `hugrgate.core` | 378 | HugrGate core runtime — decide(). Slice 8. | hugrgate |
| `hugrgate.corpus` | 249 | SafetyCorpus — the house writings on "safe", shipped as package data. | — |
| `hugrgate.daemon` | 502 | HugrGate service daemon — long-running process mode. Slice 42. | hugrgate |
| `hugrgate.decision_server` | 535 | HugrGate decision server — Tviheimr readiness slice HG-T1. | hugrgate |
| `hugrgate.drift` | 282 | Calibration drift detection — PSI over prediction distributions. Slice 4 | — |
| `hugrgate.edge.__init__` | 269 | Edge Intelligence runtime — Campaign VIII (slices 176-200). | hugrgate |
| `hugrgate.edge.affinity` | 232 | CPU affinity controls for edge inference. Slice 179. | hugrgate |
| `hugrgate.edge.bench` | 458 | Edge benchmark harness and platform suites. Slices 196-198. | hugrgate |
| `hugrgate.edge.bootstrap` | 294 | Offline-first bootstrap for edge deployment. Slice 192. | hugrgate |
| `hugrgate.edge.cachetune` | 157 | Edge-tuned decision cache sizing. Slice 190. | hugrgate |
| `hugrgate.edge.chaos` | 304 | Edge failure testing — deterministic fault injection. Slice 199; | hugrgate |
| `hugrgate.edge.gate` | 258 | Edge Intelligence release gate. Slice 200. | hugrgate |
| `hugrgate.edge.memory` | 210 | Low-RAM operating modes for edge deployment. Slice 178. | hugrgate |
| `hugrgate.edge.npu` | 507 | NPU capability abstraction and vendor adapter boundaries. | hugrgate |
| `hugrgate.edge.platform` | 472 | Edge platform detection, ARM64 audit, and Raspberry Pi baselines. | — |
| `hugrgate.edge.power` | 152 | Power-budget routing for edge deployment. Slice 181. | hugrgate |
| `hugrgate.edge.quant` | 577 | Quantized-model profiles and simulated quantization paths. Slices 182-18 | hugrgate |
| `hugrgate.edge.recovery` | 212 | Intermittent-power recovery via checkpoint journal. Slice 193. | hugrgate |
| `hugrgate.edge.residency` | 199 | Edge model residency management. Slice 189. | hugrgate |
| `hugrgate.edge.routing` | 146 | Edge-aware backend routing. Slices 180-181. | hugrgate |
| `hugrgate.edge.storage` | 305 | Flash-wear-aware storage for edge devices. Slice 191. | hugrgate |
| `hugrgate.edge.telemetry` | 174 | Edge telemetry lite — bounded, privacy-safe metrics. Slice 195. | hugrgate |
| `hugrgate.edge.thermal` | 182 | Thermal sensing and thermal-aware derating. Slice 180. | — |
| `hugrgate.edge.watchdog` | 164 | Edge watchdog — heartbeat supervision for the edge runtime. Slice 194. | hugrgate |
| `hugrgate.ensemble.__init__` | 231 | Ensemble intelligence — one decision from many backends. Slices 101-125. | hugrgate |
| `hugrgate.ensemble.adversarial` | 230 | Ensemble adversarial tests — kick the council and see. Slice 123. | hugrgate |
| `hugrgate.ensemble.api` | 269 | Ensemble API — one decision from many backends. Slice 101. | hugrgate |
| `hugrgate.ensemble.averaging` | 193 | Bayesian model averaging adapter. Slice 106. | hugrgate |
| `hugrgate.ensemble.base` | 354 | Ensemble foundations — shared vote plumbing. Slice 101. | hugrgate |
| `hugrgate.ensemble.batch` | 165 | Ensemble batch mode — one council session, many rulings. Slice 122. | hugrgate |
| `hugrgate.ensemble.benchmarks` | 209 | Ensemble benchmarks — measured, not promised. Slice 125 needs these | hugrgate |
| `hugrgate.ensemble.blending` | 222 | Blending engine — convex member weights from holdout data. Slice 108. | hugrgate |
| `hugrgate.ensemble.cache` | 166 | Ensemble cache — don't re-ask the council. Slice 121. | hugrgate |
| `hugrgate.ensemble.calibration` | 213 | Ensemble calibration — honest probabilities out. Slice 118. | hugrgate |
| `hugrgate.ensemble.consensus` | 135 | Consensus thresholds — supermajority gates. Slice 113. | hugrgate |
| `hugrgate.ensemble.correlation` | 138 | Correlated-error detection — finding members that fail as one. Slice 115 | hugrgate |
| `hugrgate.ensemble.disagreement` | 296 | Disagreement detection, escalation, and minority reports. Slices 111-112 | hugrgate |
| `hugrgate.ensemble.diversity` | 181 | Diversity metrics — measuring *useful* disagreement. Slice 110. | hugrgate |
| `hugrgate.ensemble.explanations` | 167 | Ensemble explanations — the council's reasoning in plain words. Slice 12 | hugrgate |
| `hugrgate.ensemble.membership` | 182 | Dynamic ensemble membership — earn your seat. Slice 117. | hugrgate |
| `hugrgate.ensemble.moe` | 250 | Mixture-of-experts router — route by input region. Slice 109. | hugrgate |
| `hugrgate.ensemble.provenance` | 88 | Ensemble provenance — every council ruling on the record. Slice 119. | hugrgate |
| `hugrgate.ensemble.release` | 263 | Ensemble release gate — the council earns its deployment. Slice 125. | hugrgate |
| `hugrgate.ensemble.reliability` | 137 | Backend reliability weighting — trust, but verify. Slice 116. | hugrgate |
| `hugrgate.ensemble.stacking` | 259 | Stacking engine — a meta-learner over member predictions. Slice 107. | hugrgate |
| `hugrgate.ensemble.voting` | 257 | Voting combiners — many ballots, one decision. Slices 101-105. | hugrgate |
| `hugrgate.errors` | 953 | Error taxonomy for HugrGate. Slice 10; hardened in slice 007. | — |
| `hugrgate.evlab.__init__` | 276 | Evaluation Laboratory — Gjallarbrú Campaign XV (slices 351-375). | hugrgate |
| `hugrgate.evlab.api` | 485 | Evaluation API v2 — experiments, runs, and run records. Slice 351. | hugrgate |
| `hugrgate.evlab.artifacts` | 249 | Artifact bundles — portable evaluation packages. Slice 371. | hugrgate |
| `hugrgate.evlab.bootstrap` | 305 | Bootstrap confidence intervals for evaluation metrics. Slice 358. | hugrgate |
| `hugrgate.evlab.calibration` | 429 | Calibration-method comparisons — which calibrator helps, where. Slice 36 | hugrgate |
| `hugrgate.evlab.compare` | 248 | Paired backend comparisons — A vs B on identical items. Slice 360. | hugrgate |
| `hugrgate.evlab.costaware` | 247 | Cost-aware evaluation — decision quality per unit spend. Slice 363. | hugrgate |
| `hugrgate.evlab.crossval` | 201 | Cross-validation harness — k-fold evaluation over backends. Slice 357. | hugrgate |
| `hugrgate.evlab.dataset` | 795 | Dataset manifests, versioning, and provenance. Slices 352-354. | hugrgate |
| `hugrgate.evlab.energy` | 233 | Energy-aware evaluation — decision quality per joule. Slice 365. | hugrgate |
| `hugrgate.evlab.fairness` | 234 | Fairness hooks — disparity measurement across groups. Slice 369. | hugrgate |
| `hugrgate.evlab.gates` | 211 | CI quality gates — declarative pass/fail over results. Slice 373. | hugrgate |
| `hugrgate.evlab.history` | 307 | Regression history — run records over time. Slice 370. | hugrgate |
| `hugrgate.evlab.latency` | 182 | Latency-aware evaluation — quality under time pressure. Slice 364. | hugrgate |
| `hugrgate.evlab.privacy` | 281 | Privacy-aware evaluation — the utility cost of privacy. Slice 366. | hugrgate |
| `hugrgate.evlab.release` | 219 | Release gate — the lab's final verdict. Slice 375. | hugrgate |
| `hugrgate.evlab.report` | 288 | Public report generator — the lab's story in Markdown. Slice 374. | hugrgate |
| `hugrgate.evlab.repro` | 225 | Reproducibility manifests — replay recipes. Slice 372. | hugrgate |
| `hugrgate.evlab.robustness` | 266 | Robustness evaluation — quality under perturbation. Slice 367. | hugrgate |
| `hugrgate.evlab.selective` | 333 | Selective-risk evaluation — risk-coverage curves per backend. Slice 362. | hugrgate |
| `hugrgate.evlab.shift` | 274 | Shift evaluation — quality under distribution shift. Slice 368. | hugrgate |
| `hugrgate.evlab.significance` | 281 | Significance testing for paired evaluation outcomes. Slice 359. | hugrgate |
| `hugrgate.evlab.splits` | 241 | Dataset split tooling — train/val/test, stratified, k-fold. Slice 355. | hugrgate |
| `hugrgate.evlab.stratified` | 242 | Stratified evaluation — per-stratum metrics + aggregates. Slice 356. | hugrgate |
| `hugrgate.fallback` | 205 | Fallback engine — ordered failover across backends. Slice 14. | hugrgate |
| `hugrgate.features` | 291 | Feature preprocessing contract. Slice 21. | hugrgate |
| `hugrgate.flame` | 268 | Flamegraphs from decision profiles. Slice 277. | hugrgate |
| `hugrgate.flm_backend` | 170 | FastFlowLM (NPU) judgment engine — HugrGate NPU Phase 2. | hugrgate |
| `hugrgate.gauntlet.__init__` | 12 | Campaign XX gauntlet utilities — HugrGate 1.0 release hardening. | — |
| `hugrgate.gauntlet.api_audit` | 233 | API compatibility audit for the 1.0 release (slice 486). | — |
| `hugrgate.gauntlet.calibration_audit` | 141 | Calibration truth audit (slice 494). | hugrgate |
| `hugrgate.gauntlet.deps` | 286 | Dependency matrices for the 1.0 release (slices 483-484). | — |
| `hugrgate.gauntlet.exhaustion` | 93 | Resource exhaustion gauntlet (slice 492). | hugrgate |
| `hugrgate.gauntlet.freeze` | 201 | Feature-freeze enforcement for the HugrGate 1.0 release (slice 476). | — |
| `hugrgate.gauntlet.fuzz` | 194 | Public-interface fuzzer (slice 489). | hugrgate |
| `hugrgate.gauntlet.hostile` | 141 | Hostile backend doubles for the backend gauntlet (slice 490). | hugrgate |
| `hugrgate.gauntlet.leakscan` | 160 | Privacy leak gauntlet (slice 493). | hugrgate |
| `hugrgate.gauntlet.license_audit` | 229 | License/provenance audit (slice 497). | — |
| `hugrgate.gauntlet.partition` | 138 | Network partition gauntlet (slice 491). | hugrgate |
| `hugrgate.gauntlet.platforms` | 410 | Platform/architecture matrix for the 1.0 release (slices 479-482). | — |
| `hugrgate.gauntlet.pymatrix` | 127 | Python-version matrix validation for the 1.0 release (slice 478). | — |
| `hugrgate.gauntlet.racehunt` | 208 | Concurrency race hunt harness (slice 487). | hugrgate |
| `hugrgate.gauntlet.repro` | 161 | Benchmark reproducibility audit (slice 495). | hugrgate |
| `hugrgate.gauntlet.soak` | 151 | Long-duration soak with memory-growth detection (slice 488). | hugrgate |
| `hugrgate.gauntlet.store_migrate` | 202 | Upgrade/migration gauntlet for on-disk state (slice 485). | hugrgate |
| `hugrgate.gpusched` | 266 | GPU scheduling boundary — discovery, parsing, device assignment. | hugrgate |
| `hugrgate.health` | 210 | Backend health scoring — latency, errors, quarantine. Slice 17. | hugrgate |
| `hugrgate.hotpaths` | 169 | Hot-path inventory — ranked cost centers across profiled runs. Slice 278 | hugrgate |
| `hugrgate.inspect` | 237 | Interactive inspector REPL. Slice 436. | hugrgate |
| `hugrgate.judge_client` | 214 | Reference client for the decision-server ``/judge`` endpoint. | — |
| `hugrgate.judgment_ledger` | 141 | Judgment provenance ledger - Tviheimr readiness slice HG-T6. | — |
| `hugrgate.ladder` | 520 | Intelligence ladder — ordered backend cascade. Slices 31-32. | hugrgate |
| `hugrgate.loaders` | 53 | Shared file loaders for the CLI and the inspector. | hugrgate |
| `hugrgate.lockaudit` | 262 | Lock contention audit — instrumented locks and static lock-site audit. | hugrgate |
| `hugrgate.log` | 101 | Structured logging for HugrGate (slice 009). | — |
| `hugrgate.memory.__init__` | 193 | Decision memory — episodic recall for the HugrGate runtime. | hugrgate |
| `hugrgate.memory.access` | 212 | Memory privacy controls. Slice 315. | hugrgate |
| `hugrgate.memory.adversarial` | 200 | Memory adversarial tests. Slice 323. | hugrgate |
| `hugrgate.memory.assisted_calibration` | 250 | Memory-assisted calibration. Slice 322. | hugrgate |
| `hugrgate.memory.assisted_routing` | 98 | Memory-assisted routing. Slice 321. | hugrgate |
| `hugrgate.memory.backend_history` | 120 | Backend history features. Slice 312. | hugrgate |
| `hugrgate.memory.benchmarks` | 265 | Memory benchmark suite. Slice 324. | hugrgate |
| `hugrgate.memory.compaction` | 145 | Memory compaction. Slice 317. | hugrgate |
| `hugrgate.memory.conditioned` | 70 | Outcome-conditioned retrieval. Slice 311. | hugrgate |
| `hugrgate.memory.contract_history` | 148 | Contract history features. Slice 313. | hugrgate |
| `hugrgate.memory.counterfactuals` | 207 | Historical counterfactuals. Slice 320. | hugrgate |
| `hugrgate.memory.decay` | 97 | Time-decay weighting. Slice 308. | — |
| `hugrgate.memory.domain_profiles` | 131 | Domain history profiles. Slice 314. | hugrgate |
| `hugrgate.memory.frequency` | 155 | Frequency features. Slice 310. | hugrgate |
| `hugrgate.memory.groundtruth` | 102 | Ground-truth attachment. Slice 304. | hugrgate |
| `hugrgate.memory.history` | 452 | Decision history API. Slice 301. | hugrgate |
| `hugrgate.memory.io` | 213 | Memory export/import. Slice 318. | hugrgate |
| `hugrgate.memory.outcomes` | 92 | Outcome attachment. Slice 303. | — |
| `hugrgate.memory.policies` | 165 | Contextual memory policies. Slice 307. | hugrgate |
| `hugrgate.memory.query` | 262 | Queryable provenance store. Slice 302. | hugrgate |
| `hugrgate.memory.recency` | 126 | Recency features. Slice 309. | hugrgate |
| `hugrgate.memory.replay` | 141 | Memory replay. Slice 319. | hugrgate |
| `hugrgate.memory.retention` | 226 | Memory retention controls. Slice 316. | hugrgate |
| `hugrgate.memory.retrieval` | 150 | Decision retrieval. Slice 306. | hugrgate |
| `hugrgate.memory.similarity` | 172 | Historical similarity search. Slice 305. | hugrgate |
| `hugrgate.memory.types` | 92 | Shared structural types for the memory package. Slice 307. | hugrgate |
| `hugrgate.millionbench` | 162 | Million-decision benchmark — sustained decision throughput. Slice 299. | hugrgate |
| `hugrgate.model_backend` | 240 | Small-fast-model judgment backend — Tviheimr readiness slice HG-T2. | hugrgate |
| `hugrgate.models` | 162 | Model manifests and a disk-backed versioned model store. Slice 25. | hugrgate |
| `hugrgate.multiproc` | 256 | Multiprocess execution mode — process pools for CPU-bound fan-out. | hugrgate |
| `hugrgate.negotiate` | 96 | Backend capability negotiation. Slice 36. | hugrgate |
| `hugrgate.numa` | 247 | NUMA awareness boundary — topology detection and thread pinning. | hugrgate |
| `hugrgate.observability.__init__` | 22 | HugrGate observability (Campaign XIV) — make every important decision | — |
| `hugrgate.observability.abstention` | 99 | Abstention metrics. Slice 338. | hugrgate |
| `hugrgate.observability.alerts` | 224 | Drift alerts. Slice 343. | hugrgate |
| `hugrgate.observability.confidence` | 110 | Confidence histograms for decision observability. Slice 337. | hugrgate |
| `hugrgate.observability.cost` | 117 | Cost metrics. Slice 340. | hugrgate |
| `hugrgate.observability.dashboard` | 158 | Health dashboard data. Slice 335. | hugrgate |
| `hugrgate.observability.energy` | 174 | Energy metrics interface. Slice 341. | hugrgate |
| `hugrgate.observability.escalation` | 113 | Escalation metrics. Slice 339. | hugrgate |
| `hugrgate.observability.explain` | 193 | Decision explanation report. Slice 346. | hugrgate |
| `hugrgate.observability.histograms` | 89 | Latency histograms for decision observability. Slice 336. | hugrgate |
| `hugrgate.observability.load` | 171 | Observability load tests. Slice 348. | hugrgate |
| `hugrgate.observability.logschema` | 220 | Structured log schema for observability events. Slice 333. | hugrgate |
| `hugrgate.observability.metrics` | 372 | Metric primitives for HugrGate observability. Slice 326. | hugrgate |
| `hugrgate.observability.otel` | 282 | OpenTelemetry interop for HugrGate traces. Slice 327. | hugrgate |
| `hugrgate.observability.privacy_metrics` | 119 | Privacy-event metrics. Slice 342. | hugrgate |
| `hugrgate.observability.prometheus` | 225 | Prometheus text exposition for the metric registry. Slice 334. | hugrgate |
| `hugrgate.observability.replay` | 114 | Trace replay viewer data. Slice 347. | hugrgate |
| `hugrgate.observability.slo` | 98 | SLO definitions. Slice 344. | hugrgate |
| `hugrgate.observability.slo_eval` | 136 | SLO evaluator. Slice 345. | hugrgate |
| `hugrgate.observability.spans_backend` | 89 | Backend trace spans. Slice 330. | hugrgate |
| `hugrgate.observability.spans_calibration` | 200 | Calibration trace spans. Slice 332. | hugrgate |
| `hugrgate.observability.spans_decision` | 109 | Decision trace spans. Slice 329. | hugrgate |
| `hugrgate.observability.spans_routing` | 93 | Routing trace spans. Slice 331. | hugrgate |
| `hugrgate.observability.trace` | 447 | Distributed trace model for HugrGate. Slice 328. | hugrgate |
| `hugrgate.perfgate` | 280 | Performance regression gates — measure, compare, fail loudly. | hugrgate |
| `hugrgate.plugins` | 221 | Backend plugin SDK. Slice 439. | hugrgate |
| `hugrgate.policy` | 121 | DecisionPolicy — application-controlled thresholds. Slice 5. | hugrgate |
| `hugrgate.pool` | 314 | Connection pooling — generic resource pool + shared HTTP pool. Slice 290 | hugrgate |
| `hugrgate.privacy` | 416 | Privacy enforcement — system-level guardrails. Slice 40. | hugrgate |
| `hugrgate.privacy_audit` | 151 | Policy violation audit log. Slice 244. | hugrgate |
| `hugrgate.privacy_crypto` | 272 | Authenticated encryption (stdlib only) + encrypted cache. Slice 241. | hugrgate |
| `hugrgate.privacy_deletion` | 202 | Secure deletion hooks. Slice 240. | hugrgate |
| `hugrgate.privacy_dryrun` | 172 | Privacy dry-run mode. Slice 245. | hugrgate |
| `hugrgate.privacy_exfil` | 268 | Exfiltration simulation. Slice 248. | hugrgate |
| `hugrgate.privacy_explain` | 207 | Privacy explanation reports. Slice 246. | hugrgate |
| `hugrgate.privacy_flow` | 206 | Data-flow policy engine. Slice 228. | hugrgate |
| `hugrgate.privacy_jurisdiction` | 128 | Jurisdiction metadata. Slice 230. | hugrgate |
| `hugrgate.privacy_keys` | 254 | Key-provider abstraction. Slice 243. | hugrgate |
| `hugrgate.privacy_labels` | 190 | Field-level sensitivity labels. Slice 227. | — |
| `hugrgate.privacy_localonly` | 129 | Local-only field enforcement. Slice 231. | hugrgate |
| `hugrgate.privacy_minimize` | 185 | Prompt / data minimization. Slice 236. | — |
| `hugrgate.privacy_payload` | 270 | Remote payload compiler — the outbound chokepoint. Slice 237. | hugrgate |
| `hugrgate.privacy_pii` | 246 | PII detector interface. Slice 235. | — |
| `hugrgate.privacy_provenance` | 272 | Privacy-preserving provenance. Slice 238. | hugrgate |
| `hugrgate.privacy_redact` | 320 | Redaction pipeline v2. Slice 232. | hugrgate |
| `hugrgate.privacy_retention` | 118 | Retention policies. Slice 239. | hugrgate |
| `hugrgate.privacy_secrets` | 199 | Secret detection hooks. Slice 234. | hugrgate |
| `hugrgate.privacy_tokens` | 137 | Tokenization / pseudonymization vault. Slice 233. | hugrgate |
| `hugrgate.privacy_trust` | 169 | Backend trust levels. Slice 229. | hugrgate |
| `hugrgate.profiling` | 284 | Decision profiler — cProfile integration for the decide() path. Slice 27 | hugrgate |
| `hugrgate.protocol` | 120 | HugrGate stable wire protocol v1. Slice 426. | hugrgate |
| `hugrgate.provenance` | 278 | Decision provenance — why did the program take this branch? Slice 9. | hugrgate |
| `hugrgate.rag.__init__` | 28 | hugrgate.rag — read-only RAG access to configured knowledge bases. | hugrgate |
| `hugrgate.rag.base` | 101 | Read-only knowledge access — the provider contract and result types. | — |
| `hugrgate.rag.bifrost` | 261 | BifrostProvider — super-rapid read-only RAG access to Bifröst. | hugrgate |
| `hugrgate.rag.config` | 157 | RagConfig — configuration for read-only knowledge sources. | — |
| `hugrgate.reflex_api` | 200 | Reflex API for Verdandi - Tviheimr readiness slice HG-T4. | — |
| `hugrgate.result` | 141 | DecisionResult — typed value + probability distribution. Slice 4. | hugrgate |
| `hugrgate.routing.__init__` | 211 | Ladder II — intelligence routing subsystem (Campaign III). | hugrgate |
| `hugrgate.routing.architecture` | 404 | Router architecture v2 — plan/execute separation. Slice 051. | hugrgate |
| `hugrgate.routing.availability` | 140 | Availability-aware routing. Slice 062. | hugrgate |
| `hugrgate.routing.capability` | 148 | Capability scoring. Slice 054. | hugrgate |
| `hugrgate.routing.confidence` | 141 | Confidence-aware routing. Slice 055. | hugrgate |
| `hugrgate.routing.cost` | 129 | Cost-aware routing. Slice 057. | hugrgate |
| `hugrgate.routing.dag` | 299 | Conditional routing DAGs. Slice 068. | hugrgate |
| `hugrgate.routing.dsl` | 319 | Route policy DSL. Slice 072. | hugrgate |
| `hugrgate.routing.early_exit` | 184 | Early-exit routing. Slice 066. | hugrgate |
| `hugrgate.routing.energy` | 171 | Energy-aware routing. Slice 058. | hugrgate |
| `hugrgate.routing.explain` | 125 | Route explanation. Slice 069. | hugrgate |
| `hugrgate.routing.fallback` | 239 | Fallback graph routing. Slice 067. | hugrgate |
| `hugrgate.routing.fuzz` | 263 | Routing fuzz tests. Slice 073. | hugrgate |
| `hugrgate.routing.hardware` | 152 | Hardware-aware routing. Slice 061. | hugrgate |
| `hugrgate.routing.hedged` | 212 | Hedged inference. Slice 065. | hugrgate |
| `hugrgate.routing.latency` | 125 | Latency-aware routing. Slice 056. | hugrgate |
| `hugrgate.routing.memory` | 105 | Memory-aware routing. Slice 059. | hugrgate |
| `hugrgate.routing.parallel` | 156 | Parallel speculative rungs. Slice 064. | hugrgate |
| `hugrgate.routing.privacy` | 161 | Privacy-aware routing v2. Slice 060. | hugrgate |
| `hugrgate.routing.qos` | 96 | Quality-of-service classes. Slice 063. | — |
| `hugrgate.routing.replay` | 206 | Route replay. Slice 070. | hugrgate |
| `hugrgate.routing.rungs` | 146 | Dynamic rung construction. Slice 052. | hugrgate |
| `hugrgate.routing.simulate` | 152 | Route simulation. Slice 071. | hugrgate |
| `hugrgate.routing.synthesis` | 112 | Per-request ladder synthesis. Slice 053. | hugrgate |
| `hugrgate.runtimes.__init__` | 540 | Local Model Fabric — runtime interface v2. Slice 151. | hugrgate |
| `hugrgate.runtimes.bench_matrix` | 284 | Local runtime benchmark matrix. Slice 174. | hugrgate |
| `hugrgate.runtimes.conformance` | 394 | Local runtime conformance suite. Slice 173. | hugrgate |
| `hugrgate.runtimes.eviction` | 281 | Model eviction policy. Slice 171. | hugrgate |
| `hugrgate.runtimes.gguf` | 310 | GGUF model discovery. Slice 160. | hugrgate |
| `hugrgate.runtimes.grammar` | 271 | Grammar-constrained decoding. Slice 164. | hugrgate |
| `hugrgate.runtimes.health_probes` | 251 | Model health probes. Slice 172. | hugrgate |
| `hugrgate.runtimes.jsonschema` | 392 | JSON-schema constrained decoding. Slice 165. | hugrgate |
| `hugrgate.runtimes.llama_cpp` | 297 | llama.cpp runtime adapter. Slice 152. | hugrgate |
| `hugrgate.runtimes.metadata` | 330 | Model metadata scanner. Slice 161. | hugrgate |
| `hugrgate.runtimes.mlx` | 254 | MLX adapter boundary. Slice 157. | hugrgate |
| `hugrgate.runtimes.ollama` | 300 | Ollama-compatible runtime adapter. Slice 153. | hugrgate |
| `hugrgate.runtimes.onnx` | 318 | ONNX Runtime adapter. Slice 154. | hugrgate |
| `hugrgate.runtimes.openvino` | 289 | OpenVINO runtime adapter. Slice 158. | hugrgate |
| `hugrgate.runtimes.packs` | 255 | Local model packs. Slices 166-168. | hugrgate |
| `hugrgate.runtimes.probe` | 218 | Model capability probing. Slice 162. | hugrgate |
| `hugrgate.runtimes.residency` | 186 | Model residency manager. Slice 170. | hugrgate |
| `hugrgate.runtimes.session_pool` | 219 | Model-session pooling — warm loaded runtimes, keyed by model. Slice 291. | hugrgate |
| `hugrgate.runtimes.structured` | 468 | Structured-output adapter. Slice 163. | hugrgate |
| `hugrgate.runtimes.tensorrt` | 452 | TensorRT adapter boundary. Slice 159. | hugrgate |
| `hugrgate.runtimes.transformers_rt` | 376 | Transformers runtime adapter. Slice 155. | hugrgate |
| `hugrgate.runtimes.vllm` | 388 | vLLM local adapter. Slice 156. | hugrgate |
| `hugrgate.runtimes.warmup` | 222 | Model warmup manager. Slice 169. | hugrgate |
| `hugrgate.salience_profile` | 114 | Aurelia sensation-stream salience profile - Tviheimr slice HG-T5. | — |
| `hugrgate.scaffold` | 196 | Project scaffolder. Slice 438. | hugrgate |
| `hugrgate.scheduler` | 636 | Batch scheduler v2 — general-purpose windowed batch engine. Slice 285. | hugrgate |
| `hugrgate.sdk` | 226 | HugrGate Python SDK v2. Slice 428. | hugrgate |
| `hugrgate.security.__init__` | 287 | Security Forge — Gjallarbrú Campaign XVII (slices 401-425). | hugrgate |
| `hugrgate.security.attack_surface` | 290 | Attack-surface inventory. Slice 402. | — |
| `hugrgate.security.authz` | 204 | Service authorization policy. Slice 419. | hugrgate |
| `hugrgate.security.cache_poisoning` | 151 | Cache-poisoning defenses. Slice 417. | hugrgate |
| `hugrgate.security.checksums` | 209 | Model checksum enforcement. Slice 406. | hugrgate |
| `hugrgate.security.depscan` | 291 | Dependency security scan. Slice 403. | — |
| `hugrgate.security.fuzzing` | 220 | Fuzzing campaign harness. Slice 422. | hugrgate |
| `hugrgate.security.gauntlet` | 309 | The security gauntlet. Slice 424. | hugrgate |
| `hugrgate.security.injection_corpus` | 268 | Injection test corpus. Slice 413. | hugrgate |
| `hugrgate.security.input_limits` | 155 | Input-size limits. Slice 409. | hugrgate |
| `hugrgate.security.malicious_backend` | 249 | Malicious-backend adversarial fixtures + containment gauntlet. | hugrgate |
| `hugrgate.security.model_signing` | 225 | Signed model metadata. Slice 405. | hugrgate |
| `hugrgate.security.path_guards` | 77 | Path traversal defenses. Slice 412. | hugrgate |
| `hugrgate.security.plugins` | 219 | Plugin trust model. Slice 407. | hugrgate |
| `hugrgate.security.prompt_injection` | 166 | Prompt-injection boundary. Slice 414. | hugrgate |
| `hugrgate.security.provenance_guards` | 173 | Provenance tamper detection + tip sealing. Slice 416. | hugrgate |
| `hugrgate.security.ratelimit` | 150 | Per-key rate limiting. Slice 420. | hugrgate |
| `hugrgate.security.replay` | 198 | Replay attack defenses. Slice 418. | hugrgate |
| `hugrgate.security.resource_guards` | 160 | Resource-exhaustion guards. Slice 410. | hugrgate |
| `hugrgate.security.sandbox` | 211 | Backend sandbox boundary. Slice 408. | hugrgate |
| `hugrgate.security.secret_audit` | 258 | Secret-handling audit. Slice 421. | — |
| `hugrgate.security.serde_guards` | 156 | Deserialization hardening. Slice 411. | hugrgate |
| `hugrgate.security.supply_chain` | 176 | Supply-chain policy. Slice 404. | hugrgate |
| `hugrgate.security.threat_model` | 436 | STRIDE threat model v2. Slice 401. | — |
| `hugrgate.serde` | 292 | JSON serde helpers shared by the server, daemon, CLI and SDK. | hugrgate |
| `hugrgate.server` | 580 | HugrGate local HTTP API — FastAPI service. Slice 41. | hugrgate |
| `hugrgate.spec` | 148 | DecisionSpec — the decision contract. Slices 2-3. | hugrgate |
| `hugrgate.state_trim` | 190 | Minimal state-text trimming for the LLM judge prompt. | — |
| `hugrgate.supervision` | 323 | Worker supervision — heartbeats, restarts, escalation. Slice 295. | hugrgate |
| `hugrgate.threshold` | 228 | Thresholding — per-option, ordinal-cumulative, and numeric-band gates. | hugrgate |
| `hugrgate.timeout` | 190 | Timeouts — per-decision deadline enforcement via threads. Slice 19. | hugrgate |
| `hugrgate.triage_profile` | 104 | Event-stream triage profile - Tviheimr readiness slice HG-T3. | — |
| `hugrgate.validation` | 131 | Validation layer — the application never receives an invalid value. Slic | hugrgate |
| `hugrgate.zerocopy` | 348 | Zero-copy result sharing. Slice 280. | hugrgate |

## Findings (forwarded to later slices)

1. `hugrgate/client.py` imports `httpx` at module level, but `httpx` is
   not declared in `pyproject.toml` (only present transitively in the dev
   venv). `hugrgate/cli.py` imports it lazily inside a function.
   → slice 004/008: declare `httpx` in the `server` extra (or make
   `client.py` degrade gracefully when it is absent).
2. `docs/api.md` documents the HTTP surface; the Python API has no
   equivalent inventory page. → slice 003.
3. No machine-readable architecture/dependency map existed before this
   audit. → slice 002/004.

## Verification

Re-run `venv/bin/python tools/audit_repo.py` and diff
`docs/campaign-i/manifest.json`; `tests/test_repo_truth.py` encodes
the key invariants so drift fails the suite.
