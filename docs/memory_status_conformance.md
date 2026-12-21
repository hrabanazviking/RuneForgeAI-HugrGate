# Memory Status Schema v1.0 — HugrGate conformance note (Strix Study F2)

Producer: `hugrgate-memory-status-reporter` (`tools/memory_status_report.py`),
a read-only reporter over the HugrGate resident process tree (resident +
its inference child, e.g. FLM). HugrGate is a consumer/reporter in schema
terms: it governs no memory admission.

Declared bounds (schema §2.8): the status document carries at most 64
top-level scalar fields (the exact count is emitted as `field_count`);
the process list is hard-capped at 32 entries (resident + descendants);
fdinfo clients per process are capped at 8. There is no byte-class table
(no classes, backends, or device GUID charges), no per-tenant /
per-region / per-allocation list, and **no grand total across views is
computed or exposed anywhere** — host RSS estimates, per-client fdinfo
totals, and amdgpu device totals are three separate, labelled evidence
sets and are never summed together.

Declared subset / absences (schema §4: absence must be declared, not
silent): only the `resident_estimate` accounting state of §2.4 is
emitted, labelled an estimate wherever it appears; all other schema
concepts for this producer are listed verbatim in the document's
`declared_absences` (lease generations/nonce, freshness window, the
other six accounting states, pressure rung, byte classes, reclaim/trim,
fence, retirement and op-rate counters, GPU circuit). Refusals: HugrGate
issues no memory refusals; the reporter emits the honest empty form
(`refusals: []`, `refusal_capability: "absent_no_memory_admission"`).

Consumer-side rules implemented in the same module
(`classify_refusal` / `accepts_schema_version`): unknown fields are
ignored; an unknown refusal category maps to `state_error` with the
original `reason` preserved; an unrecognised major schema version is
rejected as `state_error`, never silently downgraded.

Known schema gap for v1.1: v1.0 defines no explicit empty/absent
refusal form for consumer/reporters, and no string boot-identity field
(the §2.2 `boot_generation` is a uint64 lease field; this reporter
carries the host boot UUID verbatim as `boot_id` instead of fabricating
a uint64). Both are recorded in the F2 slice record.
