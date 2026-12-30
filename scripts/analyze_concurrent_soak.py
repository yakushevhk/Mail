#!/usr/bin/env python3
"""Summarize concurrent fixture-scale soak CSVs emitted by soak_concurrent_scales.py."""
import csv
import os
import statistics
import sys
from collections import defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else "/tmp/bloodmail-concurrent-soak.csv"
rows = defaultdict(list)
with open(path, newline="") as f:
    for row in csv.DictReader(f):
        scale = int(row["scale"])
        rows[scale].append({k: int(row[k]) for k in ("sample", "elapsed_seconds", "rss_kb", "threads", "cpu_ticks")})

clk_tck = os.sysconf(os.sysconf_names.get("SC_CLK_TCK", "SC_CLK_TCK")) if hasattr(os, "sysconf") else 100
print(f"file: {path}")
for scale in sorted(rows):
    data = rows[scale]
    warm = [r for r in data if r["elapsed_seconds"] >= 60]
    if not warm:
        warm = data
    rss_values = [r["rss_kb"] for r in warm]
    thread_values = [r["threads"] for r in warm]
    cpu = []
    for a, b in zip(data, data[1:]):
        dt = b["elapsed_seconds"] - a["elapsed_seconds"]
        if dt > 0 and b["elapsed_seconds"] >= 60:
            cpu.append(((b["cpu_ticks"] - a["cpu_ticks"]) / clk_tck) / dt * 100.0)
    print(f"scale {scale}:")
    print(f"  samples={len(data)} duration_seconds={data[-1]['elapsed_seconds']}")
    print(f"  rss_first_warm_kb={rss_values[0] if rss_values else 0} rss_last_kb={data[-1]['rss_kb']} rss_min_kb={min(rss_values) if rss_values else 0} rss_max_kb={max(rss_values) if rss_values else 0} rss_growth_kb={(max(rss_values) - min(rss_values)) if rss_values else 0}")
    print(f"  threads_first={thread_values[0] if thread_values else 0} threads_last={data[-1]['threads']} threads_min={min(thread_values) if thread_values else 0} threads_max={max(thread_values) if thread_values else 0}")
    if cpu:
        print(f"  post_60s_cpu_percent mean={statistics.mean(cpu):.3f} median={statistics.median(cpu):.3f} min={min(cpu):.3f} max={max(cpu):.3f}")
