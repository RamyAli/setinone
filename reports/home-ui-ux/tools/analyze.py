"""Predictive attention heatmap, focus map, WCAG contrast map and clarity score
for the setinone.ae home page captures (desktop + mobile).

Inputs (CAP dir): <dev>-stitched.png, <dev>-fold.png, <dev>.json  (from final.js)
Outputs (OUT dir): images + metrics.json

Attention model (no real user data; predictive):
  bottom-up  = spectral-residual saliency + Lab centre-surround contrast (Itti-style)
  top-down   = DOM priors: text weighted by size/weight, filled buttons/CTAs, prices/badges, search
  position   = mild centre bias + top-weighted bias inside each screen
  full page  = multiplied by a scroll-depth decay (attention falls off with each screen)
"""
import json, sys, math
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CAP, OUT = sys.argv[1], sys.argv[2]
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
try:
    ImageFont.truetype(FONT, 12)
except Exception:
    FONT = None

def font(sz):
    return ImageFont.truetype(FONT, sz) if FONT else ImageFont.load_default()

def norm(a):
    a = a.astype(np.float32); a -= a.min(); m = a.max()
    return a / m if m > 0 else a

# ---------------- colour / contrast helpers ----------------
def lin(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)

def lum(rgb):
    rgb = np.asarray(rgb, dtype=np.float64)
    l = lin(rgb)
    return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]

def ratio(l1, l2):
    hi, lo = np.maximum(l1, l2), np.minimum(l1, l2)
    return (hi + 0.05) / (lo + 0.05)

# ---------------- bottom-up saliency ----------------
def spectral_residual(gray):
    g = cv2.resize(gray, (64, max(8, int(64 * gray.shape[0] / gray.shape[1]))), interpolation=cv2.INTER_AREA).astype(np.float32)
    f = np.fft.fft2(g)
    logamp = np.log(np.abs(f) + 1e-8); phase = np.angle(f)
    resid = logamp - cv2.blur(logamp, (3, 3))
    sal = np.abs(np.fft.ifft2(np.exp(resid + 1j * phase))) ** 2
    sal = cv2.GaussianBlur(sal, (0, 0), 2.5)
    return cv2.resize(norm(sal), (gray.shape[1], gray.shape[0]), interpolation=cv2.INTER_LINEAR)

def centre_surround(img_rgb):
    lab = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    h, w = lab.shape[:2]
    out = np.zeros((h, w), np.float32)
    for c, s in ((3, 24), (6, 48)):
        sc = w / 360.0  # scale-invariant w.r.t. viewport width
        a = cv2.GaussianBlur(lab, (0, 0), c * sc); b = cv2.GaussianBlur(lab, (0, 0), s * sc)
        d = np.sqrt(((a - b) ** 2).sum(axis=2))
        out += norm(d)
    return norm(out)

