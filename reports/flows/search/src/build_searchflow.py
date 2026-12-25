"""User flow: search → product / bag, with scenarios and design coverage (team's Search section). HTML for Figma."""
import base64
S = '/tmp/claude-0/s/893947392972/scratchpad'
F = f'{S}/figma/fonts'
G, INK, MUT, LINE, RUST, AMB, BLUE = '#13322b', '#0f1f1b', '#4f5a55', '#dfe4e0', '#b54b26', '#9a5b00', '#2e5aa8'
NW, NH = 290, 104
COLX = [60 + i * 370 for i in range(7)]
STAGES = ["Start a search", "Typing", "Results found?", "Results page", "Refine", "Act on a result", "Next step"]
M = 620
N = {
 'E2': (0, M - 420, 'p', 'Search with a photo', 'Camera button in the search bar', 'Button only'),
 'E1': (0, M, 'd', 'Tap the search bar', 'Header on desktop and mobile', 'Search results frames (header)'),
 'E3': (0, M + 220, 'd', 'Arrive from Google or an ad', 'Lands on a results page with an intro text', 'Search results – sofa'),
 'P1': (1, M - 420, 'n', 'Take or upload a photo', 'Camera, gallery, crop to the item', ''),
 'T1': (1, M - 200, 'n', 'Recent and trending searches', 'Shown when the field is empty', ''),
 'T2': (1, M, 'n', 'Suggestions while typing', 'Searches, categories, brands, products with photos', ''),
 'T3': (1, M + 220, 'n', 'Spelling fix', '“Did you mean sofa?” for typos and Arabic', ''),
 'Q1': (2, M, 'q', 'Any results?', '', ''),
 'R0': (2, M + 220, 'n', 'No results', 'Spelling tips, popular categories, WhatsApp help', ''),
 'P2': (3, M - 420, 'n', 'Similar items for the photo', 'Visually similar products', ''),
 'R2': (3, M - 200, 'd', 'Narrow with category chips', 'L-Shaped, Corner, Modular … and “Also in Sofas”', 'Search results – sofa'),
 'R1': (3, M, 'd', 'Results page', '“888 results for sofa”, grid, badges, 24/48 hrs, promo tile', 'Search results – sofa (desktop B, mobile)'),
 'R3': (3, M + 220, 'n', 'Scroll and load more', 'Load more or pages; Back keeps the place', ''),
 'F4': (4, M - 420, 'p', 'Sort', '“Sort by: Relevance” shown; options menu missing', 'Control only'),
 'F1': (4, M - 200, 'd', 'Filters on desktop', 'Sidebar: brand, category, colour, price, material …', 'Search results – sofa · all filters open'),
 'F2': (4, M + 220, 'd', 'Filters on mobile', 'Full-screen sheet, Clear all, Show results', 'Search filters open / all sections open – mobile'),
 'F3': (4, M + 440, 'p', 'Applied filters and count', 'Chips to remove, “Show 42 results”; not shown yet', 'Show results button only'),
 'F5': (4, M + 660, 'n', 'Filters give 0 results', 'Suggest removing the last filter', ''),
 'A3': (5, M - 200, 'd', 'Pick a colour on the card', 'Swatches switch the photo', 'Search card – mobile; card “Show colours”'),
 'A1': (5, M, 'd', 'Open a product', 'Tap the photo or the name', 'Search results – sofa'),
 'A2': (5, M + 220, 'd', 'Add to cart from the card', 'Quantity controls; trash at 1; 24hrs label', 'Search card; product card component'),
 'A4': (5, M + 440, 'p', 'Save to wishlist', 'Icon on the card; saved message and wishlist page missing', 'Icon only'),
 'A5': (5, M + 660, 'n', 'Quick add needs options', 'Ask for size or colour before adding', ''),
 'N3': (6, M - 200, 'p', 'Category page', 'Opened from a category chip', 'Not in the Search section'),
 'N1': (6, M, 'd', 'Product page', 'Choose options, Add to cart', '1 · Product page; Product page · variants'),
 'N2': (6, M + 220, 'd', 'Bag drawer', 'Continues in the cart → order flow', 'Cart-Bag · bag drawer'),
 'N4': (6, M + 440, 'n', 'Wishlist', 'Saved items page', ''),
}
MAIN = ['E1', 'T2', 'Q1', 'R1', 'A1', 'N1']
def box(k):
    c, y, kind, *_ = N[k]
    return COLX[c], y, NW, (88 if kind == 'q' else NH)
