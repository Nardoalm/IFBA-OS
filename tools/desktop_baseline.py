#!/usr/bin/env python3
"""Sample guest-wide Linux counters. Run from an idle Plasma terminal."""
import json
import os
from pathlib import Path
import subprocess
import time


def counters():
    # guest and guest_nice are already counted in user and nice.
    values = list(map(int, Path("/proc/stat").read_text().splitlines()[0].split()[1:9]))
    return sum(values), values[3] + values[4]


def main():
    build = json.loads(Path("/usr/share/ifba-os/build-info.json").read_text())
    result = {key: build[key] for key in ("source_commit", "build_id", "architecture", "system_version")}
    result.update(session=os.getenv("XDG_SESSION_TYPE"), vcpus=os.cpu_count())
    start = time.monotonic()
    total, idle = counters()
    samples = []
    for _ in range(30):
        time.sleep(1)
        memory = {line.split(":")[0]: int(line.split()[1])
                  for line in Path("/proc/meminfo").read_text().splitlines()}
        samples.append(memory["MemTotal"] - memory["MemAvailable"])
    end_total, end_idle = counters()
    result.update(seconds=round(time.monotonic() - start, 2),
                  cpu_busy_percent=round(100 * (1 - (end_idle - idle) / (end_total - total)), 2),
                  mem_total_kib=memory["MemTotal"], mean_used_kib=round(sum(samples) / len(samples)))
    print(json.dumps(result, indent=2), flush=True)
    subprocess.run(["systemd-analyze", "time"], check=False)


if __name__ == "__main__":
    main()
