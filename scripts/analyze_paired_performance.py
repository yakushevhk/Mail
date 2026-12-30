#!/usr/bin/env python3
"""Summarize alternating baseline/current rows from scripts/measure_performance.sh."""
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/bloodmail-perf.csv")
rows = list(csv.DictReader(path.open()))
if not rows:
    raise SystemExit(f"no rows in {path}")
by_label = defaultdict(list)
for row in rows:
    by_label[row["binary"]].append(row)
for label in ("baseline", "current"):
    if label not in by_label:
        raise SystemExit(f"missing {label} rows in {path}")
print(f"file: {path}")
for label in ("baseline", "current"):
    vals = by_label[label]
    print(label)
    for field in ("first_window_ms", "rss_kb", "pss_kb", "threads", "idle_cpu_percent"):
        xs = [float(r[field]) for r in vals]
        print(f"  {field}: median={statistics.median(xs):.3f} mean={statistics.fmean(xs):.3f} min={min(xs):.3f} max={max(xs):.3f}")
pairs = []
for b, c in zip(by_label["baseline"], by_label["current"]):
    if b["run"] == c["run"]:
        pairs.append(float(c["first_window_ms"]) - float(b["first_window_ms"]))
if pairs:
    print(f"paired_first_window_delta_ms: median={statistics.median(pairs):.3f} mean={statistics.fmean(pairs):.3f} min={min(pairs):.3f} max={max(pairs):.3f} positive={sum(x>0 for x in pairs)} negative={sum(x<0 for x in pairs)}")
