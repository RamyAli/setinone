"""User flow: cart → order complete, with scenarios and design coverage. HTML for Figma import."""
import base64
S = '/tmp/claude-0/s/893947392972/scratchpad'
F = f'{S}/figma/fonts'
G, INK, MUT, LINE, SAGE, RUST, AMB, BLUE = '#13322b', '#0f1f1b', '#4f5a55', '#dfe4e0', '#eef1ed', '#b54b26', '#9a5b00', '#2e5aa8'
NW, NH = 270, 104
COLX = [60 + i * 330 for i in range(10)]
STAGES = ["Product page", "Bag drawer", "Cart page /cart", "Account", "Address", "Delivery slot", "Payment", "Final checks", "Order confirmed", "After the order"]
MAIN_Y = 560
# kind: d = designed, p = partly, n = not designed, x = external screen, q = decision
N = {
 'P1': (0, MAIN_Y, 'd', 'Choose options and Add to cart', 'Size and colour pickers, price and stock per option', 'Soto / Moors product pages'),
 'P2': (0, MAIN_Y + 200, 'd', 'Option sold out', 'Notify me, or switch to a size in stock', 'Size card “Sold out”; S16 Notify me'),
 'D3': (1, MAIN_Y - 360, 'd', 'Bag drawer, empty', 'Last item removed; popular pieces', '1a · Bag drawer · empty · desktop + mobile'),
 'D1': (1, MAIN_Y, 'd', 'Bag drawer opens', '“Added to your bag”, lines, totals, Checkout, View bag', '1 · bag drawer open · desktop + mobile'),
 'D2': (1, MAIN_Y + 200, 'd', 'Change the bag in the drawer', 'Quantity, stock limit, remove + Undo, code applied, updating', '1b · Bag drawer · states · desktop + mobile'),
 'D4': (1, MAIN_Y + 400, 'p', 'Express pay: Apple Pay', 'Button in drawer and cart; skips the checkout form', 'Buttons only'),
 'K3': (2, MAIN_Y - 360, 'd', 'Empty bag page', 'Saved for later, recently viewed, categories', '2c · Cart page, empty · desktop + mobile'),
 'K2': (2, MAIN_Y - 180, 'd', 'Edit options in place', 'Change size or colour without leaving the bag', '2a · Cart line · edit options · desktop + mobile'),
 'K1': (2, MAIN_Y, 'd', 'Review the bag', '5 items, quantities (trash at 1), totals, Tabby/Tamara', '2 · Cart page · desktop + mobile'),
 'K5': (2, MAIN_Y + 200, 'd', 'Save for later, make it a pair', 'Wishlist, upsell, recommendations', '2 · Cart page · desktop + mobile'),
 'K4': (2, MAIN_Y + 400, 'd', 'Discount or gift card code', 'Closed, open, invalid code, applied', 'Discount code component (4 states)'),
 'S1': (3, MAIN_Y, 'q', 'Signed in?', '', ''),
 'S2': (3, MAIN_Y - 200, 'n', 'Sign in or create account', 'From “Have an account? Sign in”', ''),
 'S3': (3, MAIN_Y + 200, 'n', 'Guest details', 'Email and mobile for order updates', ''),
 'A2': (4, MAIN_Y - 200, 'd', 'Add a new address', 'Search, map pin, building, apartment, driver mobile', '3a · Add a new address · desktop + mobile'),
 'A1': (4, MAIN_Y, 'd', 'Choose a saved address', 'Home, Work, Parents; edit', '3 · Checkout · desktop + mobile'),
 'A3': (4, MAIN_Y + 200, 'n', 'Address problem', 'Missing fields, outside delivery area', ''),
 'T1': (5, MAIN_Y, 'd', 'Pick day and time, gift note', 'Day chips, time windows, optional note', '3 · Checkout · desktop + mobile'),
 'T2': (5, MAIN_Y + 200, 'p', 'No slots on a day', '“More dates” shown; no-slot message missing', 'More dates button only'),
 'Y2': (6, MAIN_Y - 200, 'x', 'Apple Pay sheet', 'Apple’s own screen (Face ID / Touch ID)', 'System screen'),
 'Y1': (6, MAIN_Y, 'd', 'Choose payment, enter card', 'Card, Apple Pay, Tabby, Tamara; billing address', '3 · Checkout · desktop + mobile'),
 'Y3': (6, MAIN_Y + 200, 'x', 'Tabby / Tamara page', 'Approve the instalment plan on their site', 'Partner screen'),
 'Y4': (6, MAIN_Y + 400, 'n', 'Card check (3-D Secure)', 'Bank code by SMS or app', ''),
 'C1': (7, MAIN_Y, 'q', 'Paid, in stock, price unchanged?', '', ''),
 'E1': (7, MAIN_Y - 200, 'n', 'Payment declined', 'Try again or pick another method', ''),
 'E2': (7, MAIN_Y + 200, 'n', 'Sold out or price changed', 'Back to the bag with a message', ''),
 'O1': (8, MAIN_Y, 'd', 'Order confirmed', 'Order number, invoice sent, status bar, delivery, payment, invoice PDF', '4 · Order confirmed · desktop + mobile'),
 'X1': (9, MAIN_Y - 200, 'n', 'Email + WhatsApp + invoice PDF', 'Order confirmation messages and the invoice file', ''),
 'X2': (9, MAIN_Y, 'n', 'Track my order', 'Order status page', ''),
 'X3': (9, MAIN_Y + 200, 'n', 'Create an account', 'Guest saves details after ordering', ''),
 'X4': (9, MAIN_Y + 400, 'd', 'Continue shopping', 'Back to home', 'Home (existing)'),
}
MAIN = ['P1', 'D1', 'K1', 'S1', 'A1', 'T1', 'Y1', 'C1', 'O1']
def box(k):
    c, y, kind, t, sub, tag = N[k]
    return COLX[c], y, NW, NH if kind != 'q' else 88
