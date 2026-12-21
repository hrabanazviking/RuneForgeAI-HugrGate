#!/usr/bin/env python3
"""Read-only memory-status reporter for the HugrGate resident process tree.

First adopter of the cross-repo Memory Status + Refusal Schema v1.0
(Strix Study slice F2; schema: MimirAlloc repo ``docs/MEMORY_STATUS_SCHEMA_v1.md``,
slice F1). HugrGate is a CONSUMER/reporter in schema terms: it governs no
GPU admission, keeps none of the seven accounting counters of schema section
2.4 as counters, has no byte-class table, no pressure rung, no op-rate
budget, no GPU circuit, and issues no memory refusals. Concepts this
producer cannot supply are ABSENT (omitted and named in
``declared_absences``), never zero-filled into a lie -- except the honest
empty refusal form below.

Read-only by construction (the E2 evidence-adapter discipline): this
module only reads files under /proc and /sys and writes the single JSON
document to stdout. It opens nothing for writing, sends no signal, and
imports only the standard library.

Host-observable counters only:
- per-process RSS from /proc/<pid>/status, emitted as
  ``resident_estimate`` (schema state 4) and labelled an estimate --
  a successful observation of RSS is not a residency measurement of the
  kind the schema's counter semantics describe, and nothing here upgrades
  an estimate into a measurement;
- per-client DRM totals from /proc/<pid>/fdinfo where the driver itself
  attributes them to a client of that process (deduped by drm-client-id),
  labelled with their fdinfo source;
- amdgpu VRAM/GTT sysfs totals as DEVICE-scope observations only. They
  are never attributed to any process: on the resident's host the FLM
  child serves from the NPU (amdxdna), so the amdgpu device totals are
  not the child's bytes in any sense;
- boot identity verbatim from /proc/sys/kernel/random/boot_id (a UUID
  string; the schema's uint64 ``boot_generation`` lease field is ABSENT
  for this producer -- no lease-carrying surface exists here, and a UUID
  is not fabricated into a uint64);
- host MemAvailable/MemTotal and memory PSI as platform observations,
  each with its source labelled.

Refusals: HugrGate issues no memory refusals, so the reporter emits the
schema's honest empty form: ``refusals: []`` with
``refusal_capability: "absent_no_memory_admission"``. (Schema gap noted
for v1.1: v1.0 defines no explicit empty/absent refusal form for
consumer/reporters; absence + an empty list is the least-inventive
reading.)

Usage:
    python3 tools/memory_status_report.py [--pid PID] [--port 8387]
        [--proc-root /proc] [--sys-root /sys] [--pretty]

Without --pid, the resident PID is discovered as the process listening
on --port (default 8387) by matching socket inodes in /proc/net/tcp*
against /proc/<pid>/fd -- read-only, no ss/netstat dependency.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

SCHEMA_VERSION = "1.0"
PRODUCER = "hugrgate-memory-status-reporter"
MAX_PROCESSES = 32  # bounded: resident + descendants, hard cap (schema 2.8 spirit)

KNOWN_REFUSAL_CATEGORIES = (
    "stale_lease",
    "no_snapshot",
    "forecast_overflow",
    "exceeds_headroom",
    "byte_class_driver",
    "byte_class_system",
    "op_rate",
    "circuit_open",
    "retirement_refused",
    "generation_stale",
    "state_error",
)

DECLARED_ABSENCES = (
    "boot_generation_uint64: no lease-carrying surface; boot_id reported verbatim as a string instead",
    "controller_generation: no issuing controller/governor",
    "owner_scope_lease: no leases are issued; owner_scope names the observed tree only",
    "request_nonce: no lease requests",
    "freshness_window_ms: no admission freshness bound exists",
    "accounting_states_other_than_resident_estimate: HugrGate keeps no seven-state counters (schema 2.4 subset declared: resident_estimate only, labelled an estimate)",
    "pressure_rung: no pressure policy (schema 2.5 ABSENT for this producer class)",
    "byte_class_table: no byte classes, backends, or device GUID charges (schema 2.6 ABSENT); no grand total is computed or exposed",
    "reclaim_and_trim_counters: no pagepool (schema 2.7 ABSENT)",
    "fence_counters: no fence interface (schema 2.7 ABSENT)",
    "retirement_counters: no retirement ledger (schema 2.7 ABSENT)",
    "op_rate_counters: no operation-rate budget (schema 2.7 ABSENT)",
    "gpu_circuit_state: no GPU admission circuit (schema 2.7 ABSENT)",
    "refusal_object: HugrGate issues no memory refusals; empty form emitted (refusals == [])",
)


# --------------------------------------------------------------------------
# Refusal-object helpers (schema section 3, consumer side)
# --------------------------------------------------------------------------

def classify_refusal(obj):
    """Return a schema-conforming view of a refusal object.

    Unknown categories map to ``state_error`` with the original ``reason``
    preserved verbatim (schema section 1). An unrecognised major schema
    version is a ``state_error``, never a silent downgrade. Known objects
    pass through unchanged; unknown *fields* are ignored by callers, not
    treated as errors.
    """
    if not isinstance(obj, dict):
        return {"schema_version": SCHEMA_VERSION, "category": "state_error",
                "reason": "refusal_not_an_object", "retry_category": "terminal"}
    version = str(obj.get("schema_version", ""))
    major = version.split(".", 1)[0]
    if major != "1":
        return {"schema_version": SCHEMA_VERSION, "category": "state_error",
                "reason": str(obj.get("reason", "")),
                "retry_category": "terminal",
                "rejected_schema_version": version}
    if obj.get("category") not in KNOWN_REFUSAL_CATEGORIES:
        mapped = dict(obj)
        mapped["category"] = "state_error"
        return mapped
    return obj


def accepts_schema_version(version):
    """Admission-side check: only major version 1 is implemented."""
    return str(version).split(".", 1)[0] == "1"


# --------------------------------------------------------------------------
# /proc and /sys readers (all read-only; missing data -> None, never guessed)
# --------------------------------------------------------------------------

def _read_text(path):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return None


def _parse_kb(text, key):
    if text is None:
        return None
    for line in text.splitlines():
        if line.startswith(key + ":"):
            parts = line.split()
            try:
                return int(parts[1]) * 1024
            except (IndexError, ValueError):
                return None
    return None


def read_process(proc_root, pid):
    """One process observation, or None if the process is gone."""
    base = os.path.join(proc_root, str(pid))
    status = _read_text(os.path.join(base, "status"))
    if status is None:
        return None
    stat = _read_text(os.path.join(base, "stat"))
    ppid = None
    comm = None
    if stat is not None:
        # comm is parenthesised and may contain spaces/parens: split on last ')'
        try:
            lparen = stat.index("(")
            rparen = stat.rindex(")")
            comm = stat[lparen + 1:rparen]
            ppid = int(stat[rparen + 2:].split()[1])
        except (ValueError, IndexError):
            pass
    name = None
    for line in status.splitlines():
        if line.startswith("Name:"):
            name = line.split(":", 1)[1].strip()
            break
    cmdline_raw = _read_text(os.path.join(base, "cmdline"))
    cmdline = None
    if cmdline_raw:
        cmdline = cmdline_raw.replace("\x00", " ").strip() or None
    obs = {
        "pid": pid,
        "ppid": ppid,
        "comm": comm or name,
        "cmdline": cmdline,
        "rss_bytes": _parse_kb(status, "VmRSS"),
        "rss_is_estimate": True,
        "rss_source": "/proc/<pid>/status VmRSS",
        "drm_clients": read_fdinfo_clients(base),
    }
    return obs


def read_fdinfo_clients(proc_pid_dir):
    """Per-client DRM totals the driver itself attributes to this process.

    fdinfo entries are deduped by drm-client-id (several fds can name the
    same client; summing them would double-count). Values keep the
    driver's own key names, converted KiB -> bytes where the unit is KiB.
    Returns a bounded list (at most 8 clients).
    """
    fdinfo_dir = os.path.join(proc_pid_dir, "fdinfo")
    try:
        names = sorted(os.listdir(fdinfo_dir))
    except OSError:
        return []
    clients = {}
    for name in names:
        text = _read_text(os.path.join(fdinfo_dir, name))
        if not text or "drm-client-id" not in text:
            continue
        fields = {}
        for line in text.splitlines():
            if ":" not in line:
                continue
            key, _, rest = line.partition(":")
            fields[key.strip()] = rest.strip()
        client_id = fields.get("drm-client-id")
        if client_id is None or client_id in clients:
            continue
        entry = {"client_id": client_id, "source": "/proc/<pid>/fdinfo"}
        if "drm-driver" in fields:
            entry["driver"] = fields["drm-driver"]
        if "drm-pdev" in fields:
            entry["pdev"] = fields["drm-pdev"]
        for key, value in fields.items():
            if key.startswith("drm-") and key not in (
                    "drm-driver", "drm-pdev", "drm-client-id"):
                parts = value.split()
                try:
                    number = int(parts[0])
                except (IndexError, ValueError):
                    continue
                if len(parts) > 1 and parts[1] == "KiB":
                    entry[key + "_bytes"] = number * 1024
                else:
                    entry[key] = number
            elif "-alloc" in key:  # e.g. amdxdna heap counters, "3082 MiB"
                parts = value.split()
                try:
                    number = int(parts[0])
                except (IndexError, ValueError):
                    continue
                if len(parts) > 1 and parts[1] == "KiB":
                    entry[key + "_bytes"] = number * 1024
                elif len(parts) > 1 and parts[1] == "MiB":
                    entry[key + "_bytes"] = number * 1024 * 1024
        clients[client_id] = entry
        if len(clients) >= 8:
            break
    return list(clients.values())


def discover_children(proc_root, pid):
    """Direct children via /proc/<pid>/task/*/children (read-only)."""
    children = set()
    task_dir = os.path.join(proc_root, str(pid), "task")
    try:
        tids = os.listdir(task_dir)
    except OSError:
        tids = []
    for tid in tids:
        text = _read_text(os.path.join(task_dir, tid, "children"))
        if text:
            for token in text.split():
                try:
                    children.add(int(token))
                except ValueError:
                    pass
    return sorted(children)


def collect_tree(proc_root, root_pid):
    """Resident + descendants, breadth-first, hard-capped at MAX_PROCESSES."""
    order = []
    seen = set()
    queue = [root_pid]
    while queue and len(order) < MAX_PROCESSES:
        pid = queue.pop(0)
        if pid in seen:
            continue
        seen.add(pid)
        obs = read_process(proc_root, pid)
        if obs is None:
            continue
        order.append(obs)
        queue.extend(discover_children(proc_root, pid))
    return order


def discover_pid_by_port(proc_root, port):
    """PID listening on a TCP port, from /proc/net/tcp* + fd inode match."""
    port_hex = format(port, "04X")
    inodes = set()
    for name in ("tcp", "tcp6"):
        text = _read_text(os.path.join(proc_root, "net", name))
        if not text:
            continue
        for line in text.splitlines()[1:]:
            parts = line.split()
            if len(parts) > 9 and parts[3] == "0A":  # LISTEN
                if parts[1].rsplit(":", 1)[-1].upper() == port_hex:
                    inodes.add(parts[9])
    if not inodes:
        return None
    try:
        pids = [int(n) for n in os.listdir(proc_root) if n.isdigit()]
    except OSError:
        return None
    for pid in sorted(pids):
        fd_dir = os.path.join(proc_root, str(pid), "fd")
        try:
            fds = os.listdir(fd_dir)
        except OSError:
            continue
        for fd in fds:
            try:
                target = os.readlink(os.path.join(fd_dir, fd))
            except OSError:
                continue
            if target.startswith("socket:[") and target[8:-1] in inodes:
                return pid
    return None


def read_meminfo(proc_root):
    text = _read_text(os.path.join(proc_root, "meminfo"))
    if text is None:
        return {}
    out = {}
    for key in ("MemTotal", "MemAvailable"):
        value = _parse_kb(text, key)
        if value is not None:
            out[key] = value
    return out


def read_psi_memory(proc_root):
    text = _read_text(os.path.join(proc_root, "pressure", "memory"))
    if text is None:
        return {}
    out = {}
    for line in text.splitlines():
        parts = line.split()
        if not parts:
            continue
        kind = parts[0]
        for token in parts[1:]:
            if "=" in token:
                key, _, value = token.partition("=")
                try:
                    out["psi_memory_%s_%s" % (kind, key)] = (
                        int(value) if key == "total" else float(value))
                except ValueError:
                    pass
    return out


def read_monotonic_ms(proc_root):
    text = _read_text(os.path.join(proc_root, "uptime"))
    if text:
        try:
            return int(float(text.split()[0]) * 1000)
        except (ValueError, IndexError):
            pass
    return None


def read_amdgpu_device_totals(sys_root):
    """Device-scope amdgpu totals. Never attributed to a process."""
    drm_dir = os.path.join(sys_root, "class", "drm")
    try:
        cards = sorted(n for n in os.listdir(drm_dir)
                       if n.startswith("card") and n[4:].isdigit())
    except OSError:
        return []
    devices = []
    for card in cards:
        dev_dir = os.path.join(drm_dir, card, "device")
        entry = {"card": card, "scope": "device_total_not_process_attributed",
                 "source": "/sys/class/drm/<card>/device/mem_info_*"}
        found = False
        for key in ("mem_info_vram_total", "mem_info_vram_used",
                    "mem_info_gtt_total", "mem_info_gtt_used",
                    "mem_info_vis_vram_total", "mem_info_vis_vram_used"):
            text = _read_text(os.path.join(dev_dir, key))
            if text is not None:
                try:
                    entry[key + "_bytes"] = int(text.strip())
                    found = True
                except ValueError:
                    pass
        if found:
            devices.append(entry)
    return devices


# --------------------------------------------------------------------------
# Status builder
# --------------------------------------------------------------------------

def build_status(pid, proc_root="/proc", sys_root="/sys"):
    tree = collect_tree(proc_root, pid)
    if not tree:
        raise LookupError("no such process: %d" % pid)
    resident = tree[0]
    children = tree[1:]
    tree_rss = sum(o["rss_bytes"] or 0 for o in tree)

    meminfo = read_meminfo(proc_root)
    psi = read_psi_memory(proc_root)
    monotonic_ms = read_monotonic_ms(proc_root)
    boot_id = _read_text(os.path.join(
        proc_root, "sys", "kernel", "random", "boot_id"))
    devices = read_amdgpu_device_totals(sys_root)

    processes = []
    for index, obs in enumerate(tree):
        entry = {
            "pid": obs["pid"],
            "ppid": obs["ppid"],
            "role": "resident" if index == 0 else "child",
            "comm": obs["comm"],
            "cmdline": obs["cmdline"],
            "resident_estimate_bytes": obs["rss_bytes"],
            "resident_estimate_is_estimate": True,
            "resident_estimate_source": obs["rss_source"],
        }
        if obs["drm_clients"]:
            entry["drm_clients"] = obs["drm_clients"]
        processes.append(entry)

    doc = {
        "schema_version": SCHEMA_VERSION,
        "producer": PRODUCER,
        # The reporter's source sequence is the host monotonic sample
        # instant: monotonically increasing across samples on one boot,
        # never a wall-clock age claim (schema 2.3).
        "source_sequence": monotonic_ms,
        "sampled_at_monotonic_ms": monotonic_ms,
        "snapshot_flags": ["approximate"],
        "owner_scope": "hugrgate-resident-tree",
        "boot_id": boot_id.strip() if boot_id else None,
        "boot_id_source": "/proc/sys/kernel/random/boot_id",
        "resident_pid": resident["pid"],
        "resident_estimate_bytes": resident["rss_bytes"],
        "resident_estimate_is_estimate": True,
        "tree_process_count": len(tree),
        "tree_resident_estimate_bytes": tree_rss,
        "tree_resident_estimate_is_estimate": True,
        "child_count": len(children),
        "processes": processes,
        "platform_observations": {
            "host_mem_total_bytes": meminfo.get("MemTotal"),
            "host_mem_available_bytes": meminfo.get("MemAvailable"),
            "host_mem_source": "/proc/meminfo",
            **psi,
            "psi_source": "/proc/pressure/memory",
        },
        "gpu_device_observations": devices,
        "refusals": [],
        "refusal_capability": "absent_no_memory_admission",
        "declared_absences": list(DECLARED_ABSENCES),
    }
    if children:
        first = children[0]
        doc["child_pid"] = first["pid"]
        doc["child_resident_estimate_bytes"] = first["rss_bytes"]
        doc["child_resident_estimate_is_estimate"] = True
    # field_count: top-level scalar fields (schema 2.1) in this document.
    doc["field_count"] = sum(
        1 for value in doc.values()
        if isinstance(value, (str, int, float, bool)) or value is None) + 1
    return doc


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pid", type=int, default=None,
                        help="resident PID (default: discover via --port)")
    parser.add_argument("--port", type=int, default=8387,
                        help="port the resident listens on (default 8387)")
    parser.add_argument("--proc-root", default="/proc")
    parser.add_argument("--sys-root", default="/sys")
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args(argv)

    pid = args.pid
    if pid is None:
        pid = discover_pid_by_port(args.proc_root, args.port)
        if pid is None:
            print("no process listening on port %d" % args.port,
                  file=sys.stderr)
            return 2
    try:
        doc = build_status(pid, args.proc_root, args.sys_root)
    except LookupError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    json.dump(doc, sys.stdout, indent=2 if args.pretty else None,
              sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
