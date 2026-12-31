"""Make the three folder pictures for the product list page. Usage: python thumbs.py models/<product> <out_dir>"""
import os, sys
import numpy as np
from PIL import Image
P, OUT = sys.argv[1].rstrip('/'), sys.argv[2]; os.makedirs(OUT, exist_ok=True); n = 0
for v in ('angle', 'extra-1', 'front', 'detail'):
    f = f'{P}/viewer/image-{v}.jpg'
    if n == 3 or not os.path.exists(f): continue
    m = Image.open(f).convert('RGB'); w, h = m.size; a = np.asarray(m.resize((160, 160)).convert('L'), float); e = np.abs(np.diff(a, axis=0))[:, :-1]+np.abs(np.diff(a, axis=1))[:-1]
    ys = np.nonzero((e > 14).sum(1) > 3)[0]; cy = (ys.min()+ys.max())/320*h if len(ys) and v != 'detail' else h*.45       # centre the crop on the product
    span = max((ys.max()-ys.min())/160*1.12, .62) if len(ys) and v != 'detail' else .67; ch = min(h, span*h); cw = min(w, ch*480/322); ch = cw*322/480; cy = min(max(cy, ch/2), h-ch/2)
    n += 1; m.crop([int((w-cw)/2), int(cy-ch/2), int((w+cw)/2), int(cy+ch/2)]).resize((480, 322), Image.LANCZOS).save(f'{OUT}/{os.path.basename(P)}-{n}.jpg', quality=82)
