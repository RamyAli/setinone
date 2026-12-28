"""Modern renderer for the cart and search user-flow boards (dot grid, stage columns, cards with badges,
curved connectors with ports, pill labels, decision cards, scenario columns). Reads the node/edge data and
routes from build_userflow.py (cart) and build_searchflow.py (search)."""
import base64, io, re, sys
from PIL import Image, ImageDraw
S = '/tmp/claude-0/s/893947392972/scratchpad'
sys.path.insert(0, f'{S}/userflow')
F = f'{S}/figma/fonts'
G, INK, MUT, RUST, AMB, BLUE, OK = '#18181b', '#09090b', '#71717a', '#ef4444', '#b45309', '#3b82f6', '#22c55e'
CARD_H, Q_H = 128, 112

def dots(w, h):
    im = Image.new('RGB', (w, h), '#fafafa'); d = ImageDraw.Draw(im)
    for y in range(12, h, 24):
        for x in range(12, w, 24): d.ellipse((x - 1.3, y - 1.3, x + 1.3, y + 1.3), fill='#e1e1e4')
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

def parse(d):
    t = re.findall(r'[MHV]|-?\d+(?:\.\d+)?', d); pts = []; i = 0; x = y = 0
    while i < len(t):
        c = t[i]
        if c == 'M': x, y = float(t[i + 1]), float(t[i + 2]); pts.append((x, y)); i += 3
        elif c == 'H': x = float(t[i + 1]); pts.append((x, y)); i += 2
        elif c == 'V': y = float(t[i + 1]); pts.append((x, y)); i += 2
        else: i += 1
    out = [pts[0]]
    for p in pts[1:]:
        if abs(p[0] - out[-1][0]) > .5 or abs(p[1] - out[-1][1]) > .5: out.append(p)
    return out

def rounded(pts, r=14):
    if len(pts) == 2: return f'M{pts[0][0]} {pts[0][1]} L{pts[1][0]} {pts[1][1]}'
    d = f'M{pts[0][0]} {pts[0][1]}'
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        l1 = max(abs(x1 - x0), abs(y1 - y0)); l2 = max(abs(x2 - x1), abs(y2 - y1)); rr = min(r, l1 / 2, l2 / 2)
        ax = x1 - (x1 - x0) / l1 * rr if l1 else x1; ay = y1 - (y1 - y0) / l1 * rr if l1 else y1
        bx = x1 + (x2 - x1) / l2 * rr if l2 else x1; by = y1 + (y2 - y1) / l2 * rr if l2 else y1
        d += f' L{ax:.1f} {ay:.1f} Q{x1} {y1} {bx:.1f} {by:.1f}'
    return d + f' L{pts[-1][0]} {pts[-1][1]}'

def curve(p1, p2):
    (x1, y1), (x2, y2) = p1, p2
    if abs(x1 - x2) < .5 or abs(y1 - y2) < .5: return f'M{x1} {y1} L{x2} {y2}', ((x1 + x2) / 2, (y1 + y2) / 2)
    dx = max(36, abs(x2 - x1) / 2)
    return f'M{x1} {y1} C{x1 + dx} {y1} {x2 - dx} {y2} {x2} {y2}', ((x1 + x2) / 2, (y1 + y2) / 2)

def mid_of(pts):
    best, bl = None, -1
    for a, b in zip(pts, pts[1:]):
        l = abs(b[0] - a[0]) + abs(b[1] - a[1])
        if l > bl: bl, best = l, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return best

