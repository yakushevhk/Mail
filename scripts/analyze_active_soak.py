#!/usr/bin/env python3
"""Summarize active+idle concurrent fixture-scale soak CSVs."""
import csv
import os
import statistics
import sys
from collections import defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else "/tmp/bloodmail-active-soak.csv"
rows = defaultdict(list)
with open(path, newline="") as f:
    for row in csv.DictReader(f):
        scale = int(row["scale"])
        rows[scale].append({
            "sample": int(row["sample"]),
            "elapsed_seconds": int(row["elapsed_seconds"]),
            "phase": row.get("phase", "idle"),
            "rss_kb": int(row["rss_kb"]),
            "threads": int(row["threads"]),
            "cpu_ticks": int(row["cpu_ticks"]),
        })

clk_tck = os.sysconf("SC_CLK_TCK")
print(f"file: {path}")
for scale in sorted(rows):
    data = rows[scale]
    warm = [r for r in data if r["elapsed_seconds"] >= 60]
    if not warm:
        warm = data
    rss_values = [r["rss_kb"] for r in warm]
    thread_values = [r["threads"] for r in warm]
    print(f"scale {scale}:")
    print(f"  samples={len(data)} duration_seconds={data[-1]['elapsed_seconds']}")
    print(f"  rss_first_warm_kb={rss_values[0]} rss_last_kb={data[-1]['rss_kb']} rss_min_kb={min(rss_values)} rss_max_kb={max(rss_values)} rss_span_kb={max(rss_values)-min(rss_values)}")
    print(f"  threads_first={thread_values[0]} threads_last={data[-1]['threads']} threads_min={min(thread_values)} threads_max={max(thread_values)}")
    for phase in ("active", "idle"):
        cpu = []
        for a, b in zip(data, data[1:]):
            dt = b["elapsed_seconds"] - a["elapsed_seconds"]
            if dt > 0 and b["elapsed_seconds"] >= 60 and b["phase"] == phase:
                cpu.append(((b["cpu_ticks"] - a["cpu_ticks"]) / clk_tck) / dt * 100.0)
        if cpu:
            print(f"  {phase}_post60s_cpu_percent mean={statistics.mean(cpu):.3f} median={statistics.median(cpu):.3f} min={min(cpu):.3f} max={max(cpu):.3f} samples={len(cpu)}")
    # Linear slope over warm samples in KiB/minute; a positive sustained slope is a failure signal.
    if len(warm) >= 3:
        xs = [r["elapsed_seconds"] / 60.0 for r in warm]
        ys = [r["rss_kb"] for r in warm]
        mx = statistics.mean(xs)
        my = statistics.mean(ys)
        denom = sum((x - mx) ** 2 for x in xs)
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / denom if denom else 0.0
        print(f"  warm_rss_slope_kb_per_minute={slope:.3f}")
