#!/usr/bin/env python3
"""Compare exact-width static before/final PNG pairs and report lossless pixel deltas."""
from pathlib import Path
from PIL import Image, ImageChops
import hashlib, re, sys
root=Path(__file__).resolve().parent
before=Path(sys.argv[1]) if len(sys.argv)>2 else root/'static-before'
final=Path(sys.argv[2]) if len(sys.argv)>2 else root/'static-final'

def split_name(path):
    m=re.fullmatch(r'(static-.+-)(\d+-(?:dark|light)\.png)', path.name)
    if not m:
        raise SystemExit(f'unrecognized static image name: {path.name}')
    return m.group(1), m.group(2)

before_files=sorted(before.glob('static-*.png'))
final_files=sorted(final.glob('static-*.png'))
if not before_files or not final_files:
    raise SystemExit('missing static image set')
final_prefix=split_name(final_files[0])[0]
rows=[]
missing=[]
for bp in before_files:
    before_prefix,suffix=split_name(bp)
    fp=final/(final_prefix+suffix)
    if not fp.exists():
        missing.append(fp.name)
        continue
    bi=Image.open(bp).convert('RGB')
    fi=Image.open(fp).convert('RGB')
    bd=hashlib.sha256(bp.read_bytes()).hexdigest()
    fd=hashlib.sha256(fp.read_bytes()).hexdigest()
    if bd==fd:
        rows.append((suffix,'identical',0,0.0,'-',bd,fd))
        continue
    if bi.size!=fi.size:
        rows.append((suffix,'dimension-mismatch',-1,100.0,f'{bi.size}!={fi.size}',bd,fd))
        continue
    diff=ImageChops.difference(bi,fi)
    bbox=diff.getbbox()
    changed=sum(1 for px in diff.getdata() if px!=(0,0,0))
    total=bi.size[0]*bi.size[1]
    rows.append((suffix,'different',changed,changed*100.0/total,str(bbox),bd,fd))
print('pair,status,changed_pixels,changed_percent,bbox,before_sha256,final_sha256')
for row in rows:
    print(','.join(str(x) for x in row))
if missing:
    print('missing_final='+','.join(missing),file=sys.stderr)
    sys.exit(1)
