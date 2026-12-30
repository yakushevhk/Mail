#!/usr/bin/env python3
"""Summarize the CSV emitted by scripts/soak_process.sh."""
import csv
import os
import statistics
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/bloodmail-soak.csv")
rows = list(csv.DictReader(path.open()))
if len(rows) < 4:
    raise SystemExit(f"need at least four samples in {path}")
hz = os.sysconf(os.sysconf_names.get("SC_CLK_TCK", "SC_CLK_TCK"))
intervals = []
for before, after in zip(rows, rows[1:]):
    elapsed = int(after["elapsed_seconds"]) - int(before["elapsed_seconds"])
    ticks = int(after["cpu_ticks"]) - int(before["cpu_ticks"])
    if elapsed <= 0:
        continue
    intervals.append({
        "end": int(after["elapsed_seconds"]),
        "cpu_percent": ticks / hz / elapsed * 100.0,
    })
# The first minute includes window creation, renderer/font initialization, and fixture setup.
warm = [x for x in intervals if x["end"] >= 60]
post = [r for r in rows if int(r["elapsed_seconds"]) >= 60]
rss = [int(r["rss_kb"]) for r in post]
threads = [int(r["threads"]) for r in post]
cpu = [x["cpu_percent"] for x in warm]
start_rss = rss[0]
end_rss = rss[-1]
print(f"file: {path}")
print(f"samples: {len(rows)}; intervals: {len(intervals)}; clock_ticks_per_second: {hz}")
print(f"duration_seconds: {rows[-1]['elapsed_seconds']}")
print(f"rss_after_warmup_kib: start={start_rss} end={end_rss} min={min(rss)} max={max(rss)} delta={end_rss-start_rss}")
print(f"threads_after_warmup: min={min(threads)} max={max(threads)}")
print(f"idle_cpu_percent_after_warmup: mean={statistics.fmean(cpu):.3f} median={statistics.median(cpu):.3f} min={min(cpu):.3f} max={max(cpu):.3f}")
print("interval_cpu_percent_after_warmup: " + ",".join(f"{x['end']}:{x['cpu_percent']:.3f}" for x in warm))
