#!/usr/bin/env python3
import csv,statistics,sys

def percentile(values,q):
    ordered=sorted(values)
    return ordered[int((len(ordered)-1)*q)] if ordered else 0.0

for path in sys.argv[1:]:
    rows=list(csv.DictReader(open(path)))
    print(path)
    for mode in sorted(set(r['mode'] for r in rows)):
        vals=[float(r['input_to_visible_capture_ms']) for r in rows if r['mode']==mode]
        if vals:
            print(f'  {mode}: n={len(vals)} median={statistics.median(vals):.3f} p95={percentile(vals,0.95):.3f} mean={statistics.mean(vals):.3f} min={min(vals):.3f} max={max(vals):.3f}')
    warm_changed=[float(r['input_to_visible_capture_ms']) for r in rows if r['mode']=='warm-full-query-final-byte' and r['region_changed']=='1']
    warm_total=[float(r['input_to_visible_capture_ms']) for r in rows if r['mode']=='warm-full-query-final-byte']
    print(f'  warm visible-change match: {len(warm_changed)}/{len(warm_total)}')
