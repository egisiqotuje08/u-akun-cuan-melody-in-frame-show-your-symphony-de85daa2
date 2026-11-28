
from PIL import Image
import numpy as np
a = np.asarray(Image.open("entry.png").convert("L")).astype(int)
dark = a < 120
# 1) staff lines: rows with a long continuous dark run between x=130..894
runs=[]
for y in range(300, 560):
    row = dark[y, 130:895]
    if row.mean() > 0.85:
        runs.append(y)
# collapse adjacent
groups=[]
for y in runs:
    if groups and y-groups[-1][-1]<=2: groups[-1].append(y)
    else: groups.append([y])
print("staff line rows:", [ (g[0], g[-1]) for g in groups ])
print("staff line count:", len(groups))
# 2) note heads: dark blobs in band, count columns with head mass at y 350..510
band = dark[350:512, 260:900]
col = band.sum(axis=0)
blobs=[]; inb=False
for i,v in enumerate(col):
    if v>=18 and not inb: start=i; inb=True
    elif v<18 and inb: blobs.append((start+260, i-1+260)); inb=False
if inb: blobs.append((start+260, len(col)-1+260))
print("note-head column blobs:", len(blobs))
for b in blobs: print("   ", b, "width", b[1]-b[0]+1)
# 3) edge safety: any ink in outer 40px
print("ink in outer 40px border:", bool(dark[:40,:].any() or dark[-40:,:].any() or dark[:,:40].any() or dark[:,-40:].any()))
# 4) ink bbox
ys,xs = np.where(dark)
print("ink bbox x", xs.min(), xs.max(), "y", ys.min(), ys.max())
