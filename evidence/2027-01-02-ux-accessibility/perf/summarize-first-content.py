#!/usr/bin/env python3
import csv,statistics,sys
for path in sys.argv[1:]:
 rows=list(csv.DictReader(open(path)))
 b=[r for r in rows if r['binary']=='baseline']
 c=[r for r in rows if r['binary']=='current']
 bv=[float(r['content_ms']) for r in b]
 cv=[float(r['content_ms']) for r in c]
 ratios=[]
 deltas=[]
 for br,cr in zip(b,c):
  if br['run']==cr['run']:
   bb=float(br['content_ms']);cc=float(cr['content_ms'])
   deltas.append(cc-bb)
   ratios.append((bb-cc)*100.0/bb)
 print(path)
 print(f'  baseline median={statistics.median(bv):.3f} mean={statistics.mean(bv):.3f} min={min(bv):.3f} max={max(bv):.3f}')
 print(f'  current  median={statistics.median(cv):.3f} mean={statistics.mean(cv):.3f} min={min(cv):.3f} max={max(cv):.3f}')
 print(f'  reduction median-of-medians={100*(statistics.median(bv)-statistics.median(cv))/statistics.median(bv):.2f}% mean={100*(statistics.mean(bv)-statistics.mean(cv))/statistics.mean(bv):.2f}% paired-ratio-median={statistics.median(ratios):.2f}% paired-ratio-mean={statistics.mean(ratios):.2f}% improved={sum(x>0 for x in ratios)}/{len(ratios)}')
 print(f'  paired delta median={statistics.median(deltas):.3f} mean={statistics.mean(deltas):.3f} min={min(deltas):.3f} max={max(deltas):.3f}')