def A(k, s):
    x, y, w, h = box(k)
    return {'l': (x, y + h / 2), 'r': (x + w, y + h / 2), 't': (x + w / 2, y), 'b': (x + w / 2, y + h)}[s]
E = []
def e(a, b, st='br', lab='', r='h'): E.append((a, b, st, lab, r))
for a, b in zip(MAIN, MAIN[1:]):
    e(a, b, 'main', {'E1': 'type', 'T2': 'Enter or pick', 'Q1': 'Yes', 'R1': 'open', 'A1': ''}.get(a, ''))
e('E1', 'T1', 'br', 'empty field'); e('T1', 'T2', 'br', '', 'v'); e('T2', 'T3', 'br', 'typo', 'v'); e('T3', 'R1', 'br', 'corrected results', 'join')
e('E3', 'R1', 'cov', 'landing page', 'landing')
e('Q1', 'R0', 'br', 'No', 'v'); e('R0', 'T2', 'back', 'try again', 'backT2')
e('E2', 'P1', 'br'); e('P1', 'P2', 'br'); e('P2', 'A1', 'br', '', 'photo')
e('R1', 'R2', 'br', '', 'v'); e('R1', 'R3', 'br', 'scroll', 'v'); e('R2', 'N3', 'br', 'category chip', 'chip')
for k in ['F4', 'F1', 'F2']: e('R1', k, 'br', '', 'busF')
e('F2', 'F3', 'br', '', 'v'); e('F3', 'F5', 'br', '', 'v')
for k in ['A3', 'A2', 'A4', 'A5']: e('R1', k, 'br', '', 'busA')
e('A2', 'N2', 'cov', 'Add to cart'); e('A4', 'N4', 'br'); e('A5', 'N1', 'br', 'choose options', 'a5')
COL = {'main': G, 'cov': '#1f7a4f', 'br': '#8a948f', 'back': RUST}
def route(a, b, r):
    if r == 'v':
        ay, by = box(a)[1], box(b)[1]
        (x1, y1), (x2, y2) = (A(a, 'b'), A(b, 't')) if by > ay else (A(a, 't'), A(b, 'b'))
        return f'M{x1} {y1} V{y2}', (x2, y2), 'down' if by > ay else 'up'
    if r == 'landing':
        x1, y1 = A(a, 'r'); xb, yb, wb, hb = box(b); lane = M + 160; xl = xb - 26
        return f'M{x1} {y1} H{x1 + 26} V{lane} H{xl} V{yb + 80} H{xb}', (xb, yb + 80), 'right'
    if r == 'join':
        x1, y1 = A(a, 't'); x1 += 80; xb, yb, wb, hb = box(b); lane = M + 160; xl = xb - 26
        return f'M{x1} {y1} V{lane} H{xl} V{yb + 80} H{xb}', (xb, yb + 80), 'right'
    if r == 'backT2':
        x1, y1 = A(a, 'l'); xb, yb, wb, hb = box(b); xl = COLX[2] - 26
        return f'M{x1} {y1} H{xl} V{yb + 80} H{xb + wb}', (xb + wb, yb + 80), 'left'
    if r == 'photo':
        x1, y1 = A(a, 't'); xb, yb, wb, hb = box(b); top = 96; xl = COLX[5] - 26
        return f'M{x1} {y1} V{top} H{xl} V{yb + 24} H{xb}', (xb, yb + 24), 'right'
    if r == 'chip':
        x1, y1 = A(a, 't'); xb, yb, wb, hb = box(b); lane = M - 254; xl = COLX[6] - 26
        x1 += 60
        return f'M{x1} {y1} V{lane} H{xl} V{yb + hb / 2} H{xb}', (xb, yb + hb / 2), 'right'
    if r in ('busF', 'busA'):
        x1, y1 = A(a, 'r'); xb, yb, wb, hb = box(b); xl = COLX[4 if r == 'busF' else 5] - 26; y1 += (-28 if r == 'busF' else 28)
        return f'M{x1} {y1} H{xl} V{yb + hb / 2} H{xb}', (xb, yb + hb / 2), 'right'
    if r == 'a5':
        x1, y1 = A(a, 'r'); xb, yb, wb, hb = box(b); xl = COLX[6] - 30
        return f'M{x1} {y1} H{xl} V{yb + hb - 18} H{xb}', (xb, yb + hb - 18), 'right'
    x1, y1 = A(a, 'r'); x2, y2 = A(b, 'l')
    if abs(y1 - y2) < 1: return f'M{x1} {y1} H{x2}', (x2, y2), 'right'
    mx = (x1 + x2) / 2
    return f'M{x1} {y1} H{mx} V{y2} H{x2}', (x2, y2), 'right'