def bottom_up(img_rgb, vh):
    """Compute per screen (viewport-sized chunk) so the model sees what a user sees at once."""
    h, w = img_rgb.shape[:2]
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    sal = np.zeros((h, w), np.float32); cnt = np.zeros((h, 1), np.float32)
    step = max(1, vh // 2)
    for y in range(0, max(1, h - vh + step), step):
        y2 = min(h, y + vh); y1 = max(0, y2 - vh)
        sr = spectral_residual(gray[y1:y2]); cs = centre_surround(img_rgb[y1:y2])
        sal[y1:y2] += 0.5 * sr + 0.5 * cs; cnt[y1:y2] += 1
    return norm(sal / np.maximum(cnt, 1))

# ---------------- top-down DOM priors ----------------
def rendered(img, box, color, W, H):
    """True if pixels close to the text colour actually exist in the box (filters hidden/clipped text)."""
    x0, y0 = int(max(0, box['x'])), int(max(0, box['y']))
    x1, y1 = int(min(W, box['x'] + box['w'])), int(min(H, box['y'] + box['h']))
    if x1 - x0 < 2 or y1 - y0 < 2:
        return False
    patch = img[y0:y1, x0:x1].reshape(-1, 3).astype(np.int32)
    c = np.array([color['r'], color['g'], color['b']])
    d = np.abs(patch - c).sum(axis=1)
    return (d < 70).mean() > 0.02

def dom_prior(data, img, W, H):
    m = np.zeros((H, W), np.float32)
    def add(box, wgt):
        x0, y0 = int(max(0, box['x'])), int(max(0, box['y']))
        x1, y1 = int(min(W, box['x'] + box['w'])), int(min(H, box['y'] + box['h']))
        if x1 > x0 and y1 > y0:
            m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], wgt)
    for t in data['texts']:
        b = t['box']
        if t['opacity'] < 0.1 or b['x'] < -2 or b['x'] + b['w'] > W + 2 or not t['color']:
            continue
        if not rendered(img, b, t['color'], W, H):
            continue
        wgt = (t['fontSize'] / 16.0) ** 1.1 * (1.25 if t['fontWeight'] >= 600 else 1.0)
        txt = t['text']
        if '%' in txt and len(txt) < 6: wgt *= 1.4          # discount badge
        if 'AED' in txt: wgt *= 1.2                          # price
        add(b, min(wgt, 2.2))
    for e in data['interactive']:
        b = e['box']
        if b['x'] < -2 or b['x'] + b['w'] > W + 2 or b['w'] * b['h'] < 64:
            continue
        if e['isButtonLike'] and b['w'] * b['h'] < W * 120:
            add(b, 1.2)
        if e['tag'] == 'input':
            add(b, 0.45)
    # large photos/banners attract a baseline share of attention
    for im in data['images']:
        b = im['box']
        if b['x'] < -2 or b['x'] + b['w'] > W + 2: continue
        area = b['w'] * b['h'] / float(W * min(H, 900))
        if area > 0.03:
            add(b, 0.55 if area > 0.08 else 0.35)
    sig = W / 90.0
    m = cv2.GaussianBlur(m, (0, 0), sig)
    return norm(m)

def position_prior(H, W, vh):
    yy = (np.arange(H) % vh) / vh
    xx = np.arange(W) / W
    vy = np.exp(-yy * 1.2)                                  # top of each screen gets more
    vx = np.exp(-((xx - 0.45) ** 2) / (2 * 0.35 ** 2))      # mild centre/left bias
    return norm(np.outer(vy, vx))

def depth_decay(H, vh):
    # ~55-60% of viewing time above the fold, ~75% within two screens (NN/g scroll studies)
    y = np.arange(H) / vh
    return (np.exp(-y / 1.1) * 0.92 + 0.08).astype(np.float32)

def attention(img, data, vh, full):
    H, W = img.shape[:2]
    bu = bottom_up(img, vh)
    td = dom_prior(data, img, W, H)
    pp = position_prior(H, W, vh)
    a = 0.50 * bu + 0.35 * td + 0.15 * pp
    a = norm(cv2.GaussianBlur(a, (0, 0), W / 120.0))
    if full:
        a = a * depth_decay(H, vh)[:, None]
    return norm(a)

