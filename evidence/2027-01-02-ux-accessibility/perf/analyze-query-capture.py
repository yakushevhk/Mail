#!/usr/bin/env python3
import csv,statistics,sys
paths=sys.argv[1:]
for path in paths:
 rows=list(csv.DictReader(open(path)))
 print(path)
 for mode in sorted(set(r['mode'] for r in rows)):
  vals=[float(r['input_to_visible_capture_ms']) for r in rows if r['mode']==mode]
  if vals:
   print(f'  {mode}: n={len(vals)} median={statistics.median(vals):.3f} mean={statistics.mean(vals):.3f} min={min(vals):.3f} max={max(vals):.3f}')
warm=[]
for path in paths:
 rows=list(csv.DictReader(open(path)))
 vals=[float(r['input_to_visible_capture_ms']) for r in rows if r['mode']=='warm-full-query-final-byte' and r['region_changed']=='1']
 warm.append(vals)
if len(warm)==2 and warm[0] and warm[1]:
 print(f'paired-ish warm medians: first={statistics.median(warm[0]):.3f} second={statistics.median(warm[1]):.3f} delta={statistics.median(warm[1])-statistics.median(warm[0]):.3f}')
