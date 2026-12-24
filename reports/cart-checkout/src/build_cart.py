"""Cart drawer + checkout flow for setinone.ae (desktop 1440 and mobile 390), as HTML for Figma import."""
import base64, io
from PIL import Image

S = '/tmp/claude-0/s/893947392972/scratchpad'
C = f'{S}/cart'
F = f'{S}/figma/fonts'

def img(path, size=240):
    im = Image.open(path).convert('RGB'); im.thumbnail((size, size))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=84)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

SOFA = img(f'{C}/img/sofa-crop.png', 300)
SIDE = img(f'{S}/assets/p-sideboard.jpg')
LOUNGE = img(f'{S}/assets/p-lounge.jpg')
WREATH = img(f'{S}/assets/xmas-wreath.jpg')
DINING = img(f'{S}/assets/p-dining.jpg')

G, INK, MUT, LINE, SAGE, RUST = '#13322b', '#0f1f1b', '#5c625e', '#dfe4e0', '#eef1ed', '#b54b26'
P = {
 'x': '<path d="M6 6l12 12M18 6 6 18"/>', 'check': '<path d="m5 12 5 5 9-10"/>', 'truck': '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>', 'lock': '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'tag': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.3"/>', 'chev': '<path d="m9 6 6 6-6 6"/>', 'chevd': '<path d="m6 9 6 6 6-6"/>', 'back': '<path d="m15 6-6 6 6 6"/>',
 'shield': '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6z"/>', 'ret': '<path d="M9 14 4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>', 'bag': '<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', 'wa': '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/>', 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>', 'plus': '<path d="M12 5v14M5 12h14"/>', 'minus': '<path d="M5 12h14"/>', 'card': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18"/>',
 'cal': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>', 'box': '<path d="M4 7l8-4 8 4v10l-8 4-8-4z"/><path d="M4 7l8 4 8-4M12 11v10"/>', 'undo': '<path d="M9 14 4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',
 'alert': '<path d="M12 4 2 20h20z"/><path d="M12 10v4M12 17h.01"/>', 'dl': '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
}
def I(k, s=20, c=INK, w=1.8):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{P[k]}</svg>'

def logo(sz=26):
    return f'<span class="logo" style="font-size:{sz}px">SETIN<span style="color:{RUST}">ONE</span></span>'
def tabby(): return '<span class="tabby">tabby</span>'
def tamara(): return '<span class="tamara">tamara</span>'
def badge(t, bg, fg='#fff'): return f'<span class="pay" style="background:{bg};color:{fg}">{t}</span>'
VISA, MC = badge('VISA', '#1a1f71'), badge('mastercard', '#f4f4f4', '#222')
def qty(n, sm=False): return f'<span class="qty{" sm" if sm else ""}"><span>{I("minus",16)}</span><b>{n}</b><span>{I("plus",16)}</span></span>'
def btn(t, kind='dark', extra=''): return f'<span class="btn {kind}" {extra}>{t}</span>'
def field(label, value='', hint='', w='', pre='', sel=False, ph=False):
    v = f'<span class="{ "ph" if ph else ""}">{value}</span>'
    return f'<div class="fld" style="{w}"><label>{label}</label><div class="inp">{pre}{v}{I("chevd",18,MUT) if sel else ""}</div>{f"<small>{hint}</small>" if hint else ""}</div>'

ITEMS = [dict(img=SOFA, brand='Conceptual', name='Moors Modular Sofa', meta='Colour: Tan leather · Size: One piece', price='7,150 AED', old='', q=1),
         dict(img=SIDE, brand='Homelves', name='Arco Sideboard - Green', meta='Colour: Green', price='4,199 AED', old='5,327 AED', q=1)]

def line(it, delivery=True, note='', qn=None):
    q = qn if qn is not None else it['q']
    old = f'<s>{it["old"]}</s>' if it['old'] else ''
    dl = f'<div class="dl">{I("truck",16,G)}<span>Delivery in 48 hours, assembly included</span></div>' if delivery else ''
    return f'''<div class="li"><img src="{it['img']}" alt="{it['name']}"><div class="lb">
<div class="lt"><div><small>{it['brand']}</small><b>{it['name']}</b><span class="meta">{it['meta']}</span></div><div class="pr"><b>{it['price']}</b>{old}</div></div>
{dl}{note}<div class="lc">{qty(q, True)}<span class="lk">{I("heart",16,MUT)}Save</span><span class="lk">Edit</span><span class="lk">Remove</span></div></div></div>'''

def drawer_head(title):
    return f'<div class="dh"><h3>{title}</h3><span class="ib">{I("x",22)}</span></div>'