def anchor(k, side):
    x, y, w, h = box(k)
    return {'l': (x, y + h / 2), 'r': (x + w, y + h / 2), 't': (x + w / 2, y), 'b': (x + w / 2, y + h)}[side]
E = []  # (from, to, style, label, route)
def e(a, b, style='br', label='', route=None): E.append((a, b, style, label, route))
for a, b in zip(MAIN, MAIN[1:]):
    e(a, b, 'main', {'D1': 'View bag', 'K1': 'Continue', 'S1': 'Yes', 'C1': 'Yes'}.get(a, ''))
e('P1', 'P2', 'br', 'sold out', 'v'); e('D1', 'D3', 'br', 'remove last item', 'v'); e('D1', 'D2', 'br', 'change', 'v')
e('D1', 'D4', 'br', '', 'vlong'); e('D1', 'S1', 'cov', 'Checkout from drawer', 'over')
e('K1', 'K2', 'br', '', 'v'); e('K1', 'K5', 'br', '', 'v'); e('K1', 'K4', 'br', '', 'vlong'); e('K2', 'K3', 'br', 'remove all', 'v')
e('S1', 'S2', 'br', 'No: sign in', 'v'); e('S1', 'S3', 'br', 'No: guest', 'v')
e('S2', 'A1', 'br', '', 'hv'); e('S3', 'A2', 'br', '', 'guest')
e('A1', 'A2', 'br', '', 'v'); e('A1', 'A3', 'br', '', 'v'); e('A2', 'T1', 'br', '', 'hv')
e('T1', 'T2', 'br', '', 'v')
e('Y1', 'Y2', 'br', 'Apple Pay', 'v'); e('Y1', 'Y3', 'br', 'Tabby / Tamara', 'v'); e('Y1', 'Y4', 'br', 'card', 'vlong')
e('C1', 'E1', 'br', 'declined', 'v'); e('C1', 'E2', 'br', 'stock / price', 'v')
e('O1', 'X1', 'br', '', 'hv'); e('O1', 'X2', 'br', '', 'h'); e('O1', 'X3', 'br', '', 'hv'); e('O1', 'X4', 'br', '', 'hv')
e('D4', 'O1', 'exp', 'express: Apple Pay → order', 'express')
e('E1', 'Y1', 'back', 'retry', 'backtop'); e('E2', 'K1', 'back', 'back to bag', 'backbottom')