def head(p, d, c):
    x, y = p; s = 7
    return f'<polygon points="' + {'right': f'{x},{y} {x-2*s},{y-s} {x-2*s},{y+s}', 'left': f'{x},{y} {x+2*s},{y-s} {x+2*s},{y+s}', 'down': f'{x},{y} {x-s},{y-2*s} {x+s},{y-2*s}', 'up': f'{x},{y} {x-s},{y+2*s} {x+s},{y+2*s}'}[d] + f'" fill="{c}"/>'
W, H = 60 + 7 * 370, 1420
svg = [f'<svg class="edges" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
labs = []
for a, b, st, lab, r in E:
    d, end, dr = route(a, b, r); c = COL[st]; w = 5 if st == 'main' else (3 if st in ('cov', 'back') else 2)
    dash = ' stroke-dasharray="8 6"' if st == 'back' else ''
    svg.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"{dash}/>{head(end, dr, c)}')
    if lab:
        if r == 'v':
            ay, by = box(a)[1], box(b)[1]; x = A(a, 'b')[0] + 8
            y = (A(a, 'b')[1] + A(b, 't')[1]) / 2 - 11 if by > ay else (A(a, 't')[1] + A(b, 'b')[1]) / 2 - 11
            if a == 'Q1': y -= 46
        elif r == 'landing': x, y = COLX[1] + 40, M + 134
        elif r == 'backT2': x, y = COLX[1] + NW + 8, M + 92
        elif r == 'join': x, y = COLX[2] + 150, M + 168
        elif r == 'chip': x, y = COLX[4] + 40, M - 280
        elif r == 'a5': x, y = COLX[5] + NW + 4, box('A5')[1] + 24
        else: x, y = A(a, 'r')[0] + 4, A(a, 'r')[1] - 28
        labs.append(f'<div class="el {st}" style="left:{x}px;top:{y}px">{lab}</div>')
svg.append('</svg>')
nodes = []
for k, (c, y, kind, t, sub, tag) in N.items():
    x, y, w, h = box(k)
    tg = {'d': f'<em class="tg d">Designed · {tag}</em>', 'p': f'<em class="tg p">Partly · {tag}</em>', 'n': '<em class="tg n">Not designed</em>', 'q': ''}[kind]
    nodes.append(f'<div class="nd {kind}{" onmain" if k in MAIN else ""}" style="left:{x}px;top:{y}px;width:{w}px;min-height:{h}px"><b>{t}</b>{f"<span>{sub}</span>" if sub else ""}{tg}</div>')
stages = ''.join(f'<div class="stg" style="left:{COLX[i]}px"><i>{i + 1}</i>{s}</div>' for i, s in enumerate(STAGES))
lanes = ''.join(f'<div class="lane" style="left:{COLX[i] - 40}px"></div>' for i in range(1, 7))
legend = '<div class="leg"><span><i class="sw d"></i>Designed (frame named)</span><span><i class="sw p"></i>Partly designed</span><span><i class="sw n"></i>Not designed yet</span><span><i class="sw q"></i>Decision</span><span><i class="ln main"></i>Main flow (designed)</span><span><i class="ln cov"></i>Other designed path</span><span><i class="ln br"></i>Other path</span><span><i class="ln back"></i>Back / try again</span></div>'
SC = [
 ("S1", "Search a word and see results", "Search bar → Enter → results (“888 results for sofa”)", "d"),
 ("S2", "Filter results on desktop", "Sidebar: brand, category, colour, price, material …", "d"),
 ("S3", "Filter results on mobile", "Filters sheet → Clear all / Show results", "d"),
 ("S4", "Narrow with category chips", "L-Shaped, Corner, Modular … and “Also in Sofas”", "d"),
 ("S5", "Pick a colour on a result card", "Swatches switch the photo", "d"),
 ("S6", "Add to cart from the results", "Card → Add to cart → quantity (trash at 1) → bag drawer", "d"),
 ("S7", "Open a product from the results", "Card → product page", "d"),
 ("S8", "Arrive from Google or an ad", "Results page with an intro text", "d"),
 ("S9", "Sort results", "“Sort by: Relevance” control designed; options menu not", "p"),
 ("S10", "See and remove applied filters", "Chips and “Show 42 results” count not designed", "p"),
 ("S11", "Save a result to the wishlist", "Icon designed; saved message and wishlist page not", "p"),
 ("S12", "Search with a photo", "Camera button designed; capture, crop and similar results not", "p"),
 ("S13", "Suggestions while typing", "Searches, categories, brands, products with photos", "n"),
 ("S14", "Recent and trending searches", "Shown when the search field is empty", "n"),
 ("S15", "No results or a spelling mistake", "“Did you mean …”, popular categories, help", "n"),
 ("S16", "Filters leave 0 results", "Suggest removing the last filter", "n"),
 ("S17", "Load more and come back to the same place", "Load more or pages; Back keeps scroll and filters", "n"),
 ("S18", "Quick add for products with options", "Ask for size or colour before adding to cart", "n"),
 ("S19", "Search in Arabic", "Arabic queries, right-to-left results page", "n"),
]
lab = {'d': 'Designed', 'p': 'Partly', 'n': 'Not designed'}
rows = ''.join(f'<tr><td class="sid">{a}</td><td><b>{b}</b></td><td>{c}</td><td><span class="pill {k}">{lab[k]}</span></td></tr>' for a, b, c, k in SC)
cnt = {k: sum(1 for s in SC if s[3] == k) for k in 'dpn'}
board = f'''<div class="screen" style="width:{W}px">
<div class="hd"><h1>User flow · Search</h1><p>From starting a search to opening a product or adding to the bag, and which steps the team's Search designs cover. Green boxes name the Figma frame in the Search section.</p>{legend}</div>
<div class="flow" style="height:{H}px">{lanes}{stages}{''.join(svg)}{''.join(nodes)}{''.join(labs)}</div>
<div class="sc"><div class="sch"><h2>Scenarios</h2><div class="cnt"><span class="pill d">{cnt['d']} designed</span><span class="pill p">{cnt['p']} partly</span><span class="pill n">{cnt['n']} not designed</span></div></div>
<table><tr><th>#</th><th>Scenario</th><th>Path</th><th>Design</th></tr>{rows}</table></div></div>'''
css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/inter.woff2','rb').read()).decode()}) format('woff2')}}
*{{box-sizing:border-box}}body{{margin:0;background:#d9dcd8;font-family:Inter,sans-serif;color:{INK}}}
.screen{{background:#fff;padding:0 0 80px}}
.hd{{padding:64px 60px 24px}}.hd h1{{margin:0;font-size:56px;letter-spacing:-0.02em}}.hd p{{margin:12px 0 24px;font-size:20px;color:{MUT};max-width:1500px}}
.leg{{display:flex;flex-wrap:wrap;gap:22px;font-size:15px}}.leg span{{display:inline-flex;align-items:center;gap:8px}}
.sw{{display:inline-block;width:26px;height:18px;border-radius:5px}}.sw.d{{background:#e3f1e9;border:2px solid #1f7a4f}}.sw.p{{background:#fff4dc;border:2px solid {AMB}}}.sw.n{{background:#fff;border:2px dashed #9aa39e}}.sw.q{{background:#fff7c2;border:2px solid #c9a400}}
.ln{{display:inline-block;width:36px;height:0;border-top:4px solid}}.ln.main{{border-color:{G};border-top-width:5px}}.ln.cov{{border-color:#1f7a4f;border-top-width:3px}}.ln.br{{border-color:#8a948f;border-top-width:2px}}.ln.back{{border-color:{RUST};border-top-style:dashed}}
.flow{{position:relative;margin:0 0 20px}}.lane{{position:absolute;top:0;bottom:0;width:0;border-left:1px dashed #e1e5e2}}
.stg{{position:absolute;top:20px;width:{NW}px;display:flex;align-items:center;gap:10px;font-size:18px;font-weight:700;color:{G}}}.stg i{{font-style:normal;width:30px;height:30px;border-radius:15px;background:{G};color:#fff;display:flex;align-items:center;justify-content:center;font-size:14px}}
.edges{{position:absolute;left:0;top:0}}
.nd{{position:absolute;border-radius:14px;padding:12px 14px;display:flex;flex-direction:column;gap:4px;font-size:13px;line-height:1.35}}.nd b{{font-size:15px}}.nd span{{color:{MUT}}}
.nd.d{{background:#e3f1e9;border:2px solid #1f7a4f}}.nd.d.onmain{{background:{G};border-color:{G};color:#fff}}.nd.d.onmain span{{color:#cfe0d9}}
.nd.p{{background:#fff4dc;border:2px solid {AMB}}}.nd.n{{background:#fff;border:2px dashed #9aa39e;color:#3d4642}}.nd.n.onmain{{border:3px dashed {G}}}
.nd.q{{background:#fff7c2;border:2px solid #c9a400;align-items:center;justify-content:center;text-align:center;border-radius:44px}}
.tg{{font-style:normal;font-size:11.99px;font-weight:600;margin-top:4px;padding:3px 8px;border-radius:6px;align-self:flex-start}}.tg.d{{background:#fff;color:#1f5f3f}}.onmain .tg.d{{background:#2b5a4e;color:#fff}}.tg.p{{background:#fff;color:{AMB}}}.tg.n{{background:#f0f2f1;color:#4f5a55}}
.el{{position:absolute;font-size:12px;font-weight:600;background:#fff;padding:2px 8px;border-radius:6px;white-space:nowrap}}.el.main{{color:{G}}}.el.br{{color:#5f6964}}.el.cov{{color:#1f7a4f}}.el.back{{color:{RUST}}}
.sc{{margin:0 60px;border:1.5px solid {LINE};border-radius:20px;padding:28px 32px}}.sch{{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}}.sch h2{{margin:0;font-size:32px}}.cnt{{display:flex;gap:10px}}
table{{width:100%;border-collapse:collapse}}th{{text-align:left;font-size:14px;color:{MUT};padding:10px 12px;border-bottom:2px solid {LINE}}}td{{padding:12px;border-bottom:1px solid {LINE};font-size:16px;vertical-align:top}}.sid{{font-weight:700;color:{G};width:60px}}
.pill{{display:inline-block;border-radius:999px;padding:5px 12px;font-size:13px;font-weight:700;white-space:nowrap}}.pill.d{{background:#e3f1e9;color:#1f5f3f}}.pill.p{{background:#fff4dc;color:{AMB}}}.pill.n{{background:#f0f2f1;color:#4f5a55}}
"""
open(f'{S}/userflow/searchflow.html', 'w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Search user flow</title><style>{css}</style></head><body>{board}</body></html>')
print('nodes', len(N), 'edges', len(E), 'W', W)
