"""Read-only before/after telemetry for a cold trial. Does not adjust elapsed time."""

import os
from pathlib import Path


def snapshot(proc=Path("/proc/stat"), cgroup=Path("/sys/fs/cgroup")):
    result = {}
    try:
        counters = proc.read_text().splitlines()[0].split()
        values = list(map(int, counters[1:9]))
        if counters[0] == "cpu" and len(values) == 8:
            result.update(
                ticks=sum(values), steal=values[7], hz=os.sysconf("SC_CLK_TCK")
            )
    except (OSError, IndexError, AttributeError, ValueError):
        pass
    try:
        stats = dict(
            line.split() for line in (cgroup / "cpu.stat").read_text().splitlines()
        )
        result.update(
            throttled_usec=int(stats["throttled_usec"]),
            periods=int(stats["nr_periods"]),
            throttled=int(stats["nr_throttled"]),
        )
    except (OSError, ValueError, KeyError):
        pass
    return result


def delta(before, after):
    d = {
        k: v - before[k]
        for k, v in after.items()
        if k in before and v >= before[k] and k != "hz"
    }
    info = {"delta": d, "scope": "system and cgroup, not single process"}
    if (
        d.get("ticks")
        and "steal" in d
        and before.get("hz")
        and before["hz"] == after.get("hz")
    ):
        info.update(
            steal_fraction=d["steal"] / d["ticks"],
            steal_cpu_seconds=d["steal"] / before["hz"],
        )
    if d.get("periods") and "throttled" in d:
        info.update(throttled_period_fraction=d["throttled"] / d["periods"])
    return info