# ---------------- rendering ----------------
def colormap(a):
    stops = np.array([[0.0, 0, 0, 255], [0.35, 0, 255, 255], [0.55, 0, 255, 0], [0.75, 255, 255, 0], [1.0, 255, 0, 0]], np.float32)
    out = np.zeros(a.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(a, stops[:, 0], stops[:, c + 1])
    return out

def heat_overlay(img, a, floor=0.18):
    a = a ** 1.3
    cm = colormap(a)
    alpha = np.clip((a - floor) / (1 - floor), 0, 1)[..., None] * 0.62
    base = img.astype(np.float32) * 0.85 + 255 * 0.15 * 0  # keep the page visible
    return np.clip(base * (1 - alpha) + cm * alpha, 0, 255).astype(np.uint8)

def peaks(a, n, radius, boxes=()):
    """Greedy fixation picking with inhibition of return: suppress a disc around each pick and
    the whole UI element (smallest DOM box) it lands on, so one wide element can't take several fixations."""
    a = a.copy(); pts = []
    yy, xx = np.ogrid[:a.shape[0], :a.shape[1]]
    for _ in range(n):
        y, x = np.unravel_index(np.argmax(a), a.shape)
        if a[y, x] <= 0.05: break
        pts.append((int(x), int(y), float(a[y, x])))
        a[(yy - y) ** 2 + (xx - x) ** 2 < radius ** 2] = 0
        hit = [b for b in boxes if b['x'] <= x <= b['x'] + b['w'] and b['y'] <= y <= b['y'] + b['h'] and b['w'] * b['h'] < 0.5 * a.size]
        if hit:
            b = min(hit, key=lambda b: b['w'] * b['h'])
            a[int(max(0, b['y'] - 10)):int(b['y'] + b['h'] + 10), int(max(0, b['x'] - 10)):int(b['x'] + b['w'] + 10)] = 0
    return pts

def focus_map(img, a, keep=0.22, n_fix=6, boxes=()):
    H, W = a.shape
    thr = np.quantile(a, 1 - keep)
    mask = cv2.GaussianBlur((a >= thr).astype(np.float32), (0, 0), W / 140.0)[..., None]
    pil = Image.fromarray(img)
    dim = np.asarray(pil.filter(ImageFilter.GaussianBlur(W / 300.0))).astype(np.float32) * 0.22
    out = img.astype(np.float32) * mask + dim * (1 - mask)
    out = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(out)
    pts = peaks(a, n_fix, radius=0.06 * (W + H), boxes=boxes)
    r = max(11, int(W / 75))
    for i, (x, y, v) in enumerate(pts, 1):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 77, 0), outline=(255, 255, 255), width=2)
        f = font(int(r * 1.1)); tw = d.textlength(str(i), font=f)
        d.text((x - tw / 2, y - r * 0.62), str(i), fill='white', font=f)
    return out, pts, float(thr)

# ---------------- contrast ----------------
def contrast_items(img, data, W, H):
    items = []
    for t in data['texts']:
        b = t['box']; c = t['color']
        if not c or t['opacity'] < 0.1 or b['x'] < -2 or b['x'] + b['w'] > W + 2 or b['y'] + b['h'] > H:
            continue
        if not rendered(img, b, c, W, H):
            continue
        P, I = 4, 1  # ring between 1px and 4px outside the text line box
        X0, Y0 = int(max(0, b['x'] - P)), int(max(0, b['y'] - P))
        X1, Y1 = int(min(W, b['x'] + b['w'] + P)), int(min(H, b['y'] + b['h'] + P))
        reg = img[Y0:Y1, X0:X1].astype(np.float64)
        msk = np.ones(reg.shape[:2], bool)
        ix0, iy0 = int(b['x'] - I) - X0, int(b['y'] - I) - Y0
        ix1, iy1 = int(b['x'] + b['w'] + I) - X0, int(b['y'] + b['h'] + I) - Y0
        msk[max(0, iy0):max(0, iy1), max(0, ix0):max(0, ix1)] = False
        bg = reg[msk]
        if len(bg) < 10:
            continue
        tc = np.array([c['r'], c['g'], c['b']], np.float64)
        a = c.get('a', 1) * t['opacity']
        kind = t['bg']['kind']
        if kind in ('solid', 'translucent'):
            # exact: CSS colours (as axe/WCAG checkers do); translucent layers are composited over the sampled pixels
            bc = t['bg']['color']; bcol = np.array([bc['r'], bc['g'], bc['b']], np.float64)
            if kind == 'translucent':
                bcol = bc['a'] * bcol + (1 - bc['a']) * np.median(bg, axis=0)
            tcol = a * tc + (1 - a) * bcol if a < 0.99 else tc
            med = p10 = float(ratio(lum(tcol), lum(bcol)))
            over_image = False
        else:
            tcol = a * tc + (1 - a) * np.median(bg, axis=0) if a < 0.99 else tc
            rs = ratio(lum(tcol), lum(bg))
            med, p10 = float(np.median(rs)), float(np.percentile(rs, 10))
            over_image = True
        large = t['fontSize'] >= 24 or (t['fontSize'] >= 18.66 and t['fontWeight'] >= 700)
        need = 3.0 if large else 4.5
        if med < need:
            status = 'fail'
        elif over_image and p10 < need:
            status = 'borderline'
        else:
            status = 'pass'
        items.append(dict(text=t['text'], box=b, fontSize=t['fontSize'], fontWeight=t['fontWeight'], color=[int(v) for v in tcol],
                          median=round(med, 2), p10=round(p10, 2), need=need, status=status, bgKind=t['bg']['kind']))
    return items