def totals(sub='11,349 AED', disc=None, total=None, inst='2,837.25', delivery='Free'):
    d = f'<div class="tr"><span>Discount <span class="chip">{I("tag",14,G)}GIFT100 {I("x",12,MUT)}</span></span><b class="ok">−{disc}</b></div>' if disc else ''
    return f'''<div class="tr"><span>Subtotal</span><b>{sub}</b></div>{d}
<div class="tr"><span>Delivery and assembly</span><span>{delivery}</span></div>
{f'<div class="tr big"><span>Total</span><b>{total}</b></div>' if total else ''}
<div class="inst">{tabby()}{tamara()}<span>or 4 interest-free payments of <b>{inst} AED</b></span></div>'''

TRUST = f'<div class="trust"><span>{I("lock",15,MUT)}Secure checkout</span><span>{I("ret",15,MUT)}Easy returns</span><span>{I("shield",15,MUT)}2-year warranty</span></div>'

def drawer_footer(total_btn='11,349 AED', code_open=False, disc=None, total=None, sub='11,349 AED', inst='2,837.25', loading=False, compact=False):
    code = f'<div class="code">{I("tag",18,G)}<span>Add a discount code</span>{I("chevd",18,MUT)}</div>' if not code_open else ''
    cta = btn(f'Checkout · {total_btn}', 'dark wide') if not loading else btn('<span class="spin"></span>Updating your bag…', 'dark wide dim')
    return f'''<div class="df">{code}{totals(sub, disc, total, inst)}<div class="note">Prices include VAT</div>{cta}
<div class="xp">{btn("Apple Pay","apple")}{btn("G Pay","gpay")}</div>{'' if compact else '<div class="cont">Continue shopping</div>' + TRUST}</div>'''

screens = []
def screen(name, w, h, body, cls=''):
    screens.append(f'<div class="screen {cls}" data-name="{name}" style="width:{w}px;{"height:%dpx;" % h if h else ""}">{body}</div>')

# ---------- Desktop drawer: just added ----------
upsell = f'''<div class="up"><b>Complete the set</b><div class="ur"><img src="{SOFA}" alt="Moors Modular Sofa"><div><span>Add a second piece: two make a 210 cm sofa.</span><small>Together 14,300 AED</small></div>{btn(I("plus",16,G)+"Add","line sm")}</div></div>'''
screen('Drawer · just added', 480, 900, f'''{drawer_head("Your bag (2)")}
<div class="ok-bar">{I("check",18,"#fff",2.6)}<span><b>Moors Modular Sofa</b> was added to your bag</span></div>
<div class="db">{line(ITEMS[0])}{line(ITEMS[1])}{upsell}</div>{drawer_footer()}''', 'drawer')

# ---------- Drawer: empty ----------
pop = ''.join(f'<div class="pc"><img src="{i}" alt="{n}"><small>{b}</small><b>{n}</b><span>{p}</span></div>' for i, b, n, p in [(SOFA, 'Conceptual', 'Moors Modular Sofa', '7,150 AED'), (LOUNGE, 'Conceptual', 'Molaro Lounge Chair', '10,400 AED'), (SIDE, 'Homelves', 'Arco Sideboard - Green', '4,199 AED'), (WREATH, 'Homelves', 'Red Berry Wreath', '349 AED')])
screen('Drawer · empty', 480, 900, f'''{drawer_head("Your bag")}<div class="empty"><span class="eico">{I("bag",36,G,1.6)}</span><h4>Your bag is empty</h4>
<p>Pieces you add will show here. Things you saved are in your wishlist.</p>{btn("Continue shopping","dark")}<span class="lk2">{I("heart",16,G)}View wishlist (3)</span></div>
<div class="pop"><h5>Popular right now</h5><div class="pg">{pop}</div></div>''', 'drawer')

# ---------- Drawer: states ----------
stock = f'<div class="warn">{I("alert",16,"#9a5b00")}<span>Only 2 left. We set the quantity to 2.</span></div>'
undo = f'<div class="undo"><span>{I("check",16,"#fff",2.4)}Arco Sideboard - Green removed</span><b>{I("undo",16,"#fff")}Undo</b></div>'
screen('Drawer · states (stock limit, removed with undo, code applied, updating)', 480, 900, f'''{drawer_head("Your bag (2)")}
<div class="db">{line(ITEMS[0], note=stock, qn=2)}{undo}
<div class="codeok">{I("tag",18,G)}<span><b>GIFT100</b> applied: 100 AED off</span><span class="lk">Remove</span></div></div>
{drawer_footer(total_btn="14,200 AED", code_open=True, disc="100 AED", total="14,200 AED", sub="14,300 AED", inst="3,550", loading=True)}''', 'drawer')

# ---------- Checkout parts ----------
def stepper(active, mobile=False):
    names = ['Bag', 'Details', 'Payment', 'Done']
    out = []
    for i, n in enumerate(names):
        st = 'done' if i < active else ('on' if i == active else '')
        dot = I('check', 14, '#fff', 3) if i < active else str(i + 1)
        out.append(f'<span class="st {st}"><i>{dot}</i>{n}</span>')
    return f'<div class="stepper{" m" if mobile else ""}">' + '<span class="sl"></span>'.join(out) + '</div>'

