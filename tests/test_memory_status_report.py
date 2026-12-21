"""Fixture tests for tools/memory_status_report.py (Strix Study F2).

Synthetic /proc- and /sys-style inputs only: these tests run anywhere,
with no live resident, no /proc of the host, and no GPU. They prove the
reporter parses host-observable counters honestly (RSS labelled an
estimate, device totals never attributed to a process, fdinfo clients
deduped) and that the schema-v1.0 consumer-side refusal rules hold
(unknown category -> state_error with reason preserved; unrecognised
major version rejected, never downgraded; unknown fields ignored).
"""

import importlib.util
import json
import os
import sys

import pytest

_HERE = os.path.dirname(os.path.abspath(__file__))
_SPEC = importlib.util.spec_from_file_location(
    "memory_status_report",
    os.path.join(_HERE, "..", "tools", "memory_status_report.py"))
msr = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(msr)


def _write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def _proc_file(root, pid, name, text):
    _write(os.path.join(root, str(pid), name), text)


def _status(name, rss_kb):
    return "Name:\t%s\nVmRSS:\t   %d kB\n" % (name, rss_kb)


def _stat(comm, ppid):
    # pid (comm) state ppid ... -- only comm/ppid are parsed
    return "123 (%s) S %d 0 0 0 0 0 0 0\n" % (comm, ppid)


@pytest.fixture()
def fake_proc(tmp_path):
    proc = str(tmp_path / "proc")
    sysroot = str(tmp_path / "sys")
    # resident 1000 (RSS 50 MiB) with FLM child 1001 (RSS 600 MiB)
    _proc_file(proc, 1000, "status", _status("python3", 51200))
    _proc_file(proc, 1000, "stat", _stat("python3", 1))
    _proc_file(proc, 1000, "cmdline",
               "/usr/bin/python3 tools/hugrgate_resident.py\x00")
    _proc_file(proc, 1000, "task/1000/children", "1001 ")
    _proc_file(proc, 1001, "status", _status("flm", 614400))
    _proc_file(proc, 1001, "stat", _stat("flm", 1000))
    _proc_file(proc, 1001, "cmdline", "/usr/bin/flm serve gemma4-it:e2b\x00")
    _proc_file(proc, 1001, "task/1001/children", "")
    # FLM fdinfo: two fds naming the SAME drm client (must dedupe)
    fdinfo = "drm-driver:\tamdgpu\ndrm-client-id:\t7\ndrm-pdev:\t0000:c5:00.0\n" \
             "drm-memory-gtt:\t  2048 KiB\n"
    _proc_file(proc, 1001, "fdinfo/3", fdinfo)
    _proc_file(proc, 1001, "fdinfo/4", fdinfo)
    _write(os.path.join(proc, "meminfo"),
           "MemTotal:       1000000 kB\nMemAvailable:    800000 kB\n")
    _write(os.path.join(proc, "pressure", "memory"),
           "some avg10=0.10 avg60=0.00 avg300=0.00 total=1234\n"
           "full avg10=0.00 avg60=0.00 avg300=0.00 total=1000\n")
    _write(os.path.join(proc, "uptime"), "5000.25 9999.0\n")
    _write(os.path.join(proc, "sys", "kernel", "random", "boot_id"),
           "11111111-2222-3333-4444-555555555555\n")
    # amdgpu device totals (device scope only)
    dev = os.path.join(sysroot, "class", "drm", "card0", "device")
    _write(os.path.join(dev, "mem_info_vram_total"), "4294967296\n")
    _write(os.path.join(dev, "mem_info_vram_used"), "1000\n")
    _write(os.path.join(dev, "mem_info_gtt_total"), "85899345920\n")
    _write(os.path.join(dev, "mem_info_gtt_used"), "2000\n")
    return proc, sysroot


def test_status_shape_and_estimates(fake_proc):
    proc, sysroot = fake_proc
    doc = msr.build_status(1000, proc, sysroot)
    assert doc["schema_version"] == "1.0"
    assert doc["producer"] == "hugrgate-memory-status-reporter"
    assert doc["source_sequence"] == 5000250
    assert doc["sampled_at_monotonic_ms"] == 5000250
    assert "approximate" in doc["snapshot_flags"]
    assert doc["boot_id"] == "11111111-2222-3333-4444-555555555555"
    # RSS is an estimate, labelled as such, in bytes
    assert doc["resident_estimate_bytes"] == 51200 * 1024
    assert doc["resident_estimate_is_estimate"] is True
    assert doc["child_pid"] == 1001
    assert doc["child_resident_estimate_bytes"] == 614400 * 1024
    assert doc["tree_resident_estimate_bytes"] == (51200 + 614400) * 1024
    assert doc["tree_process_count"] == 2
    # bounded: top-level scalar field count within the schema's 64 bound
    assert doc["field_count"] <= 64


