#!/usr/bin/env python3
"""Locate the lowermost destructive red confirmation button in a capture.

The physical workflow drivers use this instead of hard-coding the confirmation
button y coordinate because draft-autosave status can insert/remove one row
while the slow X11 repaint is in flight. The button interior is the exact
theme destructive-fill color; text antialiasing does not disconnect the fill.
"""
import sys
from collections import deque
from PIL import Image

if len(sys.argv) != 2:
    raise SystemExit(2)
im = Image.open(sys.argv[1]).convert('RGB')
w, h = im.size
target = (34, 24, 26)
# Confirmation controls are always in the lower half. Scanning the full width
# lets one helper serve desktop composers and the narrow 320px layout.
x0, y0, x1, y1 = 0, h // 2, w, h
mask = set()
pix = im.load()
for y in range(y0, y1):
    for x in range(x0, x1):
        if pix[x, y] == target:
            mask.add((x, y))
best = None
while mask:
    seed = mask.pop()
    q = deque([seed])
    pts = [seed]
    while q:
        x, y = q.popleft()
        for nb in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if nb in mask:
                mask.remove(nb)
                q.append(nb)
                pts.append(nb)
    if len(pts) < 300:
        continue
    cx = sum(p[0] for p in pts) // len(pts)
    cy = sum(p[1] for p in pts) // len(pts)
    key = (cy, len(pts))
    if best is None or key > best[0]:
        best = (key, cx, cy)
if best is None:
    raise SystemExit(1)
print(best[1], best[2])