def render(cfg):
    m = cfg['mod']; N, E, MAIN, STAGES, COLX, NW = m.N, m.E, m.MAIN, m.STAGES, m.COLX, m.NW
    m.NH = CARD_H
    _ob = getattr(m, '_orig_box', None) or m.box; m._orig_box = _ob
    def box_q(k):
        x, y, w, h = _ob(k); return x, y, w, (CARD_H if N[k][2] == 'q' else h)
    m.box = box_q; box = box_q
    def bx(k):
        x, y, w, h = box(k); return x, y, w, CARD_H
    route = cfg['route']
    W, H = cfg['W'], cfg['H']
    GREEN, RED, BLACK, BLUE2, GRAY = '#16a34a', '#dc2626', '#18181b', '#2563eb', '#a1a1aa'
    def handoff(k): return 'Continues in' in N[k][4] or N[k][3] in ('Continue shopping',)
    def status_col(a, b, st):
        if st == 'back': return GRAY, 'dash'
        if st == 'exp': return BLUE2, 'solid'
        kb = N[b][2]
        if kb == 'q': kb = N[a][2] if N[a][2] != 'q' else 'd'
        if handoff(b): return GRAY, 'solid'
        return {'d': GREEN, 'n': RED, 'p': BLACK, 'x': BLUE2}[kb], ('dash' if st == 'exp' else 'solid')
    svg, labels = [], []
    for a, b, st, lab, r in E:
        col, kind_line = status_col(a, b, st)
        w = 3.4 if st == 'main' else 2
        d0, end, dr = route(a, b, r)
        pts = parse(d0)
        simple = r in (None, 'h', 'hv') and len(pts) <= 4 and N[b][0] - N[a][0] == 1
        if simple: d, lm = curve(pts[0], pts[-1])
        else: d, lm = rounded(pts), mid_of(pts)
        dash = ' stroke-dasharray="8 6"' if kind_line == 'dash' else ''
        svg.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{dash}/>')
        for (px, py) in (pts[0], pts[-1]):
            svg.append(f'<circle cx="{px}" cy="{py}" r="4.2" fill="#fff" stroke="{col}" stroke-width="2"/>')
        if kind_line == 'dash':
            x, y = pts[-1]; s_ = 6; ax = {'right': f'{x-10},{y} {x-10-2*s_},{y-s_} {x-10-2*s_},{y+s_}', 'left': f'{x+10},{y} {x+10+2*s_},{y-s_} {x+10+2*s_},{y+s_}', 'up': f'{x},{y+10} {x-s_},{y+10+2*s_} {x+s_},{y+10+2*s_}', 'down': f'{x},{y-10} {x-s_},{y-10-2*s_} {x+s_},{y-10-2*s_}'}[dr]
            svg.append(f'<polygon points="{ax}" fill="{col}"/>')
        if N[a][2] == 'q':
            ql = lab or ('Yes' if st == 'main' else '')
            if ql:
                ql = ql.split(':')[0]; ql = ql[:1].upper() + ql[1:]
                (x0, y0), (x1_, y1_) = pts[0], pts[1]; L = max(1, abs(x1_ - x0) + abs(y1_ - y0)); off = L * 0.62 if abs(x1_ - x0) < 1 else min(46, L / 2)
                px, py = x0 + (x1_ - x0) / L * off, y0 + (y1_ - y0) / L * off
                yes = ql.lower().startswith('yes')
                labels.append(f'<div class="pl" style="left:{px}px;top:{py}px"><span style="color:{"#15803d" if yes else "#b91c1c"};border-color:{"#bbf7d0" if yes else "#fecaca"}">{ql}</span></div>')
        if lab and not (N[a][2] == 'q'):
            lx, ly = cfg.get('label_at', {}).get((a, b), lm)
            labels.append(f'<div class="pl" style="left:{lx}px;top:{ly}px"><span style="border-color:{col}33;color:{BLACK}">{lab}</span></div>')
    nodes = []
    for k, (c, y, kind, t, sub, tag) in N.items():
        x, y, w, h = bx(k)
        if kind == 'q':
            nodes.append(f'''<div class="nd qd" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:0;top:0"><polygon points="{w/2},1.5 {w-1.5},{h/2} {w/2},{h-1.5} 1.5,{h/2}" fill="#fefce8" stroke="#ca8a04" stroke-width="1.6" stroke-linejoin="round"/></svg><div class="qt">{t}</div></div>''')
            continue
        badge = {'d': ('Designed', 'd'), 'p': ('Partly', 'p'), 'n': ('Needs design', 'n'), 'x': ('Outside screen', 'x')}[kind]
        foot = {'d': ('Frame', tag), 'p': ('Has', tag), 'n': ('Status', 'To design'), 'x': ('Screen', tag)}[kind]
        on = ' on' if k in MAIN else ''
        nodes.append(f'''<div class="nd {kind}{on}" style="left:{x}px;top:{y}px;width:{w}px;min-height:{h}px"><em class="bd {badge[1]}"><i></i>{badge[0]}</em>
<div class="nt"><span class="dot {kind}"></span><b>{t}</b></div><p>{sub}</p><div class="kv"><small>{foot[0]}</small><span>{foot[1]}</span></div></div>''')
    # stage columns
    cols = []
    for i, s in enumerate(STAGES):
        ks = [k for k, v in N.items() if v[0] == i and v[2] != 'q']; dn = sum(1 for k in ks if N[k][2] == 'd')
        cnt = f'<span class="sc">{dn}/{len(ks)} designed</span>' if ks else '<span class="sc">decision</span>'
        cols.append(f'<div class="col" style="left:{COLX[i] - 18}px;width:{NW + 36}px;height:{H - 30}px"><div class="ch"><i>{i + 1}</i><b>{s}</b>{cnt}</div></div>')
    sw = lambda c, d='': f'<svg width="40" height="10"><path d="M2 5 L38 5" stroke="{c}" stroke-width="3" stroke-linecap="round"{d}/></svg>'
    legend = ''.join(f'<span class="lg"><em class="bd {c}"><i></i>{t}</em></span>' for t, c in [('Designed', 'd'), ('Partly', 'p'), ('Needs design', 'n'), ('Outside screen', 'x')] if c != 'x' or cfg.get('has_x'))
    legend += '<span class="lg"><svg width="30" height="18"><polygon points="15,1 29,9 15,17 1,9" fill="#fefce8" stroke="#ca8a04" stroke-width="1.4"/></svg>Decision</span>'
    legend += '<span class="sep"></span>' + ''.join(f'<span class="lg">{sw(c, d)}{t}</span>' for c, d, t in [('#16a34a', '', 'Designed path'), ('#dc2626', '', 'Needs design'), ('#18181b', '', 'Partly designed')] + ([('#2563eb', '', 'Leaves our screens')] if cfg.get('has_x') else []) + [('#a1a1aa', '', 'Continues in another flow'), ('#a1a1aa', ' stroke-dasharray="7 5"', 'Other cases: back, retry, errors')])
    legend += '<span class="lg"><svg width="40" height="10"><path d="M2 5 L38 5" stroke="#16a34a" stroke-width="5" stroke-linecap="round"/></svg>Main path (thicker)</span>'
    steps = [v for v in N.values() if v[2] != 'q']; sd = sum(1 for v in steps if v[2] == 'd')
    SC = m.SC; groups = {'d': [], 'p': [], 'n': []}
    for sid, t, path, k in SC: groups[k].append((sid, t, path))
    scol = ''.join(f'''<div class="sg {k}"><div class="sgh"><em class="bd {k}"><i></i>{name}</em><b>{len(groups[k])}</b></div>{''.join(f'<div class="scard"><small>{sid}</small><b>{t}</b><span>{p}</span></div>' for sid, t, p in groups[k])}</div>''' for k, name in [('d', 'Designed'), ('p', 'Partly designed'), ('n', 'Needs design')])
    html = f'''<div class="screen" style="width:{W}px">
<div class="hd"><div><h1>{cfg['title']}</h1><p>{cfg['sub']}</p></div><div class="stats"><div><b>{sd}/{len(steps)}</b><span>steps designed</span></div><div><b>{len(groups['d'])}/{len(SC)}</b><span>scenarios designed</span></div></div></div>
<div class="legend">{legend}</div>
<div class="canvas" style="height:{H}px;background-image:url({dots(W, H)})">{''.join(cols)}<svg class="edges" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{''.join(svg)}</svg>{''.join(nodes)}{''.join(labels)}</div>
<div class="scn"><h2>Scenarios</h2><div class="sgs">{scol}</div></div></div>'''
    css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/inter.woff2','rb').read()).decode()}) format('woff2')}}
