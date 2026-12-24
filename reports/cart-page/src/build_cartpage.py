"""Full cart page (/cart) for setinone.ae: desktop 1440 and mobile 390, filled and empty. Body only; header and footer
come from the fixed home design in Figma."""
import sys, io, base64
sys.path.insert(0, '/tmp/claude-0/s/893947392972/scratchpad/cart')
import build_cart as B
from PIL import Image

S = '/tmp/claude-0/s/893947392972/scratchpad'
OUT = f'{S}/cartpage'
I, btn, qty, G, INK, MUT, LINE, SAGE, RUST = B.I, B.btn, B.qty, B.G, B.INK, B.MUT, B.LINE, B.SAGE, B.RUST
SOFA, SIDE, LOUNGE, WREATH, DINING = B.SOFA, B.SIDE, B.LOUNGE, B.WREATH, B.DINING
def img(p, s=360):
    im = Image.open(p).convert('RGB'); im.thumbnail((s, s)); b = io.BytesIO(); im.save(b, 'JPEG', quality=84)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
CAT = {k: img(f'{S}/assets/c-{k}.jpg', 300) for k in ['furniture', 'lighting', 'kitchen', 'bathroom', 'outdoor', 'office']}
LIVING = img(f'{S}/assets/p-coffee.jpg')
tabby, tamara = B.tabby, B.tamara

def stepper(mobile=False):
    return B.stepper(0, mobile)

def item(it, mobile=False, save=''):
    old = f'<s>{it["old"]}</s><span class="save">You save {save}</span>' if it['old'] else ''
    return f'''<div class="ci{" m" if mobile else ""}"><img src="{it['img']}" alt="{it['name']}"><div class="cb2">
<div class="ct"><div class="cn"><small>{it['brand']}</small><b>{it['name']}</b><span class="meta">{it['meta']}</span>
<span class="stock">{I("check",15,"#1f7a4f",2.6)}In stock · delivery in 48 hours, assembly included</span></div>
{'' if mobile else f'<div class="cp"><b>{it["price"]}</b>{old}</div>'}</div>
<div class="ca">{B.qty(it['q'])}{f'<div class="cp m"><b>{it["price"]}</b>{old}</div>' if mobile else ''}<span class="acts"><span class="lk">{I("heart",16,MUT)}Save for later</span><span class="lk">Edit options</span><span class="lk">{I("x",16,MUT)}Remove</span></span></div></div></div>'''

ITEMS = B.ITEMS
def upsell(mobile=False):
    return f'''<div class="cup{" m" if mobile else ""}"><img src="{SOFA}" alt="Moors Modular Sofa"><div><b>Complete the set</b><span>Add a second Moors piece: two make a 210 cm sofa. Together 14,300 AED.</span></div>{btn(I("plus",16,G)+"Add second piece","line sm")}</div>'''

def delivery_block(mobile=False):
    days = ''.join(f'<span class="ch{" on" if i == 0 else ""}"><b>{d}</b><small>{n}</small></span>' for i, (d, n) in enumerate([('Thu 31', 'Dec'), ('Sat 2', 'Jan'), ('Sun 3', 'Jan'), ('Mon 4', 'Jan'), ('Tue 5', 'Jan')][: 4 if mobile else 5]))
    times = ''.join(f'<span class="ch t{" on" if i == 0 else ""}">{t}</span>' for i, t in enumerate(['9 am – 1 pm', '1 pm – 5 pm', '5 pm – 9 pm']))
    return f'''<div class="cblk"><div class="bh">{I("cal",22,G)}<div><h4>Choose a delivery day</h4><small>Delivered and assembled by our team. You can also pick this at checkout.</small></div></div>
<div class="fld"><label>Emirate</label><div class="inp"><span>Dubai</span>{I("chevd",18,MUT)}</div></div>
<h6>Day</h6><div class="chips">{days}</div><h6>Time</h6><div class="chips">{times}</div></div>'''

def note_block():
    return f'''<div class="cblk"><h4>Gift note or delivery instructions <small>(optional)</small></h4>
<div class="ta"><span class="ph">e.g. Please call 30 minutes before arriving. Gift wrap the sideboard.</span><small>0 / 250</small></div></div>'''