COL = {'main': '#13322b', 'cov': '#1f7a4f', 'br': '#8a948f', 'back': RUST, 'exp': BLUE}
def path(a, b, route):
    if route == 'v':
        _, ay, _, ah = box(a); _, by, _, bh = box(b)
        if by > ay: (x1, y1), (x2, y2) = anchor(a, 'b'), anchor(b, 't')
        else: (x1, y1), (x2, y2) = anchor(a, 't'), anchor(b, 'b')
        return f'M{x1} {y1} V{y2}', (x2, y2), 'down' if by > ay else 'up'
    if route == 'vlong':
        (x1, y1), (x2, y2) = anchor(a, 'b'), anchor(b, 't')
        x1 += 60; x2 += 60
        return f'M{x1} {y1} V{y2}', (x2, y2), 'down'
    if route == 'over':
        x1, y1 = anchor(a, 't'); x1 += 70; lane = MAIN_Y - 218
        xb, yb = box(b)[0], box(b)[1] + 22; xl = xb - 22
        return f'M{x1} {y1} V{lane} H{xl} V{yb} H{xb}', (xb, yb), 'right'
    if route == 'guest':
        (x1, y1) = anchor(a, 'r'); (x2, y2) = anchor(b, 'l'); mx = x1 + 30
        return f'M{x1} {y1} H{mx} V{y2} H{x2}', (x2, y2), 'right'
    if route == 'express':
        x1, y1 = anchor(a, 'r'); x2, y2 = anchor(b, 'b'); low = MAIN_Y + 600
        return f'M{x1} {y1} H{x1 + 24} V{low} H{x2} V{y2}', (x2, y2), 'up'
    if route == 'backtop':
        x1, y1 = anchor(a, 'l'); bx, by, bw, bh = box(b); x2, y2 = bx + bw, by + 22; xl = x1 - 26
        return f'M{x1} {y1} H{xl} V{y2} H{x2}', (x2, y2), 'left'
    if route == 'backbottom':
        x1, y1 = anchor(a, 'b'); x2, y2 = anchor(b, 'b'); x2 -= 60; low = MAIN_Y + 560
        return f'M{x1} {y1} V{low} H{x2} V{y2}', (x2, y2), 'up'
    # h / hv / default: right to left side
    x1, y1 = anchor(a, 'r'); x2, y2 = anchor(b, 'l'); mx = (x1 + x2) / 2
    if abs(y1 - y2) < 1: return f'M{x1} {y1} H{x2}', (x2, y2), 'right'
    return f'M{x1} {y1} H{mx} V{y2} H{x2}', (x2, y2), 'right'
def head(pt, d, c):
    x, y = pt; s = 7
    pts = {'left': f'{x},{y} {x+2*s},{y-s} {x+2*s},{y+s}', 'right': f'{x},{y} {x-2*s},{y-s} {x-2*s},{y+s}', 'down': f'{x},{y} {x-s},{y-2*s} {x+s},{y-2*s}', 'up': f'{x},{y} {x-s},{y+2*s} {x+s},{y+2*s}'}[d]
    return f'<polygon points="{pts}" fill="{c}"/>'
