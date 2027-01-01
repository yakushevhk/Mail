#!/usr/bin/env python3
import csv,statistics,sys
path=sys.argv[1]
rows=list(csv.DictReader(open(path)))
for key in ('list_ms','search_ms','elapsed_budget_ms'):
 vals=[float(r[key]) for r in rows if r[key] != '']
 if vals:
  print(f'{key}: n={len(vals)} median={statistics.median(vals):.3f} mean={statistics.mean(vals):.3f} p95={sorted(vals)[int(len(vals)*0.95)-1]:.3f} min={min(vals):.3f} max={max(vals):.3f}')
bykey={}
for r in rows:
 if r['list_ms'] != '': bykey.setdefault(int(r['key_index']),[]).append(float(r['list_ms']))
print('per-key list_ms medians:', ' '.join(f'{k}:{statistics.median(v):.1f}' for k,v in sorted(bykey.items())))
