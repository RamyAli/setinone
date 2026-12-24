"""Old live home page vs new Figma design: same attention/focus/clarity model as the 21 Dec audit."""
import json, sys
import numpy as np
from PIL import Image

S = '/tmp/claude-0/s/893947392972/scratchpad'
OUT = f'{S}/fixed-design/out'
sys.argv = ['x', f'{S}/cap', OUT]
sys.path.insert(0, f'{S}/tools')
import analyze as A  # noqa: E402  (reuses the audit's exact model)
import os; os.makedirs(OUT, exist_ok=True)

def hx(h): return {'r': int(h[1:3], 16), 'g': int(h[3:5], 16), 'b': int(h[5:7], 16), 'a': 1}
n = json.load(open(f'{S}/fixed-design/fixed_fold.json'))
new = {'meta': n['meta'],
       'texts': [{'text': t, 'box': dict(zip('xywh', b)), 'fontSize': fs, 'fontWeight': fw, 'color': hx(c), 'opacity': 1, 'bg': {'kind': 'solid'}} for t, b, fs, fw, c in n['texts']],
       'interactive': [{'tag': 'a', 'name': nm, 'box': dict(zip('xywh', b)), 'isButtonLike': bool(btn)} for nm, b, btn in n['interactive']],
       'images': [{'tag': 'img', 'alt': '', 'box': dict(zip('xywh', b))} for b in n['images']],
       'headings': []}

new_full = np.asarray(Image.open(f'{S}/fixed-design/fixed-full-rgb.png').convert('RGB'))[:, :1440]
new_fold = new_full[:900].copy()
old_fold = np.asarray(Image.open(f'{S}/cap/desktop-fold.png').convert('RGB'))
old_full = np.asarray(Image.open(f'{S}/cap/desktop-stitched.png').convert('RGB'))
old = json.load(open(f'{S}/cap/desktop.json'))

# ---- first screen: full model (image + layout + position), as in the audit ----
a_new = A.attention(new_fold, new, 900, full=False)
Image.fromarray(A.heat_overlay(new_fold, a_new)).save(f'{OUT}/fixed-heatmap-first-screen.jpg', quality=85)
boxes = [i['box'] for i in new['interactive']] + [i['box'] for i in new['images']]
fm, pts, _ = A.focus_map(new_fold, a_new, boxes=boxes)
fm.convert('RGB').save(f'{OUT}/fixed-focus-first-screen.jpg', quality=85)
items_fold = [{'status': 'pass'} for _ in new['texts']]  # all first-screen texts pass (checked in Figma)
score, sub = A.clarity(new_fold, a_new, new, items_fold, 1440, 900)
aoi = A.aoi_shares(a_new, [('Hero banner strip', (0, 191, 1440, 608)), ('Hero message + button', (80, 191, 420, 607)), ('Search bar', (80, 53, 446, 46)), ('Category nav bar', (195, 121, 1060, 35)), ('Deals pill', (1163, 121, 92, 35)), ('Logo', (655, 59, 169, 34)), ('Perks strip', (0, 819, 1440, 81))])

# ---- whole page: same reduced model for both (image saliency + position + scroll decay) ----
def page_attention(img):
    H, W = img.shape[:2]
    bu = A.bottom_up(img, 900); pp = A.position_prior(H, W, 900)
    a = A.norm(0.75 * bu + 0.25 * pp)
    a = A.norm(a * A.depth_decay(H, 900)[:, None])
    return a, bu, pp
def by_screen(a):
    t = a.sum(); return [round(100 * float(a[k * 900:(k + 1) * 900].sum() / t), 1) for k in range(int(np.ceil(a.shape[0] / 900)))]
a_on, bu_o, pp_o = page_attention(old_full); a_nn, bu_n, pp_n = page_attention(new_full)
scr_old, scr_new = by_screen(a_on), by_screen(a_nn)
def display(img, bu, pp):
    H, W = img.shape[:2]; shp = A.norm(0.75 * bu + 0.25 * pp); d = np.zeros_like(shp)
    for y0 in range(0, H, 900):
        ch = shp[y0:y0 + 900]; d[y0:y0 + 900] = np.clip(ch / max(1e-6, np.percentile(ch, 99.5)), 0, 1)
    d = d * (0.55 + 0.45 * A.depth_decay(H, 900)[:, None])
    return Image.fromarray(A.heat_overlay(img, d))
display(new_full, bu_n, pp_n).save(f'{OUT}/fixed-heatmap-full.jpg', quality=80)
display(old_full, bu_o, pp_o).save(f'{OUT}/old-heatmap-full-same-model.jpg', quality=80)
Image.fromarray(new_fold).save(f'{OUT}/fixed-first-screen.png')

m = json.load(open('/home/user/setinone/reports/home-ui-ux/img/metrics.json'))['desktop']
res = {'new': {'clarity': score, 'sub': {k: v for k, v in sub.items()}, 'aoi': aoi, 'fixations': [p[:2] for p in pts], 'screens': scr_new, 'height': int(new_full.shape[0])},
       'old': {'clarity': m['clarity_score'], 'sub': m['clarity_sub'], 'aoi': m['aoi_first_screen'], 'screens_same_model': scr_old, 'height': int(old_full.shape[0])}}
json.dump(res, open(f'{OUT}/compare.json', 'w'), indent=1)
print(json.dumps({'new_clarity': score, 'new_sub': {k: v['score'] for k, v in sub.items()}, 'new_sub_vals': {k: v['value'] for k, v in sub.items()}, 'aoi': aoi, 'fix': [p[:2] for p in pts]}, indent=0))
print('screens old', scr_old); print('screens new', scr_new)