def summary(mobile=False):
    return f'''<div class="cs{" m" if mobile else ""}"><h4>Order summary</h4>
<div class="cd"><div class="inp"><span class="ph">Discount or gift card code</span></div>{btn("Apply","line sm")}</div>
<div class="tr"><span>Subtotal (2 items)</span><b>12,477 AED</b></div>
<div class="tr"><span>Savings</span><b class="ok">−1,128 AED</b></div>
<div class="tr"><span>Delivery and assembly</span><b>Free</b></div>
<div class="tr big"><span>Total <small>VAT included</small></span><b>11,349 AED</b></div>
<div class="inst">{tabby()}{tamara()}<span>or 4 interest-free payments of <b>2,837.25 AED</b></span></div>
{'' if mobile else btn("Checkout · 11,349 AED", "dark wide xl2")}
<div class="xp">{btn("Apple Pay","apple")}{btn("G Pay","gpay")}</div>
<div class="pays2">{B.VISA}{B.MC}{B.badge(" Pay","#000")}{B.badge("G Pay","#fff","#222")}{tabby()}{tamara()}</div>
<div class="tl">{''.join(f'<span>{I(k,18,G)}<span><b>{a}</b><small>{b}</small></span></span>' for k, a, b in [("lock","Secure checkout","Encrypted payment"),("ret","Easy returns","5–7 day return window"),("shield","2-year warranty","On furniture")])}</div>
<div class="hp">{I("wa",20,G)}<span><b>Questions about your order?</b><small>WhatsApp +971 50 994 8983</small></span></div></div>'''

def saved(mobile=False):
    return f'''<div class="sv{" m" if mobile else ""}"><h3>Saved for later (1)</h3><div class="svr"><img src="{LOUNGE}" alt="Molaro Lounge Chair"><div><small>Conceptual</small><b>Molaro Lounge Chair</b><span class="pr2">10,400 AED</span></div>{btn("Move to bag","line sm")}</div></div>'''

def rail(title, items, mobile=False):
    cards = ''.join(f'<div class="rc"><img src="{i}" alt="{n}"><small>{b}</small><b>{n}</b><span>{p}</span>{btn("Add to bag","line sm") }</div>' for i, b, n, p in items)
    return f'<div class="rl{" m" if mobile else ""}"><div class="rh"><h3>{title}</h3><span class="lk2">View all</span></div><div class="rg">{cards}</div></div>'
LIKE = [(LOUNGE, 'Conceptual', 'Molaro Lounge Chair', '10,400 AED'), (DINING, 'Conceptual', 'Ardelle Dining Table', '9,060 AED'), (LIVING, 'Studio Obliq', 'Dolly Coffee Table Cream', '1,859 AED'), (WREATH, 'Homelves', 'Red Berry Wreath', '349 AED')]

def head(mobile=False):
    return f'''<div class="chd{" m" if mobile else ""}">{stepper(mobile)}<div class="tt"><h1>Your bag <span>(2 items)</span></h1>{'' if mobile else '<span class="lk2">' + I("back",18,G) + 'Continue shopping</span>'}</div>
<div class="dban">{I("truck",20,G)}<span><b>Free delivery and assembly</b> on this order, anywhere in the UAE</span></div></div>'''

screens = []
def screen(name, w, body, cls=''):
    screens.append(f'<div class="screen {cls}" data-name="{name}" style="width:{w}px">{body}</div>')

# Desktop filled
screen('Cart page body · desktop', 1440, f'''{head()}<div class="cwrap"><div class="cl">
{item(ITEMS[0])}{item(ITEMS[1], save="1,128 AED")}{upsell()}{delivery_block()}{note_block()}</div>{summary()}</div>
{saved()}{rail("You may also like", LIKE)}''', 'cpage')
# Desktop empty
cats = ''.join(f'<div class="cat"><img src="{CAT[k]}" alt="{k.title()}"><b>{k.title()}</b></div>' for k in CAT)
screen('Cart page body · desktop, empty', 1440, f'''<div class="emp"><span class="eico">{I("bag",40,G,1.6)}</span><h1>Your bag is empty</h1>
<p>Pieces you add will show here. Things you saved are in your wishlist.</p><div class="cta2">{btn("Continue shopping","dark")}{btn(I("heart",16,G)+"View wishlist (3)","line")}</div>
<div class="perk3"><span>{I("truck",18,G)}Delivery and assembly across the UAE</span><span>{tabby()}{tamara()}Pay in 4, no interest</span><span>{I("ret",18,G)}Easy returns</span></div></div>
<div class="cats"><h3>Shop by category</h3><div class="cg">{cats}</div></div>{rail("Popular right now", LIKE)}''', 'cpage')
# Mobile filled
screen('Cart page body · mobile', 390, f'''{head(True)}<div class="mwrap">{item(ITEMS[0], True)}{item(ITEMS[1], True, "1,128 AED")}{upsell(True)}
{summary(True)}{delivery_block(True)}{note_block()}</div>{saved(True)}{rail("You may also like", LIKE, True)}''', 'cpage m')
# Mobile sticky checkout bar
screen('Cart sticky checkout bar · mobile', 390, f'''<div class="msb"><span><small>Total, VAT included</small><b>11,349 AED</b></span>{btn("Checkout","dark")}</div>''', 'bar2')
# Mobile empty
cats_m = ''.join(f'<div class="cat"><img src="{CAT[k]}" alt="{k.title()}"><b>{k.title()}</b></div>' for k in CAT)
screen('Cart page body · mobile, empty', 390, f'''<div class="emp m"><span class="eico">{I("bag",36,G,1.6)}</span><h1>Your bag is empty</h1>
<p>Pieces you add will show here. Things you saved are in your wishlist.</p><div class="cta2 m">{btn("Continue shopping","dark")}{btn(I("heart",16,G)+"View wishlist (3)","line")}</div></div>
<div class="cats m"><h3>Shop by category</h3><div class="cg">{cats_m}</div></div>{rail("Popular right now", LIKE, True)}''', 'cpage m')

