#!/usr/bin/env python3
import csv,statistics,sys,math
rows=list(csv.DictReader(open(sys.argv[1])))
changed=sum(1 for r in rows if r.get('region_changed')=='1')
print(f'visible-change rows: {changed}/{len(rows)}')
by={}
for r in rows: by.setdefault(r['binary_label'],{})[int(r['pair'])]=float(r['input_to_visible_capture_ms'])
for label in sorted(by):
 vals=sorted(by[label].values())
 p95=vals[min(len(vals)-1,math.ceil(len(vals)*.95)-1)]
 print(f'{label}: n={len(vals)} median={statistics.median(vals):.3f} p95={p95:.3f} mean={statistics.mean(vals):.3f} min={min(vals):.3f} max={max(vals):.3f}')
if 'baseline' in by and 'current' in by:
 pairs=sorted(set(by['baseline'])&set(by['current']))
 ds=[by['current'][p]-by['baseline'][p] for p in pairs]
 print(f'paired delta current-baseline: n={len(ds)} median={statistics.median(ds):.3f} mean={statistics.mean(ds):.3f} min={min(ds):.3f} max={max(ds):.3f}')