W, H = 3420, 1280
svg = [f'<svg class="edges" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
labels = []
for a, b, st, lab, route in E:
    d, end, dr = path(a, b, route)
    c = COL[st]; w = 5 if st == 'main' else (3 if st in ('cov', 'exp', 'back') else 2)
    dash = ' stroke-dasharray="8 6"' if st in ('back', 'exp') else ''
    svg.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"{dash}/>{head(end, dr, c)}')
    if lab:
        x1, y1 = anchor(a, 'r') if route in (None, 'h', 'hv') else anchor(a, 'b')
        if route in (None, 'h', 'hv') and st == 'main': lx, ly = x1 + 6, y1 - 26
        elif route == 'v': lx, ly = x1 + 8, (anchor(a, 'b')[1] + anchor(b, 't')[1]) / 2 - 10 if box(b)[1] > box(a)[1] else (anchor(a, 't')[1] + anchor(b, 'b')[1]) / 2 - 10
        elif route == 'over': lx, ly = COLX[2] - 50, MAIN_Y - 246
        elif route == 'express': lx, ly = COLX[4], MAIN_Y + 608
        elif route == 'backtop': lx, ly = anchor(a, 'l')[0] - 20, anchor(a, 'l')[1] + 30
        elif route == 'backbottom': lx, ly = COLX[5], MAIN_Y + 568
        elif route == 'vlong': lx, ly = anchor(a, 'b')[0] + 70, anchor(a, 'b')[1] + 20
        else: lx, ly = x1 + 8, y1 - 24
        labels.append(f'<div class="el {st}" style="left:{lx}px;top:{ly}px">{lab}</div>')
svg.append('</svg>')
nodes = []
for k, (c, y, kind, t, sub, tag) in N.items():
    x, y, w, h = box(k)
    tagh = {'d': f'<em class="tg d">Designed · {tag}</em>', 'p': f'<em class="tg p">Partly · {tag}</em>', 'n': '<em class="tg n">Not designed</em>', 'x': f'<em class="tg x">{tag}</em>', 'q': ''}[kind]
    main = ' onmain' if k in MAIN else ''
    nodes.append(f'<div class="nd {kind}{main}" data-k="{k}" style="left:{x}px;top:{y}px;width:{w}px;min-height:{h}px"><b>{t}</b>{f"<span>{sub}</span>" if sub else ""}{tagh}</div>')
stages = ''.join(f'<div class="stg" style="left:{COLX[i]}px"><i>{i + 1}</i>{s}</div>' for i, s in enumerate(STAGES))
lanes = ''.join(f'<div class="lane" style="left:{COLX[i] - 30}px"></div>' for i in range(1, 10))
legend = '''<div class="leg"><span><i class="sw d"></i>Designed (frame named)</span><span><i class="sw p"></i>Partly designed</span><span><i class="sw n"></i>Not designed yet</span><span><i class="sw x"></i>Outside screen (Apple, Tabby, Tamara, bank)</span><span><i class="sw q"></i>Decision</span><span><i class="ln main"></i>Main flow (designed)</span><span><i class="ln br"></i>Other path</span><span><i class="ln back"></i>Back / retry</span><span><i class="ln exp"></i>Express pay</span></div>'''
SC = [
 ("S1", "Main flow: signed in, saved address, card", "Product → drawer → cart → address → slot → card → confirmed", "d"),
 ("S2", "Checkout straight from the bag drawer", "Drawer → Checkout → address …", "d"),
 ("S3", "Change size or colour in the bag", "Cart line → Edit options → Update item", "d"),
 ("S4", "Change quantity, remove with Undo, stock limit", "Drawer or cart; trash icon at quantity 1", "d"),
 ("S5", "Empty bag (drawer and page)", "Remove last item, or open /cart with nothing in it", "d"),
 ("S6", "Option sold out on the product page", "Notify me, or switch to a size in stock", "d"),
 ("S7", "Add a new address with the map", "Checkout → Add a new address", "d"),
 ("S8", "Discount or gift card code", "Closed, open, invalid or expired code, applied", "d"),
 ("S9", "Apple Pay express", "Buttons designed; Apple's sheet is a system screen; result → confirmed", "p"),
 ("S10", "Pay with Tabby or Tamara", "Option designed; partner page, approval and decline not", "p"),
 ("S11", "No delivery slot on a day", "“More dates” designed; no-slot message not", "p"),
 ("S12", "After the order", "Confirmation page designed; email, WhatsApp, invoice PDF, track page not", "p"),
 ("S13", "Guest checkout (no account)", "Email and mobile form before the address", "n"),
 ("S14", "Sign in during checkout", "From “Have an account? Sign in”", "n"),
 ("S15", "Address problem or outside delivery area", "Field errors, area not served", "n"),
 ("S16", "Card check (3-D Secure) and declined payment", "Bank code, retry, choose another method", "n"),
 ("S17", "Item sold out or price changed at the last step", "Back to the bag with a clear message", "n"),
 ("S18", "Mobile versions", "Bag sheet, cart, empty bag, checkout, address, order confirmed", "d"),
]
lab = {'d': 'Designed', 'p': 'Partly', 'n': 'Not designed'}
rows = ''.join(f'<tr><td class="sid">{a}</td><td><b>{b}</b></td><td>{c}</td><td><span class="pill {k}">{lab[k]}</span></td></tr>' for a, b, c, k in SC)
cnt = {k: sum(1 for s in SC if s[3] == k) for k in 'dpn'}
board = f'''<div class="screen" style="width:{W}px">
<div class="hd"><h1>User flow · Cart → order complete</h1><p>Every path from adding to the bag to after the order, and which ones the Cart-Bag designs cover. Green boxes name the Figma frame that shows the step.</p>{legend}</div>
<div class="flow" style="height:{H}px">{lanes}{stages}{''.join(svg)}{''.join(nodes)}{''.join(labels)}</div>
<div class="sc"><div class="sch"><h2>Scenarios</h2><div class="cnt"><span class="pill d">{cnt['d']} designed</span><span class="pill p">{cnt['p']} partly</span><span class="pill n">{cnt['n']} not designed</span></div></div>
<table><tr><th>#</th><th>Scenario</th><th>Path</th><th>Design</th></tr>{rows}</table></div></div>'''
css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/inter.woff2','rb').read()).decode()}) format('woff2')}}
*{{box-sizing:border-box}}body{{margin:0;background:#d9dcd8;font-family:Inter,sans-serif;color:{INK}}}
.screen{{background:#fff;padding:0 0 80px}}
.hd{{padding:64px 60px 24px}}.hd h1{{margin:0;font-size:56px;letter-spacing:-0.02em}}.hd p{{margin:12px 0 24px;font-size:20px;color:{MUT};max-width:1500px}}
.leg{{display:flex;flex-wrap:wrap;gap:22px;font-size:15px;color:{INK}}}.leg span{{display:inline-flex;align-items:center;gap:8px}}
.sw{{display:inline-block;width:26px;height:18px;border-radius:5px}}.sw.d{{background:#e3f1e9;border:2px solid #1f7a4f}}.sw.p{{background:#fff4dc;border:2px solid {AMB}}}.sw.n{{background:#fff;border:2px dashed #9aa39e}}.sw.x{{background:#eaf0fb;border:2px dashed {BLUE}}}.sw.q{{background:#fff7c2;border:2px solid #c9a400}}
.ln{{display:inline-block;width:36px;height:0;border-top:4px solid}}.ln.main{{border-color:{G};border-top-width:5px}}.ln.br{{border-color:#8a948f;border-top-width:2px}}.ln.back{{border-color:{RUST};border-top-style:dashed}}.ln.exp{{border-color:{BLUE};border-top-style:dashed}}
.flow{{position:relative;margin:0 0 20px}}
.lane{{position:absolute;top:0;bottom:0;width:0;border-left:1px dashed #e1e5e2}}
.stg{{position:absolute;top:20px;width:{NW}px;display:flex;align-items:center;gap:10px;font-size:18px;font-weight:700;color:{G}}}.stg i{{font-style:normal;width:30px;height:30px;border-radius:15px;background:{G};color:#fff;display:flex;align-items:center;justify-content:center;font-size:14px}}
.edges{{position:absolute;left:0;top:0}}
.nd{{position:absolute;border-radius:14px;padding:12px 14px;display:flex;flex-direction:column;gap:4px;font-size:13px;line-height:1.35}}
.nd b{{font-size:15px}}.nd span{{color:{MUT}}}
.nd.d{{background:#e3f1e9;border:2px solid #1f7a4f}}.nd.d.onmain{{background:{G};border-color:{G};color:#fff}}.nd.d.onmain span{{color:#cfe0d9}}
.nd.p{{background:#fff4dc;border:2px solid {AMB}}}.nd.n{{background:#fff;border:2px dashed #9aa39e;color:#3d4642}}.nd.x{{background:#eaf0fb;border:2px dashed {BLUE}}}
.nd.q{{background:#fff7c2;border:2px solid #c9a400;align-items:center;justify-content:center;text-align:center;border-radius:44px}}
.tg{{font-style:normal;font-size:11.99px;font-weight:600;margin-top:4px;padding:3px 8px;border-radius:6px;align-self:flex-start}}
.tg.d{{background:#fff;color:#1f5f3f}}.onmain .tg.d{{background:#2b5a4e;color:#fff}}.tg.p{{background:#fff;color:{AMB}}}.tg.n{{background:#f0f2f1;color:#4f5a55}}.tg.x{{background:#fff;color:{BLUE}}}
.el{{position:absolute;font-size:12px;font-weight:600;background:#fff;padding:2px 8px;border-radius:6px;white-space:nowrap}}.el.main{{color:{G}}}.el.br{{color:#5f6964}}.el.cov{{color:#1f7a4f}}.el.back{{color:{RUST}}}.el.exp{{color:{BLUE}}}
.sc{{margin:0 60px;border:1.5px solid {LINE};border-radius:20px;padding:28px 32px}}.sch{{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}}.sch h2{{margin:0;font-size:32px}}.cnt{{display:flex;gap:10px}}
table{{width:100%;border-collapse:collapse}}th{{text-align:left;font-size:14px;color:{MUT};padding:10px 12px;border-bottom:2px solid {LINE}}}td{{padding:12px;border-bottom:1px solid {LINE};font-size:16px;vertical-align:top}}.sid{{font-weight:700;color:{G};width:60px}}
.pill{{display:inline-block;border-radius:999px;padding:5px 12px;font-size:13px;font-weight:700;white-space:nowrap}}.pill.d{{background:#e3f1e9;color:#1f5f3f}}.pill.p{{background:#fff4dc;color:{AMB}}}.pill.n{{background:#f0f2f1;color:#4f5a55}}
"""
open(f'{S}/userflow/userflow.html', 'w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Cart to order user flow</title><style>{css}</style></head><body>{board}</body></html>')
print('nodes', len(N), 'edges', len(E))