def co_header(mobile=False):
    if mobile:
        return f'<div class="coh m"><span class="ib">{I("back",22)}</span>{logo(22)}<span class="ib">{I("lock",20,G)}</span></div>'
    return f'<div class="coh"><span class="lk2">{I("back",18,G)}Back to bag</span>{logo(30)}<span class="sec">{I("lock",18,G)}Secure checkout</span></div>'

def summary(mobile=False, done=False):
    rows = ''.join(f'<div class="sr"><span class="si"><img src="{it["img"]}" alt="{it["name"]}"><em>{it["q"]}</em></span><span class="sn"><b>{it["name"]}</b><small>{it["meta"]}</small></span><b>{it["price"]}</b></div>' for it in ITEMS)
    code = '' if done else f'<div class="cd"><div class="inp"><span class="ph">Discount code</span></div>{btn("Apply","line sm")}</div>'
    return f'''<div class="sum{" m" if mobile else ""}"><h4>Order summary (2)</h4>{rows}{code}
<div class="tr"><span>Subtotal</span><b>11,349 AED</b></div><div class="tr"><span>Delivery and assembly</span><b>Free</b></div>
<div class="tr big"><span>Total <small>VAT included</small></span><b>11,349 AED</b></div>
<div class="inst">{tabby()}{tamara()}<span>or 4 interest-free payments of <b>2,837.25 AED</b></span></div>{TRUST}</div>'''

def express(mobile=False):
    return f'''<div class="exp"><h5>Express checkout</h5><div class="xp3{" m" if mobile else ""}">{btn("Apple Pay","apple")}{btn("G Pay","gpay")}{btn("tabby","tabbyb")}</div>
<div class="or"><span></span>or enter your details<span></span></div></div>'''

def details_form(mobile=False):
    two = 'two' if not mobile else 'one'
    days = ''.join(f'<span class="ch{" on" if i == 0 else ""}"><b>{d}</b><small>{n}</small></span>' for i, (d, n) in enumerate([('Thu 31', 'Dec'), ('Sat 2', 'Jan'), ('Sun 3', 'Jan'), ('Mon 4', 'Jan')]))
    times = ''.join(f'<span class="ch t{" on" if i == 0 else ""}">{t}</span>' for i, t in enumerate(['9 am – 1 pm', '1 pm – 5 pm', '5 pm – 9 pm']))
    return f'''{express(mobile)}
<div class="blk"><h4>Contact</h4><div class="{two}">{field("Mobile number", "50 123 4567", "For delivery updates by SMS and WhatsApp", pre='<span class="pre">🇦🇪 +971</span>')}{field("Email", "layla@example.com", "For your receipt")}</div>
<label class="cb"><i></i>Email me new arrivals and offers</label></div>
<div class="blk"><h4>Delivery address</h4>{field("Full name", "Layla Hassan")}
<div class="{two}">{field("Emirate", "Dubai", sel=True)}{field("Area", "Dubai Marina", sel=True)}</div>
<div class="{two}">{field("Building or villa", "Marina Gate 1")}{field("Apartment and floor", "2304, floor 23")}</div>
{field("Landmark or note for the driver (optional)", "e.g. use the service lift", ph=True)}
<div class="row"><span class="lk2">{I("pin",16,G)}Use my location</span><label class="cb on"><i>{I("check",12,"#fff",3)}</i>Save this address</label></div></div>
<div class="blk"><h4>Delivery and assembly</h4><div class="infob">{I("truck",20,G)}<span><b>Delivered and assembled by our team, free</b><small>Pick a day and a time window. We confirm by SMS the day before.</small></span></div>
<h6>Day</h6><div class="chips">{days}</div><h6>Time</h6><div class="chips">{times}</div></div>'''

def recap():
    rows = [('Contact', '+971 50 123 4567 · layla@example.com'), ('Deliver to', 'Layla Hassan, Marina Gate 1, apartment 2304, Dubai Marina, Dubai'), ('Delivery', 'Thu 31 Dec, 9 am – 1 pm · assembly included')]
    return '<div class="recap">' + ''.join(f'<div class="rr"><small>{a}</small><span>{b}</span><span class="lk">Change</span></div>' for a, b in rows) + '</div>'

