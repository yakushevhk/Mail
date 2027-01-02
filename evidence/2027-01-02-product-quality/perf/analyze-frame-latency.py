#!/usr/bin/env python3
"""Summarize wgpu-present frame-latency CSVs without hiding harness limits."""
import csv, statistics, sys
from pathlib import Path

def pct(vals, q):
    vals=sorted(vals)
    if not vals: return 0.0
    pos=(len(vals)-1)*q/100.0
    lo=int(pos); hi=min(lo+1,len(vals)-1); frac=pos-lo
    return vals[lo]*(1-frac)+vals[hi]*frac

def analyze(path):
    rows=[]
    with open(path) as f:
        for row in csv.DictReader(f):
            try:
                float(row.get("input_ms", ""))
                rows.append(row)
            except (TypeError,ValueError):
                pass
    if not rows:
        print(f'{path}: no rows')
        return 1
    def nums(field): return [float(r[field]) for r in rows if r.get(field)]
    print(f'{path}: n={len(rows)}')
    for field in ('input_to_present_start_ms','input_to_present_end_ms','present_duration_ms'):
        vals=nums(field)
        print(f'{field}: median={statistics.median(vals):.3f} p95={pct(vals,95):.3f} mean={statistics.mean(vals):.3f} min={min(vals):.3f} max={max(vals):.3f}')
    return 0

if len(sys.argv)<2:
    print('usage: analyze-frame-latency.py CSV [CSV...]',file=sys.stderr)
    sys.exit(2)
rc=0
for arg in sys.argv[1:]: rc|=analyze(Path(arg))
sys.exit(rc)
