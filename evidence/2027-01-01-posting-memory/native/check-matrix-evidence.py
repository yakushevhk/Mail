#!/usr/bin/env python3
"""Verify that PNG evidence referenced by the physical matrix exists."""
import re,sys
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
print(f'referenced_pngs={len(refs)} unique={len(set(refs))} missing={len(set(missing))}')
for rel in sorted(set(missing)): print('missing',rel)
sys.exit(1 if missing else 0)