def pay_form(mobile=False):
    two = 'two' if not mobile else 'two'
    return f'''{recap()}<div class="blk"><h4>Payment</h4><p class="mut">All payments are encrypted. Pick one.</p>
<div class="pm on"><div class="ph2"><i class="rad on"></i><b>Credit or debit card</b><span class="pays">{VISA}{MC}</span></div>
<div class="pbody">{field("Card number", "1234 5678 9012 3456", pre=I("card",18,MUT), ph=True)}<div class="{two}">{field("Expiry", "MM / YY", ph=True)}{field("Security code", "CVC", ph=True)}</div>{field("Name on card", "Layla Hassan")}</div></div>
<div class="pm"><div class="ph2"><i class="rad"></i><b>Apple Pay</b><span class="pays">{badge(" Pay","#000")}</span></div></div>
<div class="pm"><div class="ph2"><i class="rad"></i><b>Pay in 4, no interest</b><span class="pays">{tabby()}</span></div><small class="pms">4 payments of 2,837.25 AED. First payment today.</small></div>
<div class="pm"><div class="ph2"><i class="rad"></i><b>Split in 3 or 4, no interest</b><span class="pays">{tamara()}</span></div><small class="pms">Choose your plan on the next screen.</small></div>
<label class="cb on" style="margin-top:18px"><i>{I("check",12,"#fff",3)}</i>Billing address is the same as delivery</label></div>'''

# ---------- Desktop checkout: details ----------
foot = f'<div class="cof"><span>Refund policy</span><span>Privacy policy</span><span>Terms</span><span class="lk2">{I("wa",16,G)}Need help? WhatsApp +971 50 994 8983</span></div>'
screen('Checkout · details and delivery (desktop)', 1440, None, f'''{co_header()}{stepper(1)}<div class="co"><div class="main">{details_form()}
{btn("Continue to payment", "dark wide xl")}<p class="mut c">You won't be charged yet.</p></div>{summary()}</div>{foot}''', 'page')

# ---------- Desktop checkout: payment ----------
screen('Checkout · payment (desktop)', 1440, None, f'''{co_header()}{stepper(2)}<div class="co"><div class="main">{pay_form()}
{btn(I("lock",18,"#fff")+"Pay 11,349 AED", "dark wide xl")}<p class="mut c">By paying you agree to our terms and refund policy.</p></div>{summary()}</div>{foot}''', 'page')

# ---------- Desktop: confirmation ----------
track = ''.join(f'<div class="tk {s}"><i>{I("check",14,"#fff",3) if s=="done" else ""}</i><b>{t}</b><small>{d}</small></div>' for t, d, s in [('Order placed', 'Today', 'done'), ('Preparing', 'Our team packs and checks', ''), ('Out for delivery', 'Thu 31 Dec, 9 am – 1 pm', ''), ('Delivered and assembled', 'We set it up and take the packaging', '')])
items_done = ''.join(f'<div class="sr"><span class="si"><img src="{it["img"]}" alt="{it["name"]}"><em>{it["q"]}</em></span><span class="sn"><b>{it["name"]}</b><small>{it["brand"]} · {it["meta"]}</small></span><b>{it["price"]}</b></div>' for it in ITEMS)
def confirm(mobile=False):
    return f'''<div class="cf{" m" if mobile else ""}"><span class="big-ok">{I("check",34,"#fff",2.6)}</span><h1>Thank you, Layla. Your order is confirmed.</h1>
<p>Order <b>SET-104582</b>. We sent the receipt to layla@example.com and a text to +971 50 123 4567.</p>
<div class="track{" m" if mobile else ""}">{track}</div>
<div class="cgrid{" m" if mobile else ""}"><div class="cc"><h5>{I("pin",18,G)}Delivery</h5><span>Layla Hassan<br>Marina Gate 1, apartment 2304<br>Dubai Marina, Dubai</span><span class="hl">{I("cal",16,G)}Thu 31 Dec, 9 am – 1 pm</span><span class="lk">Change delivery day</span></div>
<div class="cc"><h5>{I("card",18,G)}Payment</h5><span>Visa ending 4242</span><span>Total paid <b>11,349 AED</b>, VAT included</span><span class="lk2">{I("dl",16,G)}Download invoice (PDF)</span></div></div>
<div class="cc items"><h5>{I("box",18,G)}Your pieces (2)</h5>{items_done}</div>
<div class="cta2">{btn("Track my order","dark")}{btn("Continue shopping","line")}</div>
<div class="help"><span><b>Need a hand?</b><small>Ask about your order or delivery.</small></span><span class="lk2">{I("wa",16,G)}+971 50 994 8983</span><span class="lk2">{I("mail",16,G)}customerservice@setinone.ae</span></div>
<div class="appb"><span><b>Track it in the app</b><small>Live delivery updates, and 50 AED off your first app order.</small></span><span class="stores">{btn("App Store","apple sm")}{btn("Google Play","apple sm")}</span></div></div>'''
screen('Order confirmed (desktop)', 1440, None, f'{co_header()}{stepper(4)}{confirm()}{foot}', 'page')

