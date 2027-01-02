#!/usr/bin/env python3
"""Summarize exact static before/after atlas differences."""
from pathlib import Path
import hashlib, sys
try:
    from PIL import Image, ImageChops
except Exception:
    Image = None
root = Path(__file__).resolve().parent
widths = [320, 390, 768, 1280, 1440, 1920]
print('width,theme,byte_identical,different_pixels,total_pixels,diff_percent,bbox')
for width in widths:
    for theme in ('dark', 'light'):
        before = root / 'static-before' / f'static-before-{width}-{theme}.png'
        after = root / 'static-after' / f'static-after-{width}-{theme}.png'
        if not before.exists() or not after.exists():
            print(f'{width},{theme},missing,,,')
            continue
        same = hashlib.sha256(before.read_bytes()).hexdigest() == hashlib.sha256(after.read_bytes()).hexdigest()
        diff_pixels = ''
        total = ''
        pct = ''
        bbox_text = ''
        if Image is not None:
            a = Image.open(before).convert('RGB')
            b = Image.open(after).convert('RGB')
            if a.size == b.size:
                diff = ImageChops.difference(a, b)
                bbox = diff.getbbox()
                if bbox:
                    bbox_text = f'{bbox[0]},{bbox[1]}-{bbox[2]},{bbox[3]}'
                    # Count pixels with any channel delta rather than only bbox area.
                    pix = diff.load()
                    total_n = a.size[0] * a.size[1]
                    n = sum(1 for y in range(a.size[1]) for x in range(a.size[0]) if pix[x, y] != (0, 0, 0))
                    diff_pixels = str(n)
                    total = str(total_n)
                    pct = f'{(100.0*n/total_n):.4f}'
                else:
                    diff_pixels = '0'
                    total = str(a.size[0] * a.size[1])
                    pct = '0.0000'
                    bbox_text = 'none'
        print(f'{width},{theme},{str(same).lower()},{diff_pixels},{total},{pct},{bbox_text}')
