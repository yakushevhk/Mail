#!/usr/bin/env python3
import csv,statistics,sys
path=sys.argv[1]
rows=list(csv.DictReader(open(path)))
by={}
for r in rows: by.setdefault(r['binary'],[]).append(r)
def nums(rows,key): return [float(r[key]) for r in rows if r[key] != '']
def summarize(label,values):
 if not values: return f'  {label}: no data'
 ordered=sorted(values)
 p95=ordered[int((len(ordered)-1)*0.95)]
 return f'  {label}: n={len(values)} median={statistics.median(values):.3f} p95={p95:.3f} mean={statistics.mean(values):.3f} min={min(values):.3f} max={max(values):.3f}'
for label,rr in sorted(by.items()):
 print(f'{label}: n={len(rr)}')
 for key in ('spawn_ms','window_ms','content_ms','window_utime','window_stime','content_utime','content_stime','window_minflt','window_majflt','content_minflt','content_majflt','window_rss_kb','content_rss_kb','final_rss_kb','window_threads','content_threads','final_threads','final_majflt'):
  print(summarize(key,nums(rr,key)))
if 'baseline' in by and 'current' in by:
 b={r['run']:r for r in by['baseline']}; c={r['run']:r for r in by['current']}
 for key in ('window_ms','content_ms','final_rss_kb'):
  ds=[]
  for run in sorted(set(b)&set(c),key=int):
   if b[run][key] != '' and c[run][key] != '': ds.append(float(c[run][key])-float(b[run][key]))
  if ds: print(f'paired {key} delta: n={len(ds)} median={statistics.median(ds):.3f} mean={statistics.mean(ds):.3f} min={min(ds):.3f} max={max(ds):.3f}')