# ---------- Mobile ----------
screen('Mobile · sticky add-to-cart bar', 390, 96, f'''<div class="sticky"><img src="{SOFA}" alt="Moors Modular Sofa"><span><small>Moors Modular Sofa</small><b>7,150 AED</b></span>{btn("Add to cart","dark")}</div>''', 'bar')
screen('Mobile · bag sheet (just added)', 390, 796, f'''<div class="grab"></div>{drawer_head("Your bag (2)")}
<div class="ok-bar">{I("check",18,"#fff",2.6)}<span><b>Moors Modular Sofa</b> was added</span></div>
<div class="db">{line(ITEMS[0])}{line(ITEMS[1], delivery=False)}{upsell}</div>{drawer_footer(compact=True)}''', 'drawer msheet')
msum = f'<div class="msum"><span>{I("bag",18,G)}Show order summary {I("chevd",16,G)}</span><b>11,349 AED</b></div>'
screen('Mobile · checkout details', 390, None, f'''{co_header(True)}{stepper(1, True)}{msum}<div class="mm">{details_form(True)}</div>
<div class="msticky"><span><small>Total, VAT included</small><b>11,349 AED</b></span>{btn("Continue to payment","dark")}</div>''', 'mpage')
screen('Mobile · payment', 390, None, f'''{co_header(True)}{stepper(2, True)}{msum}<div class="mm">{pay_form(True)}</div>
<div class="msticky"><span><small>Total, VAT included</small><b>11,349 AED</b></span>{btn(I("lock",16,"#fff")+"Pay now","dark")}</div>''', 'mpage')
screen('Mobile · order confirmed', 390, None, f'{co_header(True)}{confirm(True)}', 'mpage')