def contrast_overlay(img, items, y0=0, y1=None, label_fails=True):
    y1 = y1 or img.shape[0]
    base = Image.fromarray((img.astype(np.float32) * 0.45 + 255 * 0.55).astype(np.uint8))  # fade page
    base.paste(Image.fromarray(img[0:1]).resize((1, 1)), (0, 0))
    ov = Image.new('RGBA', base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    col = {'pass': (22, 163, 74), 'borderline': (245, 158, 11), 'fail': (220, 38, 38)}
    for it in items:
        b = it['box']
        if b['y'] + b['h'] < y0 or b['y'] > y1: continue
        c = col[it['status']]
        d.rectangle([b['x'] - 2, b['y'] - 2, b['x'] + b['w'] + 2, b['y'] + b['h'] + 2], fill=c + (70,), outline=c + (255,), width=2)
    out = Image.alpha_composite(base.convert('RGBA'), ov)
    # put the real text back on top so it stays readable
    d2 = ImageDraw.Draw(out)
    if label_fails:
        f = font(11)
        for it in items:
            b = it['box']
            if it['status'] == 'pass' or b['y'] + b['h'] < y0 or b['y'] > y1: continue
            s = f"{it['median']:.1f}:1"
            tw = d2.textlength(s, font=f)
            x, y = b['x'] + b['w'] + 4, b['y'] + b['h'] / 2 - 7
            if x + tw > out.size[0]: x = b['x'] - tw - 6
            d2.rectangle([x - 2, y - 1, x + tw + 2, y + 13], fill=col[it['status']] + (255,))
            d2.text((x, y), s, fill='white', font=f)
    return out.convert('RGB').crop((0, y0, out.size[0], y1))

# ---------------- clarity ----------------
def lerp_score(v, good, bad):
    """100 at `good`, 0 at `bad`, linear between (works for either direction)."""
    t = (v - bad) / (good - bad)
    return float(np.clip(t, 0, 1) * 100)

def clarity(fold_img, a_fold, data, items_fold, vw, vh):
    gray = cv2.cvtColor(fold_img, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray, 80, 180)
    edge_density = float((edges > 0).mean())
    # colourfulness (Hasler & Suesstrunk)
    r, g, b = [fold_img[..., i].astype(np.float32) for i in range(3)]
    rg, yb = r - g, 0.5 * (r + g) - b
    colorfulness = float(np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2))
    # attention concentration: share of attention mass in the top 10% of pixels
    flat = np.sort(a_fold.ravel())[::-1]
    top10 = float(flat[: len(flat) // 10].sum() / flat.sum())
    # competing targets in the first screen
    seen = set(); n_targets = 0
    for e in data['interactive']:
        bx = e['box']
        if bx['y'] < vh and bx['y'] + bx['h'] > 0 and bx['x'] >= 0 and bx['x'] + bx['w'] <= vw and bx['w'] * bx['h'] >= 100:
            k = (round(bx['x'] / 8), round(bx['y'] / 8))
            if k not in seen:
                seen.add(k); n_targets += 1
    # headline / value proposition in first screen
    fold_texts = [t for t in data['texts'] if t['box']['y'] < vh and t['box']['x'] >= 0 and t['box']['x'] + t['box']['w'] <= vw and t['opacity'] > 0.1]
    largest = max([t['fontSize'] for t in fold_texts], default=0)
    has_h1 = data['meta']['h1Count'] > 0
    big_banner = any(i['box']['y'] < vh * 0.6 and i['box']['w'] * i['box']['h'] > 0.12 * vw * vh and i['box']['x'] >= 0 and i['box']['x'] + i['box']['w'] <= vw for i in data['images'])
    if largest >= 28 and has_h1: headline = 100
    elif largest >= 28: headline = 60
    elif largest >= 20: headline = 40
    elif big_banner: headline = 30   # message exists only as text baked into banner images
    else: headline = 0
    # legibility
    passed = sum(1 for i in items_fold if i['status'] == 'pass')
    legib = 100.0 * passed / max(1, len(items_fold))
    small = sum(1 for t in fold_texts if t['fontSize'] < 12)
    legib = max(0.0, legib - 5 * small)
    sub = {
        'visual_complexity': dict(value=round(edge_density * 100, 2), unit='% edge pixels', score=lerp_score(edge_density, 0.04, 0.16), weight=0.25),
        'attention_focus': dict(value=round(top10 * 100, 1), unit='% of attention in top 10% of area', score=lerp_score(top10, 0.40, 0.18), weight=0.20),
        'competing_targets': dict(value=n_targets, unit='clickable targets in first screen', score=lerp_score(n_targets, 12, 60), weight=0.15),
        'headline_clarity': dict(value=largest, unit='px largest live text in first screen' + ('' if has_h1 else ', no H1') + ('; message only inside banner images' if (largest < 20 and big_banner) else ''), score=float(headline), weight=0.20),
        'text_legibility': dict(value=round(100.0 * passed / max(1, len(items_fold)), 1), unit=f'% of {len(items_fold)} text items pass WCAG AA; {small} under 12px', score=legib, weight=0.20),
        'colorfulness_info': dict(value=round(colorfulness, 1), unit='Hasler-Suesstrunk (informational)', score=None, weight=0),
    }
    total = sum(v['score'] * v['weight'] for v in sub.values() if v['score'] is not None)
    for v in sub.values():
        if v['score'] is not None: v['score'] = round(v['score'])
    return round(total), sub

# ---------------- areas of interest ----------------
def aoi_shares(a, boxes):
    tot = a.sum(); out = []
    for name, (x, y, w, h) in boxes:
        x0, y0, x1, y1 = int(max(0, x)), int(max(0, y)), int(min(a.shape[1], x + w)), int(min(a.shape[0], y + h))
        s = a[y0:y1, x0:x1].sum() / tot if x1 > x0 and y1 > y0 else 0
        area = (x1 - x0) * (y1 - y0) / a.size
        out.append(dict(name=name, attention=round(100 * float(s), 1), area=round(100 * area, 1)))
    return out

def find_box(data, pred, kind='interactive'):
    for e in data[kind]:
        if pred(e): return e['box']
    return None

def main():
    metrics = {}
    for dev in ['desktop', 'mobile']:
        data = json.load(open(f'{CAP}/{dev}.json'))
        vw, vh = data['meta']['vw'], data['meta']['vh']
        full = np.asarray(Image.open(f'{CAP}/{dev}-stitched.png').convert('RGB'))
        fold_first = np.asarray(Image.open(f'{CAP}/{dev}-fold.png').convert('RGB'))  # as first seen (popups etc.)
        H, W = full.shape[:2]
        fold = full[:vh].copy()

        a_full = attention(full, data, vh, full=True)          # with scroll-depth decay: used for the numbers
        a_shape = attention(full, data, vh, full=False)        # no decay: where attention goes within each screen
        # display: scale each screen to its own 99th percentile (what a scrolling visitor sees), then soft fade with depth
        a_disp = np.zeros_like(a_shape)
        for y0 in range(0, H, vh):
            ch = a_shape[y0:y0 + vh]
            a_disp[y0:y0 + vh] = np.clip(ch / max(1e-6, np.percentile(ch, 99.5)), 0, 1)
        a_disp = cv2.GaussianBlur(a_disp, (0, 0), W / 200.0)  # hide screen seams
        a_disp = a_disp * (0.55 + 0.45 * depth_decay(H, vh)[:, None])
        a_fold = attention(fold, data, vh, full=False)
        a_first = attention(fold_first, data, vh, full=False)  # DOM boxes ~ same; image includes banner/popup

        Image.fromarray(heat_overlay(fold_first, a_first)).save(f'{OUT}/heatmap-{dev}-first-screen.png')
        hf = Image.fromarray(heat_overlay(full, a_disp))
        hf.save(f'{OUT}/heatmap-{dev}-full.jpg', quality=82)
        boxes = [e['box'] for e in data['interactive'] if e['box']['y'] < vh and e['box']['x'] >= 0 and e['box']['x'] + e['box']['w'] <= W] + \
                [i['box'] for i in data['images'] if i['box']['y'] < vh and i['box']['x'] >= 0 and i['box']['x'] + i['box']['w'] <= W]
        fm, pts, _ = focus_map(fold_first, a_first, boxes=boxes)
        fm.save(f'{OUT}/focus-{dev}-first-screen.png')

        items = contrast_items(full, data, W, H)
        items_fold = [i for i in items if i['box']['y'] < vh]
        contrast_overlay(full, items, 0, vh).save(f'{OUT}/contrast-{dev}-first-screen.png')
        contrast_overlay(full, items, 0, H, label_fails=True).save(f'{OUT}/contrast-{dev}-full.jpg', quality=82)

        score, sub = clarity(fold, a_fold, data, items_fold, vw, vh)

        # per-section attention (full page, with scroll decay)
        secs = []
        heads = sorted([h for h in data['headings'] if h['level'] <= 2 and len(h['text']) < 40 and not any(ch.isdigit() for ch in h['text'][-6:])], key=lambda h: h['y'])
        # screen-by-screen attention share
        screens = []
        tot = a_full.sum()
        for k in range(0, int(math.ceil(H / vh))):
            s = a_full[k * vh:(k + 1) * vh].sum() / tot
            screens.append(round(100 * float(s), 1))

        # AOIs on the first screen
        aoi = []
        def ib(pred):
            return find_box(data, pred)
        cand = []
        if dev == 'desktop':
            sb = ib(lambda e: e['tag'] == 'input'); cand.append(('Search bar', sb))
            cand.append(('Logo', ib(lambda e: e['tag'] == 'a' and 0 <= e['box']['x'] < 300 and e['box']['y'] < 80 and e['box']['w'] > 100)))
            cand.append(('Deals pill', ib(lambda e: e['name'].strip().lower() == 'deals')))
            nav = [e['box'] for e in data['interactive'] if 80 < e['box']['y'] < 125 and e['box']['h'] < 50 and e['box']['x'] >= 0]
            if nav:
                x0 = min(b['x'] for b in nav); x1 = max(b['x'] + b['w'] for b in nav)
                cand.append(('Category nav bar', dict(x=x0, y=min(b['y'] for b in nav), w=x1 - x0, h=max(b['h'] for b in nav))))
            cand.append(('Hero banner strip', dict(x=0, y=139, w=W, h=280)))
            cand.append(('Category tiles row', dict(x=0, y=430, w=W, h=230)))
            cand.append(('Collection grid (below)', dict(x=0, y=680, w=W, h=vh - 680)))
        else:
            cand.append(('App download banner', dict(x=5, y=68, w=380, h=68)))
            cand.append(('Logo + header icons', dict(x=0, y=0, w=W, h=66)))
            cand.append(('Hero banner', dict(x=15, y=136, w=360, h=178)))
            cand.append(('Category tiles row', dict(x=0, y=330, w=W, h=150)))
            cand.append(('Collection grid (below)', dict(x=0, y=520, w=W, h=vh - 520)))
        aoi = aoi_shares(a_first, [(n, (b['x'], b['y'], b['w'], b['h'])) for n, b in cand if b])

        # accessibility / UX facts from DOM
        unnamed = [e for e in data['interactive'] if not e['name'] and e['box']['x'] >= 0 and e['box']['x'] + e['box']['w'] <= W and e['box']['w'] > 4]
        small_targets = [e for e in data['interactive'] if 0 < e['box']['w'] < 24 or 0 < e['box']['h'] < 24]
        small_targets = [e for e in small_targets if e['box']['x'] >= 0 and e['box']['x'] + e['box']['w'] <= W and e['box']['w'] > 2]
        under44 = [e for e in data['interactive'] if e['box']['x'] >= 0 and e['box']['x'] + e['box']['w'] <= W and e['box']['w'] > 2 and (e['box']['w'] < 44 or e['box']['h'] < 44)]
        img_noalt = [i for i in data['images'] if i['tag'] == 'img' and not i['alt'] and i['box']['x'] >= 0 and i['box']['x'] + i['box']['w'] <= W]
        fails = sorted([i for i in items if i['status'] != 'pass'], key=lambda i: i['median'])
        fonts = sorted(set(round(t['fontSize']) for t in data['texts'] if t['opacity'] > 0.1))
        families = sorted(set(t['fontFamily'] for t in data['texts']))

        metrics[dev] = dict(
            viewport=[vw, vh], page_height=H, screens=round(H / vh, 1),
            clarity_score=score, clarity_sub=sub,
            fixations=[dict(order=i + 1, x=p[0], y=p[1]) for i, p in enumerate(pts)],
            aoi_first_screen=aoi, attention_by_screen=screens,
            contrast=dict(total=len(items), passed=sum(1 for i in items if i['status'] == 'pass'),
                          borderline=sum(1 for i in items if i['status'] == 'borderline'),
                          failed=sum(1 for i in items if i['status'] == 'fail'),
                          first_screen=dict(total=len(items_fold), passed=sum(1 for i in items_fold if i['status'] == 'pass')),
                          worst=[dict(text=i['text'][:50], median=i['median'], p10=i['p10'], need=i['need'], color=i['color'], fs=i['fontSize'], y=round(i['box']['y']), bg=i['bgKind']) for i in fails[:40]]),
            a11y=dict(unnamed_links_buttons=len(unnamed), unnamed_examples=[dict(tag=e['tag'], w=round(e['box']['w']), h=round(e['box']['h']), y=round(e['box']['y'])) for e in unnamed[:12]],
                      targets_under_24px=len(small_targets), targets_under_44px=len(under44), interactive_total=len(data['interactive']),
                      small_examples=[dict(name=e['name'][:30], w=round(e['box']['w']), h=round(e['box']['h']), y=round(e['box']['y'])) for e in small_targets[:15]],
                      images_without_alt=len(img_noalt), images_total=len([i for i in data['images'] if i['tag'] == 'img']),
                      h1=data['meta']['h1Count'], h2=sum(1 for h in data['headings'] if h['level'] == 2)),
            type=dict(sizes=fonts, families=families),
        )
        print(dev, 'clarity', score, {k: v['score'] for k, v in sub.items()}, 'contrast', metrics[dev]['contrast']['passed'], '/', len(items))
    json.dump(metrics, open(f'{OUT}/metrics.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
