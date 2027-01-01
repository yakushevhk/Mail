#!/usr/bin/env python3
import csv,sys,statistics
path=sys.argv[1]
rows=[]
with open(path) as f:
 for r in csv.DictReader(f): rows.append(r)
for scale in sorted({r['scale'] for r in rows},key=int):
 rr=[r for r in rows if r['scale']==scale]
 active=[r for r in rr if r['phase']=='active']
 idle=[r for r in rr if r['phase']=='idle']
 print(f'scale={scale} samples={len(rr)} active={len(active)} idle={len(idle)}')
 for name,part in [('active',active),('idle',idle),('all',rr)]:
  if not part: continue
  rss=[int(r['rss_kb']) for r in part]
  threads=sorted({int(r['threads']) for r in part})
  cpu=[]
  for a,b in zip(part,part[1:]):
   dt=int(b['elapsed_seconds'])-int(a['elapsed_seconds'])
   ticks=int(b['cpu_ticks'])-int(a['cpu_ticks'])
   if dt>0: cpu.append(100.0*ticks/(100.0*dt))
  print(f'  {name}: rss_first={rss[0]} rss_last={rss[-1]} delta={rss[-1]-rss[0]} min={min(rss)} max={max(rss)} span={max(rss)-min(rss)} threads={threads}')
  if cpu: print(f'    cpu_pct mean={statistics.mean(cpu):.4f} median={statistics.median(cpu):.4f} max={max(cpu):.4f} samples={len(cpu)}')
  if len(part)>1:
   end=max(0,len(part)-20)
   tail=rss[end:]
   if tail: print(f'    final_tail rss_first={tail[0]} last={tail[-1]} span={max(tail)-min(tail)} n={len(tail)}')
