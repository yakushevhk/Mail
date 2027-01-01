#!/usr/bin/env python3
import csv,sys,statistics
path=sys.argv[1]
rows=[]
with open(path) as f:
 for r in csv.DictReader(f): rows.append(r)
by={}
for r in rows: by.setdefault(r['binary'],[]).append(r)
for label,rr in sorted(by.items()):
 vals={k:[float(r[k]) for r in rr] for k in ('first_window_ms','rss_kb','pss_kb','threads','idle_cpu_percent')}
 print(f'{label}: n={len(rr)}')
 for k,v in vals.items():
  print(f'  {k}: median={statistics.median(v):g} mean={statistics.mean(v):.3f} min={min(v):g} max={max(v):g}')
if 'baseline' in by and 'current' in by:
 b={r['run']:r for r in by['baseline']}; c={r['run']:r for r in by['current']}
 deltas=[]; rd=[]
 for run in sorted(set(b)&set(c),key=int):
  deltas.append(float(c[run]['first_window_ms'])-float(b[run]['first_window_ms']))
  rd.append(float(c[run]['rss_kb'])-float(b[run]['rss_kb']))
 print(f'paired first_window delta: median={statistics.median(deltas):g} mean={statistics.mean(deltas):.3f} min={min(deltas):g} max={max(deltas):g}')
 print(f'paired rss delta: median={statistics.median(rd):g} mean={statistics.mean(rd):.3f} min={min(rd):g} max={max(rd):g}')
