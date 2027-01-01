#!/usr/bin/env python3
"""Evaluate exact January 1 posting-memory targets from archived CSVs.

Inputs: paired CSV paths, query proxy CSV, soak analysis text. This script does
not hide failures; it prints target comparisons for manual inclusion in docs.
"""
import csv,sys,statistics
from pathlib import Path

def rows(path):
 with open(path) as f: return list(csv.DictReader(f))

def median_current(path,field):
 return statistics.median(float(r[field]) for r in rows(path) if r['binary']=='current')

def medians(path):
 rr=rows(path)
 return {label:statistics.median(float(r['first_window_ms']) for r in rr if r['binary']==label) for label in ('baseline','current')}

root=Path(sys.argv[1])
print('paired startup target <=29 ms')
for scale in (1000,50000,100000):
 p=root/f'paired-final-{scale}-n12.csv'
 if p.exists():
  m=medians(p)
  print(f'  {scale}: baseline={m["baseline"]:g} current={m["current"]:g} verdict={"PASS" if m["current"]<=29 else "FAIL"}')
print('paired RSS targets 164668/173848/183316 KiB')
for scale,target in ((1000,164668),(50000,173848),(100000,183316)):
 p=root/f'paired-final-{scale}-n12.csv'
 if p.exists():
  v=median_current(p,'rss_kb')
  print(f'  {scale}: current={v:g} target={target} margin={target-v:g} verdict={"PASS" if v<=target else "FAIL"}')
q=root/'query-proxy-realistic.csv'
if q.exists():
 rr=[r for r in rows(q) if r['mode']=='warm-full-query-final-byte']
 vals=[float(r['input_to_visible_capture_ms']) for r in rr]
 if vals:
  med=statistics.median(vals)
  print(f'realistic input-to-visible capture median={med:.3f} target=111.739 verdict={"PASS" if med<=111.739 else "FAIL"} upper-bound proxy')
  ctrl=[float(r['input_to_visible_capture_ms']) for r in rows(q) if r['mode']=='capture-control-list-no-input']
  if ctrl: print(f'  no-input list capture control median={statistics.median(ctrl):.3f}')
