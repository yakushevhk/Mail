#!/usr/bin/env python3
import csv,sys,statistics
path=sys.argv[1]
rows=[]
with open(path) as f:
 for r in csv.DictReader(f): rows.append(r)

def scale_key(x):
 return int(x.split(':')[-1]) if x.split(':')[-1].isdigit() else x

def rss_rows(part):
 return [int(r['rss_kb']) for r in part]

def cpu_percentages(part):
 cpu=[]
 for a,b in zip(part,part[1:]):
  dt=int(b['elapsed_seconds'])-int(a['elapsed_seconds'])
  ticks=int(b['cpu_ticks'])-int(a['cpu_ticks'])
  if dt>0: cpu.append(ticks/dt)
 return cpu

def print_part(name,part):
 if not part: return
 rss=rss_rows(part)
 threads=sorted({int(r['threads']) for r in part})
 print(f'  {name}: rss_first={rss[0]} rss_last={rss[-1]} delta={rss[-1]-rss[0]} min={min(rss)} max={max(rss)} span={max(rss)-min(rss)} threads={threads}')
 cpu=cpu_percentages(part)
 if cpu: print(f'    cpu_pct mean={statistics.mean(cpu):.4f} median={statistics.median(cpu):.4f} max={max(cpu):.4f} samples={len(cpu)}')
 if len(part)>1:
  tail=rss[max(0,len(part)-20):]
  print(f'    final_tail rss_first={tail[0]} last={tail[-1]} delta={tail[-1]-tail[0]} span={max(tail)-min(tail)} n={len(tail)}')

for scale in sorted({r['scale'] for r in rows},key=scale_key):
 rr=[r for r in rows if r['scale']==scale]
 active=[r for r in rr if r['phase']=='active']
 idle=[r for r in rr if r['phase']=='idle']
 print(f'scale={scale} samples={len(rr)} active={len(active)} idle={len(idle)}')
 print_part('active',active)
 if len(active)>2:
  warm=active[1:]
  wrss=rss_rows(warm)
  print(f'  active_post_warm: rss_first={wrss[0]} rss_last={wrss[-1]} delta={wrss[-1]-wrss[0]} min={min(wrss)} max={max(wrss)} span={max(wrss)-min(wrss)} n={len(wrss)}')
 print_part('idle',idle)
 if len(idle)>1:
  irss=rss_rows(idle)
  tail=irss[max(0,len(irss)-20):]
  print(f'  idle_tail: rss_first={tail[0]} rss_last={tail[-1]} delta={tail[-1]-tail[0]} span={max(tail)-min(tail)} n={len(tail)}')
 print_part('all',rr)
