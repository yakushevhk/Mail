#!/usr/bin/env python3
"""Verify that PNG evidence referenced by the physical matrix exists and is not an invalid black capture."""
import re,sys,warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
from pathlib import Path
root=Path(__file__).resolve().parent
text=(root/'physical/matrix.md').read_text()
refroot=root/'physical'
missing=[]
refs=[]
for m in re.finditer(r'`(\.\./[^`]+\.png)`',text):
 rel=m.group(1)
 refs.append(rel)
 if not (refroot/rel).resolve().exists(): missing.append(rel)
black=[]
try:
 from PIL import Image
 for rel in sorted(set(refs)):
  path=(refroot/rel).resolve()
  if not path.exists(): continue
  im=Image.open(path).convert('RGB')
  w,h=im.size
  step=max(1,(w*h)//20000)
  data=list(im.getdata())[::step]
  if max(max(p) for p in data) < 10 or len(set(data)) < 3:
   black.append(rel)
except ImportError:
 print('warning=Pillow unavailable; black-capture check skipped')
print(f'referenced_pngs={len(refs)} unique={len(set(refs))} missing={len(set(missing))} black={len(black)}')
for rel in sorted(set(missing)): print('missing',rel)
for rel in black: print('black',rel)
sys.exit(1 if missing or black else 0)