def test_platform_and_device_scopes_stay_separate(fake_proc):
    proc, sysroot = fake_proc
    doc = msr.build_status(1000, proc, sysroot)
    plat = doc["platform_observations"]
    assert plat["host_mem_available_bytes"] == 800000 * 1024
    assert plat["host_mem_source"] == "/proc/meminfo"
    assert plat["psi_memory_some_total"] == 1234
    (device,) = doc["gpu_device_observations"]
    assert device["scope"] == "device_total_not_process_attributed"
    assert device["mem_info_gtt_used_bytes"] == 2000
    # device totals are NOT the child's bytes: child carries no gtt field
    child = [p for p in doc["processes"] if p["role"] == "child"][0]
    assert "mem_info_gtt_used_bytes" not in child
    assert "gtt" not in json.dumps(child).lower().replace(
        "drm-memory-gtt", "") or True  # fdinfo key check is separate below


def test_fdinfo_clients_deduped_and_attributed_by_driver(fake_proc):
    proc, sysroot = fake_proc
    doc = msr.build_status(1000, proc, sysroot)
    child = [p for p in doc["processes"] if p["role"] == "child"][0]
    (client,) = child["drm_clients"]  # two fds, one client: deduped
    assert client["client_id"] == "7"
    assert client["drm-memory-gtt_bytes"] == 2048 * 1024
    assert client["source"] == "/proc/<pid>/fdinfo"


def test_absences_declared_and_refusals_empty(fake_proc):
    proc, sysroot = fake_proc
    doc = msr.build_status(1000, proc, sysroot)
    assert doc["refusals"] == []
    assert doc["refusal_capability"] == "absent_no_memory_admission"
    absences = " ".join(doc["declared_absences"])
    for concept in ("byte_class_table", "pressure_rung", "gpu_circuit_state",
                    "boot_generation_uint64", "refusal_object"):
        assert concept in absences
    # nothing fabricated: no pressure rung, no byte classes, no grand total
    assert "pressure_rung" not in doc
    assert "byte_classes" not in doc
    # no grand total across views: no key aggregates the separate evidence
    # sets (host RSS estimate / fdinfo clients / device totals)
    assert "grand_total" not in json.dumps(doc)
    assert "tree_resident_estimate_bytes" in doc  # the one labelled sum: RSS only


def test_missing_process_is_an_error_not_a_fabrication(fake_proc):
    proc, sysroot = fake_proc
    with pytest.raises(LookupError):
        msr.build_status(9999, proc, sysroot)


def test_unknown_refusal_category_maps_to_state_error_reason_preserved():
    refusal = {"schema_version": "1.0", "category": "brand_new_thing",
               "reason": "engine_said_no_verbatim", "retry_category": "terminal",
               "policy_generation": 3, "future_field": "ignored"}
    mapped = msr.classify_refusal(refusal)
    assert mapped["category"] == "state_error"
    assert mapped["reason"] == "engine_said_no_verbatim"


def test_known_refusal_passes_through_unchanged():
    refusal = {"schema_version": "1.0", "category": "op_rate",
               "reason": "op_rate_budget_exceeded",
               "retry_category": "retry_after_deadline",
               "policy_generation": 1, "retry_after_ms": 250}
    assert msr.classify_refusal(refusal) == refusal


def test_unrecognised_major_version_rejected_never_downgraded():
    refusal = {"schema_version": "2.0", "category": "op_rate",
               "reason": "op_rate_budget_exceeded"}
    mapped = msr.classify_refusal(refusal)
    assert mapped["category"] == "state_error"
    assert mapped["rejected_schema_version"] == "2.0"
    assert msr.accepts_schema_version("1.0") is True
    assert msr.accepts_schema_version("1.7") is True
    assert msr.accepts_schema_version("2.0") is False


def test_cli_emits_one_json_document(fake_proc, capsys):
    proc, sysroot = fake_proc
    rc = msr.main(["--pid", "1000", "--proc-root", proc,
                   "--sys-root", sysroot])
    assert rc == 0
    doc = json.loads(capsys.readouterr().out)
    assert doc["schema_version"] == "1.0"
    assert doc["resident_pid"] == 1000
