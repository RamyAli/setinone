import json, sys
import numpy as np
from PIL import Image
img = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
H, W = img.shape[:2]
def lin(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def lum(a):
    l = lin(np.asarray(a, float)); return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]
def ratio(a, b):
    hi, lo = np.maximum(a, b), np.minimum(a, b); return (hi + 0.05) / (lo + 0.05)
items = json.load(open(sys.argv[2]))
out = []
for (x, y, w, h), col, a, fs, fw, txt in items:
    P = 4
    X0, Y0, X1, Y1 = max(0, x - P), max(0, y - P), min(W, x + w + P), min(H, y + h + P)
    reg = img[Y0:Y1, X0:X1]; m = np.ones(reg.shape[:2], bool)
    m[max(0, y - 1 - Y0):y + h + 1 - Y0, max(0, x - 1 - X0):x + w + 1 - X0] = False
    bg = reg[m]
    fg = np.array([int(col[i:i + 2], 16) for i in (1, 3, 5)], float)
    rs = ratio(lum(fg), lum(bg))
    need = 3.0 if (fs >= 24 or (fs >= 18.66 and fw >= 700)) else 4.5
    med, p10 = float(np.median(rs)), float(np.percentile(rs, 10))
    st = 'fail' if med < need else ('borderline' if p10 < need else 'pass')
    out.append((st, round(med, 2), round(p10, 2), need, txt.replace('\n', ' '), [x, y]))
for o in out: print(o)
print({s: sum(1 for o in out if o[0] == s) for s in ('pass', 'borderline', 'fail')})