css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/inter.woff2','rb').read()).decode()}) format('woff2')}}
*{{box-sizing:border-box}}body{{margin:0;background:#cfd5d1;font-family:Inter,sans-serif;color:{INK};font-size:15px}}
.wrap{{display:flex;flex-wrap:wrap;gap:60px;padding:40px;align-items:flex-start}}
.screen{{background:#fff;position:relative;overflow:hidden;flex:none}}
h1,h3,h4,h5,h6,p{{margin:0}}b{{font-weight:600}}small{{font-size:13px;color:{MUT}}}
.logo{{font-weight:800;letter-spacing:-0.02em;color:{G}}}
.ib{{width:44px;height:44px;display:flex;align-items:center;justify-content:center;border-radius:22px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:48px;padding:0 24px;border-radius:999px;font-weight:600;font-size:15px;white-space:nowrap}}
.btn.dark{{background:{G};color:#fff}}.btn.line{{border:1.5px solid {G};color:{G};background:#fff}}.btn.sm{{height:38px;padding:0 16px;font-size:14px}}
.btn.wide{{display:flex;width:100%}}.btn.xl{{height:56px;font-size:16px;margin-top:28px}}.btn.dim{{background:#4d6560}}
.btn.apple{{background:#000;color:#fff}}.btn.gpay{{background:#fff;border:1.5px solid #c9cfcb;color:#222}}.btn.tabbyb{{background:#3bffc1;color:#0f1f1b;font-weight:800}}
.spin{{width:16px;height:16px;border-radius:50%;border:2px solid rgba(255,255,255,.35);border-top-color:#fff}}
.tabby{{background:#3bffc1;color:#0f1f1b;font-weight:800;font-size:12px;border-radius:6px;padding:3px 7px}}
.tamara{{background:linear-gradient(90deg,#f6c5d8,#d6c6f6,#f9dcbf);color:#2b1d2e;font-weight:800;font-size:12px;border-radius:6px;padding:3px 7px}}
.pay{{font-size:11px;font-weight:800;border-radius:5px;padding:4px 7px;letter-spacing:.02em}}
.qty{{display:inline-flex;align-items:center;gap:14px;height:40px;border:1.5px solid {G};border-radius:999px;padding:0 12px}}.qty.sm{{height:34px;gap:12px;padding:0 10px}}.qty b{{font-size:15px;min-width:10px;text-align:center}}.qty span{{display:flex}}
/* drawer */
.drawer{{display:flex;flex-direction:column;box-shadow:-12px 0 40px rgba(15,31,27,.18)}}
.dh{{display:flex;justify-content:space-between;align-items:center;padding:16px 16px 12px 24px;border-bottom:1px solid {LINE}}}.dh h3{{font-size:22px;font-weight:700}}
.ok-bar{{display:flex;align-items:center;gap:10px;background:{G};color:#fff;margin:14px 24px 0;padding:11px 14px;border-radius:12px;font-size:14px}}.ok-bar b{{font-weight:700}}
.db{{padding:4px 24px 0;display:flex;flex-direction:column;flex:1}}
.li{{display:flex;gap:14px;padding:16px 0;border-bottom:1px solid {LINE}}}.li img{{width:92px;height:92px;border-radius:12px;object-fit:cover;background:{SAGE};flex:none}}
.lb{{flex:1;display:flex;flex-direction:column;gap:7px}}.lt{{display:flex;justify-content:space-between;gap:10px}}.lt>div:first-child{{display:flex;flex-direction:column;gap:2px}}
.lt b{{font-size:15px}}.meta{{font-size:13px;color:{MUT}}}.pr{{display:flex;flex-direction:column;align-items:flex-end;gap:2px}}.pr b{{font-size:15px;white-space:nowrap}}.pr s{{font-size:13px;color:#6b6b6b}}
.dl{{display:flex;align-items:center;gap:6px;font-size:13px;color:{G}}}
.lc{{display:flex;align-items:center;gap:16px}}.lk{{display:inline-flex;align-items:center;gap:5px;font-size:13px;color:{INK};text-decoration:underline;text-underline-offset:3px}}
.lk2{{display:inline-flex;align-items:center;gap:6px;font-size:14px;color:{G};font-weight:600}}
.up{{background:{SAGE};border-radius:14px;padding:14px;margin-top:14px}}.up b{{font-size:14px}}.ur{{display:flex;align-items:center;gap:12px;margin-top:10px}}.ur img{{width:52px;height:52px;border-radius:10px;object-fit:cover}}
.ur>div{{flex:1;display:flex;flex-direction:column;gap:2px;font-size:13px}}
.df{{border-top:1px solid {LINE};padding:14px 24px 16px;display:flex;flex-direction:column;gap:8px;background:#fff}}
.code{{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:600;padding-bottom:10px;border-bottom:1px solid {LINE}}}.code span{{flex:1}}
.tr{{display:flex;justify-content:space-between;align-items:center;font-size:14px}}.tr.big{{font-size:17px;padding-top:8px;border-top:1px solid {LINE};margin-top:4px}}.tr.big b{{font-size:20px;font-weight:700}}.tr small{{font-size:12px;margin-left:6px}}
.ok{{color:#1f7a4f}}.chip{{display:inline-flex;align-items:center;gap:5px;background:{SAGE};border-radius:999px;padding:3px 10px;font-size:12px;font-weight:700;margin-left:8px}}
.inst{{display:flex;align-items:center;gap:6px;font-size:13px;color:{MUT};flex-wrap:wrap}}.inst b{{color:{INK}}}
.note{{font-size:12px;color:{MUT}}}
.xp{{display:flex;gap:10px}}.xp .btn{{flex:1;height:44px}}
.cont{{text-align:center;font-size:14px;font-weight:600;color:{G};text-decoration:underline;text-underline-offset:3px}}
.trust{{display:flex;justify-content:center;gap:16px;font-size:12px;color:{MUT};padding-top:4px}}.trust span{{display:inline-flex;align-items:center;gap:5px}}
.empty{{display:flex;flex-direction:column;align-items:center;text-align:center;gap:12px;padding:44px 40px 30px}}.eico{{width:80px;height:80px;border-radius:40px;background:{SAGE};display:flex;align-items:center;justify-content:center}}
.empty h4{{font-size:20px}}.empty p{{color:{MUT};font-size:14px;line-height:1.5}}
.pop{{padding:0 24px}}.pop h5{{font-size:16px;margin-bottom:12px}}.pg{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.pc{{display:flex;flex-direction:column;gap:3px;font-size:13px}}.pc img{{width:100%;height:120px;object-fit:cover;border-radius:12px;background:{SAGE};margin-bottom:4px}}.pc span{{font-weight:700;color:{RUST}}}
.warn{{display:flex;align-items:center;gap:8px;background:#fff4dc;color:#6a4100;border-radius:10px;padding:8px 10px;font-size:13px}}
.undo{{display:flex;justify-content:space-between;align-items:center;background:{INK};color:#fff;border-radius:12px;padding:12px 14px;margin-top:14px;font-size:14px}}.undo span,.undo b{{display:inline-flex;align-items:center;gap:8px}}
.codeok{{display:flex;align-items:center;gap:10px;border:1.5px dashed {G};border-radius:12px;padding:12px 14px;margin-top:14px;font-size:14px}}.codeok span:nth-child(2){{flex:1}}
/* checkout */
.coh{{display:flex;justify-content:space-between;align-items:center;height:84px;padding:0 120px;border-bottom:1px solid {LINE}}}.coh .sec{{display:inline-flex;gap:8px;align-items:center;font-size:14px;font-weight:600;color:{G}}}
.coh.m{{height:60px;padding:0 6px}}
.stepper{{display:flex;align-items:center;justify-content:center;gap:12px;padding:26px 0 6px}}.st{{display:inline-flex;align-items:center;gap:8px;font-size:14px;color:{MUT}}}
.st i{{width:26px;height:26px;border-radius:13px;border:1.5px solid #b9c2bd;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:13px;font-weight:700}}
.st.on{{color:{INK};font-weight:700}}.st.on i{{border-color:{G};background:{G};color:#fff}}.st.done i{{background:{G};border-color:{G}}}.st.done{{color:{INK}}}
.sl{{width:56px;height:1.5px;background:#c9d0cc}}.stepper.m{{gap:6px;padding:14px 0 4px}}.stepper.m .sl{{width:16px}}.stepper.m .st{{font-size:12px;gap:5px}}.stepper.m .st i{{width:22px;height:22px;font-size:11px}}
.co{{display:flex;gap:80px;padding:30px 120px 60px;align-items:flex-start}}.main{{width:720px}}
.exp h5,.blk h4{{font-size:20px;font-weight:700;margin-bottom:16px}}.exp h5{{font-size:16px;margin-bottom:12px}}
.xp3{{display:flex;gap:12px}}.xp3 .btn{{flex:1;height:50px}}.xp3.m{{flex-direction:column;gap:10px}}.xp3.m .btn{{flex:none;width:100%;height:48px}}
.or{{display:flex;align-items:center;gap:14px;font-size:13px;color:{MUT};margin:22px 0 4px}}.or span{{flex:1;height:1px;background:{LINE}}}
.blk{{padding-top:30px;display:flex;flex-direction:column;gap:14px}}.blk h6{{font-size:14px;margin-top:4px}}
.two{{display:flex;gap:14px}}.two>.fld{{flex:1}}.one{{display:flex;flex-direction:column;gap:14px}}
.fld{{display:flex;flex-direction:column;gap:6px}}.fld label{{font-size:13px;font-weight:600}}.fld small{{font-size:12px}}
.inp{{height:50px;border:1.5px solid #b9c2bd;border-radius:10px;display:flex;align-items:center;gap:10px;padding:0 14px;font-size:15px}}.inp span{{flex:1}}.inp .ph{{color:#6b6f6c}}
.pre{{flex:none!important;padding-right:10px;border-right:1px solid {LINE};font-weight:600}}
.cb{{display:flex;align-items:center;gap:10px;font-size:14px}}.cb i{{width:20px;height:20px;border-radius:5px;border:1.5px solid #8f9a94;display:flex;align-items:center;justify-content:center}}.cb.on i{{background:{G};border-color:{G}}}
.row{{display:flex;justify-content:space-between;align-items:center}}
.infob{{display:flex;gap:12px;background:{SAGE};border-radius:12px;padding:14px 16px}}.infob span{{display:flex;flex-direction:column;gap:3px;font-size:14px}}
.chips{{display:flex;gap:10px;flex-wrap:wrap}}.ch{{border:1.5px solid #b9c2bd;border-radius:12px;padding:10px 16px;display:flex;flex-direction:column;align-items:center;gap:2px;min-width:92px;font-size:14px}}
.ch.t{{flex-direction:row;font-weight:600}}.ch.on{{border-color:{G};background:{SAGE};box-shadow:inset 0 0 0 1px {G}}}
.mut{{color:{MUT};font-size:14px}}.mut.c{{text-align:center;margin-top:12px}}
.sum{{width:440px;background:{SAGE};border-radius:20px;padding:26px;display:flex;flex-direction:column;gap:12px}}.sum h4{{font-size:18px;margin-bottom:4px}}
.sr{{display:flex;align-items:center;gap:12px;font-size:14px}}.si{{position:relative;flex:none}}.si img{{width:64px;height:64px;border-radius:10px;object-fit:cover;background:#fff}}
.si em{{position:absolute;top:-6px;right:-6px;width:22px;height:22px;border-radius:11px;background:{INK};color:#fff;font-size:12px;font-style:normal;font-weight:700;display:flex;align-items:center;justify-content:center}}
.sn{{flex:1;display:flex;flex-direction:column;gap:2px}}
.cd{{display:flex;gap:10px;padding:6px 0 8px;border-bottom:1px solid #d3dad5}}.cd .inp{{flex:1;background:#fff;height:44px}}.cd .btn{{height:44px}}
.cof{{display:flex;gap:24px;align-items:center;padding:22px 120px;border-top:1px solid {LINE};font-size:13px;color:{MUT}}}.cof .lk2{{margin-left:auto}}
.recap{{border:1.5px solid {LINE};border-radius:14px;padding:4px 18px}}.rr{{display:grid;grid-template-columns:110px 1fr auto;gap:14px;padding:13px 0;font-size:14px;align-items:center}}.rr+.rr{{border-top:1px solid {LINE}}}
.pm{{border:1.5px solid #c9d0cc;border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:6px}}.pm.on{{border-color:{G};box-shadow:inset 0 0 0 1px {G}}}
.ph2{{display:flex;align-items:center;gap:12px;font-size:15px}}.ph2 b{{flex:1}}.pays{{display:flex;gap:6px}}.pms{{padding-left:32px}}
.rad{{width:20px;height:20px;border-radius:10px;border:1.5px solid #8f9a94;flex:none}}.rad.on{{border:6px solid {G}}}
.pbody{{display:flex;flex-direction:column;gap:12px;padding-top:12px}}
.cf{{width:900px;margin:0 auto;padding:30px 0 50px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center}}
.big-ok{{width:72px;height:72px;border-radius:36px;background:{G};display:flex;align-items:center;justify-content:center}}
.cf h1{{font-size:36px;font-weight:700;letter-spacing:-0.02em;line-height:1.15}}.cf p{{color:{MUT};font-size:16px;line-height:1.5;max-width:640px}}.cf p b{{color:{INK}}}
.track{{display:flex;width:100%;margin:18px 0 6px;text-align:left}}.tk{{flex:1;display:flex;flex-direction:column;gap:4px;padding-top:30px;position:relative;border-top:3px solid #d3dad5}}.tk.done{{border-top-color:{G}}}
.tk i{{position:absolute;top:-14px;left:0;width:26px;height:26px;border-radius:13px;background:#fff;border:2px solid #b9c2bd;display:flex;align-items:center;justify-content:center}}.tk.done i{{background:{G};border-color:{G}}}.tk b{{font-size:15px}}
.cgrid{{display:flex;gap:20px;width:100%;text-align:left}}.cc{{flex:1;background:{SAGE};border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:8px;font-size:14px;line-height:1.5}}
.cc h5{{display:flex;align-items:center;gap:8px;font-size:16px}}.cc.items{{width:100%;text-align:left;gap:12px}}.hl{{display:inline-flex;align-items:center;gap:6px;font-weight:600;color:{G}}}
.cta2{{display:flex;gap:12px;margin-top:6px}}
.help{{display:flex;align-items:center;gap:24px;width:100%;border:1.5px solid {LINE};border-radius:16px;padding:16px 20px;text-align:left}}.help>span:first-child{{display:flex;flex-direction:column;flex:1}}
.appb{{display:flex;align-items:center;gap:20px;width:100%;background:{G};color:#fff;border-radius:16px;padding:20px 24px;text-align:left}}.appb>span:first-child{{display:flex;flex-direction:column;gap:4px;flex:1}}.appb small{{color:#cfe0d9}}.stores{{display:flex;gap:10px}}
/* mobile */
.bar{{background:transparent}}.sticky{{position:absolute;left:0;right:0;bottom:0;height:96px;background:#fff;border-top:1px solid {LINE};box-shadow:0 -8px 24px rgba(15,31,27,.08);display:flex;align-items:center;gap:12px;padding:0 16px 14px}}
.sticky img{{width:48px;height:48px;border-radius:10px;object-fit:cover}}.sticky>span:nth-child(2){{flex:1;display:flex;flex-direction:column}}.sticky b{{font-size:17px}}.sticky .btn{{height:48px;padding:0 22px}}
.msheet{{border-radius:22px 22px 0 0;box-shadow:0 -12px 40px rgba(15,31,27,.2)}}.grab{{width:40px;height:5px;border-radius:3px;background:#c9d0cc;margin:8px auto 0}}
.msheet .dh{{padding:6px 8px 10px 16px}}.msheet .ok-bar{{margin:12px 16px 0}}.msheet .db{{padding:0 16px}}.msheet .df{{padding:12px 16px 22px}}.msheet .li img{{width:76px;height:76px}}.msheet .li{{padding:12px 0}}.msheet .up{{margin-top:10px;padding:12px}}.msheet .trust{{gap:10px;font-size:11px}}
.msum{{display:flex;justify-content:space-between;align-items:center;background:{SAGE};padding:14px 16px;margin-top:12px;font-size:14px}}.msum span{{display:inline-flex;align-items:center;gap:6px;color:{G};font-weight:600}}
.mm{{padding:20px 16px 130px}}.mm .blk{{padding-top:26px}}.mm .chips .ch{{min-width:74px;padding:9px 10px}}.mm .rr{{grid-template-columns:80px 1fr auto;gap:10px;font-size:13px}}
.msticky{{position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid {LINE};box-shadow:0 -8px 24px rgba(15,31,27,.08);display:flex;align-items:center;gap:12px;padding:12px 16px 24px}}
.msticky>span:first-child{{flex:1;display:flex;flex-direction:column}}.msticky b{{font-size:18px}}
.cf.m{{width:auto;padding:22px 16px 40px;gap:14px}}.cf.m h1{{font-size:26px}}.cf.m p{{font-size:14px}}
.track.m{{flex-direction:column;gap:0;margin:8px 0}}.track.m .tk{{border-top:none;border-left:3px solid #d3dad5;padding:0 0 18px 24px;margin-left:12px}}.track.m .tk.done{{border-left-color:{G}}}.track.m .tk i{{top:-2px;left:-14px}}
.cgrid.m{{flex-direction:column}}.cf.m .help{{flex-direction:column;align-items:flex-start;gap:8px}}.cf.m .appb{{flex-direction:column;align-items:flex-start}}.cf.m .cta2{{flex-direction:column;width:100%}}.cf.m .cta2 .btn{{width:100%}}
"""
doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Setinone cart and checkout</title><style>{css}</style></head><body><div class="wrap">{"".join(screens)}</div></body></html>'
open(f'{C}/cart.html', 'w').write(doc)
print(len(screens), len(doc))