css = B.css + f"""
.cpage{{padding-bottom:60px}}
.chd{{padding:8px 80px 0}}.chd .stepper{{justify-content:flex-start;padding:24px 0 0}}
.tt{{display:flex;justify-content:space-between;align-items:flex-end;margin:22px 0 18px}}.tt h1{{font-size:40px;font-weight:700;letter-spacing:-0.02em}}.tt h1 span{{font-size:20px;font-weight:500;color:{MUT}}}
.dban{{display:flex;align-items:center;gap:10px;background:{SAGE};border-radius:12px;padding:14px 18px;font-size:15px}}
.cwrap{{display:flex;gap:40px;padding:24px 80px 0;align-items:flex-start}}.cl{{width:800px;display:flex;flex-direction:column;gap:20px}}
.ci{{display:flex;gap:22px;padding:22px;border:1.5px solid {LINE};border-radius:18px}}.ci img{{width:168px;height:168px;border-radius:14px;object-fit:cover;background:{SAGE};flex:none}}
.cb2{{flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:14px}}.ct{{display:flex;justify-content:space-between;gap:20px}}
.cn{{display:flex;flex-direction:column;gap:4px}}.cn b{{font-size:19px}}.stock{{display:inline-flex;align-items:center;gap:6px;font-size:14px;color:#1f7a4f;margin-top:6px}}
.cp{{display:flex;flex-direction:column;align-items:flex-end;gap:3px}}.cp b{{font-size:19px;white-space:nowrap}}.cp s{{font-size:14px;color:#6b6b6b}}.save{{font-size:13px;color:#1f7a4f;font-weight:600}}
.ca{{display:flex;align-items:center;gap:24px}}.acts{{display:flex;gap:20px;margin-left:auto}}.acts .lk{{font-size:14px}}
.ci.m{{padding:14px;gap:14px}}.ci.m img{{width:96px;height:96px}}.ci.m .cn b{{font-size:16px}}.ci.m .stock{{font-size:12px}}.ci.m .ca{{flex-wrap:wrap;gap:12px 16px}}.ci.m .cp.m{{flex-direction:column;align-items:flex-start;gap:1px}}.ci.m .cp b{{font-size:16px}}.ci.m .acts{{margin-left:0;width:100%;gap:18px}}.ci.m .stock{{align-items:flex-start}}
.cup{{display:flex;align-items:center;gap:16px;background:{SAGE};border-radius:16px;padding:16px 18px}}.cup img{{width:64px;height:64px;border-radius:10px;object-fit:cover}}.cup>div{{flex:1;display:flex;flex-direction:column;gap:3px;font-size:14px}}
.cup.m{{flex-wrap:wrap}}.cup.m>div{{width:200px}}.cup.m .btn{{width:100%}}
.cblk{{border:1.5px solid {LINE};border-radius:18px;padding:22px;display:flex;flex-direction:column;gap:12px}}.cblk h4{{font-size:18px}}.cblk h4 small{{font-weight:400}}.cblk h6{{font-size:14px}}
.bh{{display:flex;gap:12px;align-items:flex-start}}.bh>div{{display:flex;flex-direction:column;gap:3px}}.cblk .fld{{width:320px}}
.ta{{height:104px;border:1.5px solid #b9c2bd;border-radius:10px;padding:14px;display:flex;flex-direction:column;justify-content:space-between;font-size:15px}}.ta small{{align-self:flex-end;font-size:12px}}.ta .ph{{color:#6b6f6c}}
.cs{{width:480px;border:1.5px solid {LINE};border-radius:20px;padding:26px;display:flex;flex-direction:column;gap:12px;background:#fff;box-shadow:0 10px 30px rgba(15,31,27,.06)}}.cs h4{{font-size:20px}}
.btn.xl2{{height:56px;font-size:16px;margin-top:8px}}
.pays2{{display:flex;gap:6px;justify-content:center;align-items:center;flex-wrap:wrap;padding:4px 0}}.pays2 .pay:nth-child(4){{border:1px solid #ccc}}
.tl{{display:flex;flex-direction:column;gap:12px;padding:14px 0;border-top:1px solid {LINE};border-bottom:1px solid {LINE}}}.tl>span{{display:flex;gap:12px;align-items:center}}.tl>span>span{{display:flex;flex-direction:column;font-size:14px}}
.hp{{display:flex;gap:12px;align-items:center;background:{SAGE};border-radius:12px;padding:14px 16px}}.hp span{{display:flex;flex-direction:column;font-size:14px}}
.cs.m{{width:auto;box-shadow:none;padding:20px}}
.sv{{margin:40px 80px 0;border:1.5px solid {LINE};border-radius:18px;padding:22px}}.sv h3,.rh h3,.cats h3{{font-size:24px;font-weight:700}}
.svr{{display:flex;align-items:center;gap:18px;margin-top:14px}}.svr img{{width:96px;height:96px;border-radius:12px;object-fit:cover}}.svr>div{{flex:1;display:flex;flex-direction:column;gap:3px}}.pr2{{font-weight:700;color:{RUST}}}
.rl{{padding:44px 80px 0}}.rh{{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}}.rg{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}}
.rc{{display:flex;flex-direction:column;gap:4px;font-size:14px}}.rc img{{width:100%;height:290px;object-fit:cover;border-radius:16px;background:{SAGE};margin-bottom:6px}}.rc b{{font-size:16px}}.rc>span{{font-weight:700;color:{RUST};margin-bottom:8px}}.rc .btn{{align-self:flex-start}}
.emp{{display:flex;flex-direction:column;align-items:center;text-align:center;gap:14px;padding:70px 80px 20px}}.emp h1{{font-size:40px;font-weight:700;letter-spacing:-0.02em}}.emp p{{color:{MUT};font-size:16px}}.emp .eico{{width:96px;height:96px;border-radius:48px;background:{SAGE};display:flex;align-items:center;justify-content:center}}
.perk3{{display:flex;gap:28px;margin-top:22px;font-size:14px;color:{INK}}}.perk3 span{{display:inline-flex;gap:8px;align-items:center}}
.cats{{padding:50px 80px 0}}.cg{{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;margin-top:18px}}.cat{{display:flex;flex-direction:column;gap:10px;align-items:center;font-size:15px}}.cat img{{width:100%;height:190px;object-fit:cover;border-radius:16px;background:{SAGE}}}
/* mobile */
.cpage.m{{padding-bottom:40px}}.chd.m{{padding:0 16px}}.chd.m .stepper{{padding-top:16px}}.chd.m .tt{{margin:16px 0 12px}}.chd.m .tt h1{{font-size:28px}}.chd.m .tt h1 span{{font-size:16px}}.chd.m .dban{{font-size:13px;padding:12px 14px;align-items:flex-start}}
.mwrap{{padding:16px 16px 0;display:flex;flex-direction:column;gap:14px}}.mwrap .cblk{{padding:16px}}.mwrap .cblk .fld{{width:auto}}.mwrap .chips .ch{{min-width:72px;padding:9px 8px}}
.sv.m{{margin:28px 16px 0;padding:16px}}.sv.m .svr{{flex-wrap:wrap;gap:12px}}.sv.m .svr>div{{width:220px}}.sv.m .svr .btn{{width:100%}}.sv.m h3,.rl.m h3,.cats.m h3{{font-size:20px}}
.rl.m{{padding:28px 16px 0}}.rl.m .rg{{grid-template-columns:1fr 1fr;gap:14px}}.rl.m .rc img{{height:160px}}.rl.m .rc b{{font-size:14px}}
.emp.m{{padding:44px 20px 10px}}.emp.m h1{{font-size:28px}}.emp.m p{{font-size:14px}}.cta2.m{{flex-direction:column;width:100%}}.cta2.m .btn{{width:100%}}
.cats.m{{padding:30px 16px 0}}.cats.m .cg{{grid-template-columns:repeat(3,1fr);gap:12px}}.cats.m .cat img{{height:100px}}.cats.m .cat{{font-size:13px}}
.bar2{{background:transparent}}.msb{{height:96px;background:#fff;border-top:1px solid {LINE};box-shadow:0 -8px 24px rgba(15,31,27,.08);display:flex;align-items:center;gap:12px;padding:0 16px 14px}}.msb>span:first-child{{flex:1;display:flex;flex-direction:column}}.msb b{{font-size:18px}}.msb .btn{{width:170px}}
"""
doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Setinone cart page</title><style>{css}</style></head><body><div class="wrap">{"".join(screens)}</div></body></html>'
open(f'{OUT}/cartpage.html', 'w').write(doc)
print('screens', len(screens), len(doc))