*{{box-sizing:border-box}}body{{margin:0;background:#ececee;font-family:Inter,sans-serif;color:{INK}}}
.screen{{background:#fff}}
.hd{{display:flex;justify-content:space-between;align-items:flex-end;padding:64px 64px 20px}}.hd h1{{margin:0;font-size:52px;letter-spacing:-0.02em}}.hd p{{margin:10px 0 0;font-size:19px;color:{MUT};max-width:1300px;line-height:1.45}}
.stats{{display:flex;gap:16px}}.stats div{{background:#f4f4f5;border:1px solid #e4e4e7;border-radius:16px;padding:14px 20px;display:flex;flex-direction:column;min-width:170px}}.stats b{{font-size:30px}}.stats span{{font-size:14px;color:{MUT}}}
.sep{{width:1px;height:22px;background:#e4e4e7}}.legend{{display:flex;flex-wrap:wrap;gap:20px;align-items:center;padding:0 64px 24px;font-size:14px;color:{MUT}}}.lg{{display:inline-flex;align-items:center;gap:8px}}
.canvas{{position:relative;border-top:1px solid #e4e4e7;border-bottom:1px solid #e4e4e7}}
.col{{position:absolute;top:14px;background:rgba(244,244,245,.55);border-radius:22px}}
.ch{{display:flex;align-items:center;gap:10px;padding:18px 18px}}.ch i{{font-style:normal;width:26px;height:26px;border-radius:13px;background:{G};color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center}}.ch b{{font-size:17px;flex:1}}.sc{{font-size:12px;color:{MUT};background:#fff;border-radius:999px;padding:3px 9px}}
.edges{{position:absolute;left:0;top:0}}
.nd{{position:absolute;background:#fff;border:1px solid #e4e4e7;border-radius:16px;padding:16px 16px 14px;box-shadow:0 6px 18px rgba(9,9,11,.06);display:flex;flex-direction:column;gap:6px}}
.nd.on{{border:1.5px solid #16a34a;box-shadow:0 8px 22px rgba(9,9,11,.10)}}.nd.n{{background:#fffafa;border:1.5px dashed #fca5a5;box-shadow:none}}.nd.n.on{{border:1.5px dashed #dc2626}}
.nt{{display:flex;align-items:flex-start;gap:8px}}.nt b{{font-size:15px;line-height:1.3}}
.dot{{width:8px;height:8px;border-radius:4px;margin-top:5px;flex:none}}.dot.d{{background:#22c55e}}.dot.p{{background:#18181b}}.dot.n{{background:#ef4444}}.dot.x{{background:{BLUE}}}
.nd p{{margin:0;font-size:12.5px;color:{MUT};line-height:1.4}}
.kv{{margin-top:auto;display:flex;gap:10px;align-items:baseline;background:#f4f4f5;border-radius:9px;padding:6px 9px;font-size:12px}}.kv small{{color:#a1a1aa;font-size:12px;flex:none}}.kv span{{font-weight:600;color:#27272a;line-height:1.35}}
.nd.n .kv{{background:#f4f4f5}}
.bd{{font-style:normal;display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600;border-radius:999px;padding:3px 10px 3px 8px;white-space:nowrap}}.bd i{{width:7px;height:7px;border-radius:4px}}
.nd .bd{{position:absolute;top:-12px;right:14px}}
.bd.d{{background:#f0fdf4;color:#15803d}}.bd.d i{{background:#22c55e}}.bd.p{{background:#f4f4f5;color:#18181b}}.bd.p i{{background:#18181b}}.bd.n{{background:#fef2f2;color:#b91c1c}}.bd.n i{{background:#ef4444}}.bd.x{{background:#eff6ff;color:{BLUE}}}.bd.x i{{background:{BLUE}}}
.nd.qd{{background:none;border:none;box-shadow:none;padding:0;display:flex;align-items:center;justify-content:center}}.qt{{position:relative;width:54%;text-align:center;font-size:14px;font-weight:700;line-height:1.3;color:#18181b}}.nd.q{{border:1.5px solid #e4e4e7;background:#ffffff;padding:12px 14px;gap:6px}}.qh{{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:700}}.qi{{font-style:normal;width:22px;height:22px;border-radius:7px;background:#fef3c7;color:#92400e;font-size:13px;display:flex;align-items:center;justify-content:center}}
.qr{{display:flex;justify-content:space-between;gap:8px;font-size:12px;background:#fff;border-radius:8px;padding:5px 8px}}.qr span{{font-weight:700}}.qr.y span{{color:#16a34a}}.qr.n span{{color:#dc2626}}.qr b{{font-weight:500;color:{MUT};text-align:right}}
.pl{{position:absolute;transform:translate(-50%,-50%)}}.pl span{{display:inline-block;font-size:12px;font-weight:600;color:#27272a;background:#fff;border:1px solid #e4e4e7;border-radius:999px;padding:4px 10px;white-space:nowrap;box-shadow:0 1px 3px rgba(9,9,11,.08)}}.pl.main span{{color:#09090b;border-color:#d4d4d8}}.pl.cov span{{color:#3f3f46}}.pl.back span,.pl.no span{{color:#dc2626;border-color:#fecaca}}.pl.exp span{{color:#2563eb;border-color:#bfdbfe}}.pl.br span{{color:#52525b}}
.scn{{padding:48px 64px 80px}}.scn h2{{margin:0 0 20px;font-size:32px}}.sgs{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;align-items:start}}
.sg{{background:#f4f4f5;border-radius:22px;padding:18px;display:flex;flex-direction:column;gap:12px}}.sg.d{{grid-column:span 2;display:grid;grid-template-columns:1fr 1fr;gap:12px;align-content:start}}.sg.d .sgh{{grid-column:span 2}}.sgs{{grid-template-columns:1fr 1fr 1fr 1fr !important}}.sgh{{display:flex;justify-content:space-between;align-items:center}}.sgh b{{font-size:22px}}
.scard{{background:#fff;border:1px solid #e4e4e7;border-radius:14px;padding:12px 14px;display:flex;flex-direction:column;gap:3px;box-shadow:0 3px 10px rgba(9,9,11,.04)}}.scard small{{font-size:12px;font-weight:700;color:#a1a1aa}}.scard b{{font-size:15px}}.scard span{{font-size:13px;color:{MUT};line-height:1.4}}
"""
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{cfg["title"]}</title><style>{css}</style></head><body>{html}</body></html>'

if __name__ == '__main__':
    import build_searchflow as SF
    import build_userflow as CF
    SF.NH = CART = None
    out = {}
    SF.NH = CARD_H
    out['search'] = render({'mod': SF, 'route': SF.route, 'W': SF.W, 'H': SF.H + 40, 'title': 'User flow · Search', 'sub': 'From starting a search to opening a product or adding to the bag. Each card shows whether the step is designed and in which Figma frame (Search section).', 'has_x': False,
                            'label_at': {('T3', 'R1'): (SF.COLX[2] + 200, SF.M + 160), ('R0', 'T2'): (SF.COLX[2] - 26, SF.M + 150), ('E3', 'R1'): (SF.COLX[1] - 30, SF.M + 160), ('R2', 'N3'): (SF.COLX[5] + 140, SF.M - 254), ('A5', 'N1'): (SF.COLX[6] - 30, SF.M + 400), ('P2', 'A1'): (SF.COLX[4] + 145, 96)}})
    CF.NH = CARD_H
    out['cart'] = render({'mod': CF, 'route': CF.path, 'W': CF.W, 'H': CF.H + 60, 'title': 'User flow · Cart → order complete', 'sub': 'Every path from adding to the bag to after the order. Each card shows whether the step is designed and in which Figma frame (Cart-Bag section).', 'has_x': True, 'has_exp': True,
                          'label_at': {('D1', 'S1'): (CF.COLX[3] - 100, CF.MAIN_Y - 218), ('K2', 'K3'): (CF.COLX[2] + 80, CF.MAIN_Y - 206), ('Y1', 'Y4'): (CF.COLX[6] + CF.NW / 2 + 60, CF.MAIN_Y + 360), ('D4', 'O1'): (CF.COLX[5] + 150, CF.MAIN_Y + 600), ('E2', 'K1'): (CF.COLX[5] + 150, CF.MAIN_Y + 560), ('E1', 'Y1'): (CF.COLX[7] - 26, CF.MAIN_Y - 100)}})
    for k, v in out.items(): open(f'{S}/userflow/{k}-modern.html', 'w').write(v)
    print({k: len(v) for k, v in out.items()})
