"""Fixed mobile flow: designed iPhone screens (390x844) in the Setinone modern style, for Figma import."""
import base64, html, io
from PIL import Image

A = '/tmp/claude-0/s/893947392972/scratchpad/assets'
X = '/tmp/claude-0/s/893947392972/scratchpad/fixed'
F = '/tmp/claude-0/s/893947392972/scratchpad/figma/fonts'
e = html.escape
_cache = {}
def img(path, w=600):
    key = (path, w)
    if key not in _cache:
        im = Image.open(path).convert('RGB')
        if im.width > w: im = im.resize((w, int(im.height * w / im.width)))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=82)
        _cache[key] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    return _cache[key]
a = lambda n, w=600: img(f'{A}/{n}.jpg', w)
CEL, CEL2, LG = img(f'{X}/celon1.jpg'), img(f'{X}/celon2.jpg'), img(f'{X}/lg.jpg')

INK, G, R, MUT, TILE, SAGE, LINE = '#0f1f1b', '#13322b', '#c4502a', '#4f5a55', '#f3f4f1', '#dfe7e2', '#e3e7e4'
ic = {
 'search': '<path d="M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM20 20l-4-4"/>',
 'cam': '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 'bag': '<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 'home': '<path d="M4 11l8-6 8 6v9h-5v-6H9v6H4z"/>',
 'grid': '<path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 'back': '<path d="M15 5l-7 7 7 7"/>', 'chev': '<path d="M9 5l7 7-7 7"/>', 'down': '<path d="M6 9l6 6 6-6"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>', 'check': '<path d="M5 12l5 5 9-10"/>', 'share': '<path d="M12 3v12M7 8l5-5 5 5M5 14v6h14v-6"/>',
 'truck': '<path d="M3 7h11v9H3z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 'card': '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18"/>', 'spark': '<path d="M12 3l1.8 4.6L18 9l-4.2 1.4L12 15l-1.8-4.6L6 9l4.2-1.4z"/>',
 'clock': '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>', 'filter': '<path d="M4 6h16M7 12h10M10 18h4"/>', 'sort': '<path d="M7 4v16M3 16l4 4 4-4M17 20V4M13 8l4-4 4 4"/>',
}
def I(n, s=20, c=INK, w=1.8): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{ic[n]}</svg>'

def header(back=None, title=None, badge=0):
    left = f'<span class="ib">{I("back")}</span><b style="font-size:17px">{e(title)}</b>' if back else '<span class="logo">SETIN<i>ONE</i></span>'
    bdg = f'<span class="bdg">{badge}</span>' if badge else ''
    return f'<div class="hd"><div class="hl">{left}</div><div class="hr"><span class="ib">{I("heart")}</span><span class="ib" style="position:relative">{I("bag")}{bdg}</span></div></div>'

def tabs(active):
    items = [('home', 'Home'), ('grid', 'Shop'), ('search', 'Search'), ('heart', 'Saved'), ('user', 'Account')]
    cells = ''.join(f'<span class="tb{" on" if n == active else ""}">{I(k, 22, INK if n == active else "#6b7570")}{n}</span>' for k, n in items)
    return f'<div class="tabs">{cells}</div>'

def phone(inner, extra=''):
    return f'<div class="phone">{inner}{extra}</div>'

def prodcard(src, brand, name, price, tag='', tagc=''):
    t = f'<span class="tag" style="{tagc}">{e(tag)}</span>' if tag else ''
    return f'''<div class="pc"><div class="pim"><img src="{src}" alt="">{t}<span class="sv">{I("heart",16)}</span><span class="qa">{I("plus",16,"#fff",2.4)}</span></div>
<span class="br">{e(brand)}</span><span class="pn">{e(name)}</span><span class="pr">{e(price)}</span></div>'''

# ---------- screens ----------
s1 = phone(f'''{header()}
<div class="pad"><div class="srch">{I("search",18)}<span>Search sofas, lamps, brands</span><span class="camb">{I("cam",17,"#fff")}</span></div></div>
<div class="stories">{''.join(f'<span class="st"><span class="ring" style="border-color:{c}"><img src="{s}" alt=""></span>{n}</span>' for n, s, c in [("Christmas", a("xmas-snow",200), R), ("New in", a("p-lounge",200), R), ("Living", a("hero-sofa",300), G), ("Bedroom", a("room-bedroom",300), G), ("Dining", a("room-dining",300), G)])}</div>
<div class="hero"><img src="{a("hero-sofa",800)}" alt=""><div class="prog"><i class="on"></i><i></i><i></i></div>
<div class="glass"><span class="eyb">New season living</span><h2>Furniture &amp; décor from 100+ brands</h2><p>Curated for every room. Delivered across the UAE.</p><span class="btn">Shop living</span></div></div>
<div class="perks"><span>{I("card",16)}Pay in 4 · Tabby, Tamara</span><span>{I("truck",16)}UAE delivery</span></div>
{tabs("Home")}''')

s2 = phone(f'''<div class="hd"><div class="hl"><b style="font-size:24px;font-family:'Inter Tight'">Shop</b></div><div class="hr"><span class="ib" style="position:relative">{I("bag")}</span></div></div>
<div class="chips" style="margin-top:4px">{''.join(f'<span class="chip{" on" if i == 0 else ""}">{d}</span>' for i, d in enumerate(["Furniture", "Decor", "Lighting", "Kitchen", "Bathroom", "Outdoor"]))}</div>
<div class="grp open"><div class="gh"><img src="{a("hero-sofa",300)}" alt=""><b>Sofas &amp; Armchairs</b>{I("down",18)}</div>
<div class="cats">{''.join(f'<span class="cat{" hit" if c == "Sofas" else ""}">{c}</span>' for c in ["All", "Sofas", "Armchairs", "Chaise longues", "Day beds", "Poufs / Ottomans"])}</div></div>
{''.join(f'<div class="grp"><div class="gh"><img src="{s}" alt=""><b>{n}</b>{I("chev",18)}</div></div>' for n, s in [("Tables &amp; Chairs", a("room-dining",300)), ("Storage Systems &amp; Units", a("room-art",300)), ("Bedroom", a("room-bedroom",300)), ("Kids Furniture", a("room-kids",300))])}
<div class="deal">Deals · up to 70% off selected décor</div>
{tabs("Shop")}''')

s3 = phone(f'''<div class="pad" style="padding-top:14px"><div class="srch on">{I("back",18)}<span style="color:{INK};font-weight:500">sofa</span><span class="clr">Clear</span></div></div>
<div class="sec">Categories</div>
{''.join(f'<div class="sug">{I("search",16,MUT)}<span><b>{c}</b></span>{I("chev",16,MUT)}</div>' for c in ["Sofas", "Corner sofas", "Sofa beds", "Garden sofas"])}
<div class="sec">Brands</div>
<div class="chips">{''.join(f'<span class="chip">{b}</span>' for b in ["Conceptual", "Enza Home", "Homelves"])}</div>
<div class="sec">Products</div>
{''.join(f'<div class="sp"><img src="{s}" alt=""><span><b>{n}</b><small>{b}</small></span><em>{p}</em></div>' for s, n, b, p in [(CEL2, "Celon Sofa - White", "Conceptual", "9,400 AED"), (LG, "Celon Sofa - Light Gray", "Conceptual", "9,400 AED")])}
<div class="pad"><span class="ghost">{I("cam",18)}Search with a photo instead</span></div>
{tabs("Search")}''')

s4 = phone(f'''{header(back=True, title="Sofas & Armchairs")}
<div class="chips" style="margin-top:2px">{''.join(f'<span class="chip{" on" if i == 0 else ""}">{c}</span>' for i, c in enumerate(["All", "Sofas", "Armchairs", "Chaise longues", "Day beds"]))}</div>
<div class="fbar"><span class="fb">{I("filter",16)}Filters · 2</span><span class="fb">{I("sort",16)}Sort</span><span class="fb">Brand</span><span class="fb">Colour</span></div>
<div class="pgrid">
{prodcard(CEL, "Conceptual", "Celon Sofa - White", "9,400 AED")}
{prodcard(LG, "Conceptual", "Celon Sofa - Light Gray", "9,400 AED")}
{prodcard(a("p-lounge",400), "Conceptual", "Molaro Lounge Chair", "10,400 AED", "New", "background:#fff")}
<div class="edt"><img src="{a("room-decor",500)}" alt=""><span>Style your living room<b>Shop the look →</b></span></div>
</div>
{tabs("Shop")}''')

s5 = phone(f'''<div class="gal"><img src="{CEL}" alt=""><span class="gb l">{I("back",18)}</span><span class="gb r1">{I("share",18)}</span><span class="gb r2">{I("heart",18)}</span><span class="dots"><i class="on"></i><i></i></span></div>
<div class="pad pd"><span class="br" style="font-size:13px">Conceptual</span><h3>Celon Sofa - White</h3>
<div class="price">9,400 AED</div>
<div class="tabby"><b>Tabby</b> or 4 interest-free payments of 2,350 AED</div>
<div class="sws"><span class="sw on"><img src="{CEL2}" alt=""></span><span class="sw"><img src="{LG}" alt=""></span><small>Colour: White</small></div>
<div class="row2">{I("truck",18)}<span><b>Delivery to your emirate</b><small>Estimate shown after you pick your area</small></span></div>
<div class="acc">Description{I("down",16)}</div><div class="acc">Specifications{I("down",16)}</div><div class="acc">Dimensions{I("down",16)}</div></div>
<div class="sticky"><span><small>Celon Sofa - White</small><b>9,400 AED</b></span><span class="btn dark">Add to bag</span></div>''')

s6 = phone(f'''<div class="gal"><img src="{CEL}" alt=""></div>
<div class="pad pd"><span class="br">Conceptual</span><h3>Celon Sofa - White</h3><div class="price">9,400 AED</div></div>
<div class="scrim"></div>
<div class="sheet"><span class="grab"></span>
<div class="ok">{I("check",18,"#fff",2.6)}<b>Added to your bag</b></div>
<div class="sp" style="margin:0;padding:12px 0"><img src="{CEL2}" alt=""><span><b>Celon Sofa - White</b><small>Qty 1</small></span><em>9,400 AED</em></div>
<div class="two"><span class="btn line">View bag (1)</span><span class="btn dark">Checkout</span></div>
<div class="sec" style="margin:18px 0 10px">Complete the look</div>
<div class="mini">{''.join(f'<div><img src="{s}" alt=""><b>{n}</b><small>{p}</small><span class="qa s">{I("plus",14,"#fff",2.4)}</span></div>' for s, n, p in [(a("p-coffee",300), "Dolly Coffee Table", "1,859 AED"), (a("p-lounge",300), "Molaro Lounge Chair", "10,400 AED"), (a("p-sideboard",300), "Arco Sideboard", "4,199 AED")])}</div>
</div>''')

s7 = phone(f'''{header(back=True, title="Your bag", badge=1)}
<div class="pad">
<div class="li"><img src="{CEL2}" alt=""><span><small>Conceptual</small><b>Celon Sofa - White</b><span class="qty"><i>−</i><u>1</u><i>+</i></span></span><em>9,400 AED</em></div>
<div class="code"><span>Discount code or gift card</span><b>Apply</b></div>
<div class="tot"><span>Subtotal</span><b>9,400 AED</b></div><div class="tot sm"><span>Delivery</span><span>Calculated at checkout</span></div>
<div class="tabby" style="margin-top:14px"><b>Tabby</b> or 4 interest-free payments of 2,350 AED</div>
<div class="sec" style="margin:20px 0 10px">Express checkout</div>
<div class="xp"><span class="ap">Apple Pay</span><span class="tb2">tabby</span></div>
</div>
<div class="sticky"><span><small>Total, VAT included</small><b>9,400 AED</b></span><span class="btn dark">Checkout</span></div>''')

s8 = phone(f'''<div class="hd" style="justify-content:center;border-bottom:1px solid {LINE}"><span class="logo">SETIN<i>ONE</i></span></div>
<div class="osum"><span>Order summary {I("down",14)}</span><b>9,400 AED</b></div>
<div class="pad">
<div class="sec" style="margin:14px 0 10px">Express checkout</div>
<div class="xp"><span class="ap">Apple Pay</span><span class="tb2">tabby</span></div>
<div class="or"><i></i>or continue below<i></i></div>
<div class="fld">Email or mobile number</div>
<div class="sec" style="margin:14px 0 8px">Delivery</div>
<div class="fld sel">Emirate · Dubai {I("down",14)}</div>
<div class="fld">Start typing your address…</div>
<div class="two"><div class="fld">First name</div><div class="fld">Last name</div></div>
<div class="fld">Mobile number for the driver</div>
</div>
<div class="sticky"><span><small>Next: delivery time and payment</small><b>9,400 AED</b></span><span class="btn dark">Continue</span></div>''')

s9 = phone(f'''<div class="pad" style="padding-top:56px;text-align:center">
<span class="okbig">{I("check",34,"#fff",2.6)}</span>
<h3 style="margin-top:18px;font-size:28px">Order placed</h3>
<p style="color:{MUT};font-size:15px;margin-top:6px">Order #SET-[number] · confirmation sent by email</p>
</div>
<div class="pad"><div class="li" style="margin-top:20px"><img src="{CEL2}" alt=""><span><small>Conceptual</small><b>Celon Sofa - White</b><small>Delivery to Dubai · date confirmed by SMS</small></span></div>
<span class="btn dark full" style="margin-top:16px">Track my order</span>
<span class="btn line full" style="margin-top:10px">Continue shopping</span>
<div class="appc"><b>Track it in the app</b><span>Live delivery updates and 50 AED off your next order.</span><span class="btn wht">Get the app</span></div>
</div>''')

def cap(n, title, fixes, text):
    chips = ''.join(f'<span class="fx">{"Fixes " + f if f.startswith("#") else f}</span>' for f in fixes)
    return f'<div class="cap"><div class="ct"><span class="n">{n}</span><b>{e(title)}</b></div><div class="fxs">{chips}</div><p>{e(text)}</p></div>'

ARROW = f'<div class="arr"><svg width="56" height="14" viewBox="0 0 56 14" fill="none"><path d="M0 7H46" stroke="{G}" stroke-width="2"/><path d="M45 1L54 7L45 13Z" fill="{G}"/></svg></div>'
OR = '<div class="arr or2"><span>or</span></div>'
def step(screen, c): return f'<div class="step">{screen}{c}</div>'

lane1 = f'''<div class="lane"><div class="lab">1 · Find<small>Arrive, browse or search</small></div><div class="row">
{step(s1, cap(1, "Home", ["#4"], "No app banner on arrival. Search sits right under the logo, with the camera for photo search. A live headline and Tabby and delivery perks in the first screen. Bottom tab bar on every page."))}{ARROW}
{step(s2, cap(2, "Shop tab", ["#3"], "Departments become chips; groups are picture rows with their categories as tappable chips. Home → Shop → Sofas is 2 taps."))}{OR}
{step(s3, cap(3, "Search as you type", ["Improves search"], "Full-screen search shows categories, brands and products with prices while typing, so visitors never land on an empty results page."))}
</div></div>'''

lane2 = f'''<div class="lane"><div class="lab">2 · Decide<small>Category, product, add to bag</small></div><div class="row">
{step(s4, cap(4, "Category", ["Faster to filter"], "Subcategory chips and a sticky filter bar (Filters, Sort, Brand, Colour). Every card has Save and a quick Add; an editorial tile links to Shop the look."))}{ARROW}
{step(s5, cap(5, "Product", ["#1"], "Price, Tabby split, colour options and delivery are in the first screen. A sticky bar keeps price and Add to bag visible while scrolling."))}{ARROW}
{step(s6, cap(6, "Added to bag", ["#2"], "A bottom sheet confirms the add, offers View bag and Checkout, and suggests pieces to complete the look."))}
</div></div>'''

lane3 = f'''<div class="lane"><div class="lab">3 · Buy<small>Bag, checkout, after</small></div><div class="row">
{step(s7, cap(7, "Bag", ["Faster checkout"], "One clear total, Tabby split, discount code, and express Apple Pay or Tabby before the sticky Checkout button."))}{ARROW}
{step(s8, cap(8, "Checkout", ["Faster checkout"], "Express pay first; then email or mobile, emirate, and address search. One sticky Continue with the total."))}{ARROW}
{step(s9, cap(9, "Order placed", ["#4"], "Order number, delivery note and Track my order. The app offer moves here, where tracking gives a real reason to install."))}
</div></div>'''

compare = ''.join(f'<div class="cmp"><span class="k">{k}</span><span class="was">{w}</span><span class="to">→</span><span class="now">{n}</span></div>' for k, w, n in [
    ("#1 Add to bag on the product page", "926 px down, no sticky bar", "Always visible in a sticky bar"),
    ("#2 Feedback after adding", "Small bag badge only", "Bottom sheet with Checkout"),
    ("#3 Taps to reach Sofas", "4 taps in nested accordions", "2 taps: Shop tab, Sofas chip"),
    ("#4 Overlay on arrival", "App banner covers search", "None; app offer after the order"),
])

css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/inter.woff2','rb').read()).decode()}) format('woff2')}}
@font-face{{font-family:'Inter Tight';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/intertight.woff2','rb').read()).decode()}) format('woff2')}}
body{{margin:0;background:#e9ebe8;font-family:Inter,sans-serif;color:{INK}}}
*{{box-sizing:border-box}}
h1,h2,h3,p{{margin:0}}
.artboard{{background:#fff;padding:72px 80px 90px;width:max-content}}
h1{{font-family:'Inter Tight';font-weight:800;font-size:56px;letter-spacing:-0.03em}}
.sub{{font-size:18px;color:{MUT};margin-top:10px;max-width:1300px;line-height:1.5}}
.cmps{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:32px;width:1500px}}
.cmp{{display:grid;grid-template-columns:260px 1fr 30px 1fr;align-items:center;gap:10px;background:{TILE};border-radius:16px;padding:16px 20px;font-size:15px}}
.cmp .k{{font-weight:700}}.cmp .was{{color:{MUT};text-decoration:line-through;text-decoration-color:{R}}}.cmp .to{{color:{R};font-weight:800;font-size:18px}}.cmp .now{{font-weight:700;color:{G}}}
.lane{{display:flex;margin-top:72px;align-items:flex-start}}
.lab{{width:190px;flex:none;font-family:'Inter Tight';font-weight:800;font-size:24px;color:{G};padding-top:6px}}
.lab small{{display:block;font-family:Inter;font-weight:500;font-size:14px;color:{MUT};margin-top:6px}}
.row{{display:flex;align-items:flex-start}}
.step{{width:390px;flex:none}}
.arr{{width:64px;flex:none;height:844px;display:flex;align-items:center;justify-content:center}}
.or2 span{{width:44px;height:44px;border-radius:50%;background:#fff6f2;border:1.5px solid {R};display:grid;place-items:center;font-weight:700;color:{R};font-size:14px}}
.cap{{margin-top:18px}}
.ct{{display:flex;gap:10px;align-items:center}}.ct b{{font-size:19px}}
.n{{width:28px;height:28px;border-radius:50%;background:{G};color:#fff;display:grid;place-items:center;font-size:13px;font-weight:700;flex:none}}
.fxs{{display:flex;gap:6px;margin-top:10px}}.fx{{font-size:12px;font-weight:700;color:{R};background:#fff3ee;border-radius:999px;padding:4px 10px}}
.cap p{{font-size:14px;color:{MUT};line-height:1.5;margin-top:8px}}
.phone{{width:390px;height:844px;border-radius:44px;border:10px solid {INK};background:#fff;overflow:hidden;position:relative}}
.hd{{display:flex;justify-content:space-between;align-items:center;height:60px;padding:0 10px 0 16px}}
.hl{{display:flex;align-items:center;gap:6px}}.hr{{display:flex;gap:2px}}
.logo{{font-family:'Inter Tight';font-weight:800;font-size:22px;letter-spacing:-0.03em}}.logo i{{font-style:normal;color:{R}}}
.ib{{width:44px;height:44px;display:grid;place-items:center}}
.bdg{{position:absolute;top:6px;right:5px;width:18px;height:18px;border-radius:50%;background:{R};color:#fff;font-size:11px;font-weight:700;display:grid;place-items:center}}
.pad{{padding:0 14px}}
.srch{{display:flex;align-items:center;gap:10px;height:48px;border-radius:999px;background:{TILE};padding:0 5px 0 16px;font-size:15px;color:#6b7570}}
.srch span:nth-child(2){{flex:1}}.srch.on{{background:#fff;border:1.5px solid {INK}}}
.camb{{width:38px;height:38px;border-radius:50%;background:{INK};display:grid;place-items:center}}
.clr{{font-size:13px;font-weight:600;color:{MUT};padding-right:12px}}
.stories{{display:flex;gap:12px;padding:14px 14px 4px;overflow:hidden}}
.st{{display:flex;flex-direction:column;align-items:center;gap:5px;font-size:11.5px;font-weight:600;width:62px;flex:none}}
.ring{{width:60px;height:60px;border-radius:50%;border:2px solid;padding:2px;display:block}}.ring img{{width:100%;height:100%;border-radius:50%;object-fit:cover;display:block}}
.hero{{margin:10px 14px 0;height:430px;border-radius:26px;overflow:hidden;position:relative}}
.hero img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:62% 50%}}
.prog{{position:absolute;top:12px;left:12px;right:12px;display:flex;gap:4px}}.prog i{{flex:1;height:3px;border-radius:2px;background:rgba(255,255,255,.5)}}.prog i.on{{background:#fff}}
.glass{{position:absolute;left:10px;right:10px;bottom:10px;background:rgba(255,255,255,.9);border-radius:20px;padding:18px;display:flex;flex-direction:column;gap:8px}}
.eyb{{font-size:12px;font-weight:600;color:#8f3618}}
.glass h2{{font-family:'Inter Tight';font-weight:800;font-size:29px;line-height:1;letter-spacing:-0.035em}}
.glass p{{font-size:13.5px;color:#33413c}}
.btn{{display:inline-flex;align-items:center;justify-content:center;height:48px;border-radius:999px;background:{INK};color:#fff;font-weight:700;font-size:15px;padding:0 22px}}
.btn.dark{{background:{INK}}}.btn.line{{background:#fff;color:{INK};border:1.5px solid {INK}}}.btn.full{{display:flex;width:100%}}.btn.wht{{background:#fff;color:{INK};height:42px;font-size:14px;align-self:flex-start}}
.perks{{display:flex;gap:8px;padding:12px 14px 0}}.perks span{{flex:1;display:flex;gap:6px;align-items:center;background:{TILE};border-radius:14px;padding:10px;font-size:12px;font-weight:600}}
.tabs{{position:absolute;left:0;right:0;bottom:0;height:82px;background:rgba(255,255,255,.97);border-top:1px solid {LINE};display:grid;grid-template-columns:repeat(5,1fr);padding:8px 4px 0}}
.tb{{display:flex;flex-direction:column;align-items:center;gap:3px;font-size:11px;font-weight:600;color:#6b7570}}.tb.on{{color:{INK}}}
.chips{{display:flex;gap:8px;padding:8px 14px;overflow:hidden}}
.chip{{flex:none;border-radius:999px;padding:9px 14px;font-size:13.5px;font-weight:600;background:{TILE}}}.chip.on{{background:{INK};color:#fff}}
.grp{{margin:8px 14px 0;border-radius:18px;background:{TILE};overflow:hidden}}
.gh{{display:flex;align-items:center;gap:12px;padding:8px 14px 8px 8px}}.gh img{{width:56px;height:56px;border-radius:12px;object-fit:cover}}.gh b{{flex:1;font-size:15px}}
.grp.open{{background:{SAGE}}}
.cats{{display:flex;flex-wrap:wrap;gap:8px;padding:2px 12px 14px}}.cat{{background:#fff;border-radius:999px;padding:9px 13px;font-size:13px;font-weight:600}}.cat.hit{{background:{INK};color:#fff}}
.deal{{margin:10px 14px 0;border-radius:16px;background:{R};color:#fff;padding:14px 16px;font-weight:700;font-size:14px}}
.sec{{font-size:12px;font-weight:700;color:{MUT};letter-spacing:.02em;margin:18px 14px 8px}}
.sug{{display:flex;align-items:center;gap:12px;padding:11px 16px;border-bottom:1px solid {LINE};font-size:15px}}.sug span{{flex:1}}
.sp{{display:flex;align-items:center;gap:12px;padding:8px 14px}}.sp img{{width:56px;height:56px;border-radius:12px;object-fit:cover;background:{TILE}}}
.sp span{{flex:1;display:flex;flex-direction:column}}.sp b{{font-size:14px}}.sp small{{font-size:12px;color:{MUT}}}.sp em{{font-style:normal;font-weight:700;font-size:14px}}
.ghost{{display:flex;gap:8px;align-items:center;justify-content:center;margin-top:16px;height:46px;border-radius:999px;border:1.5px dashed #9aa59f;font-size:14px;font-weight:600}}
.fbar{{display:flex;gap:6px;padding:6px 14px 10px;border-bottom:1px solid {LINE}}}.fb{{display:flex;gap:5px;align-items:center;border:1.5px solid {LINE};border-radius:999px;padding:7px 11px;font-size:13px;font-weight:600}}
.pgrid{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px 10px;padding:12px 14px}}
.pc{{display:flex;flex-direction:column;gap:2px}}.pim{{position:relative;border-radius:18px;overflow:hidden;background:{TILE};aspect-ratio:4/5}}.pim img{{width:100%;height:100%;object-fit:cover;display:block}}
.tag{{position:absolute;top:8px;left:8px;border-radius:999px;padding:4px 8px;font-size:11px;font-weight:700}}
.sv{{position:absolute;top:6px;right:6px;width:32px;height:32px;border-radius:50%;background:rgba(255,255,255,.88);display:grid;place-items:center}}
.qa{{position:absolute;bottom:8px;right:8px;width:36px;height:36px;border-radius:50%;background:{INK};display:grid;place-items:center}}.qa.s{{width:30px;height:30px;bottom:auto;top:6px;right:6px}}
.br{{font-size:11.5px;font-weight:600;color:{MUT};margin-top:6px}}.pn{{font-size:13.5px;font-weight:600;line-height:1.3}}.pr{{font-size:13.5px;font-weight:700}}
.edt{{position:relative;border-radius:18px;overflow:hidden;aspect-ratio:4/5}}.edt img{{width:100%;height:100%;object-fit:cover}}
.edt span{{position:absolute;left:8px;right:8px;bottom:8px;background:rgba(255,255,255,.9);border-radius:12px;padding:9px 10px;font-size:12px;display:flex;flex-direction:column;gap:2px}}.edt b{{font-size:13px}}
.gal{{position:relative;height:390px;background:{TILE}}}.gal img{{width:100%;height:100%;object-fit:cover;display:block}}
.gb{{position:absolute;top:14px;width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.9);display:grid;place-items:center}}.gb.l{{left:14px}}.gb.r1{{right:62px}}.gb.r2{{right:14px}}
.dots{{position:absolute;bottom:12px;left:0;right:0;display:flex;justify-content:center;gap:6px}}.dots i{{width:7px;height:7px;border-radius:50%;background:rgba(15,31,27,.25)}}.dots i.on{{background:{INK};width:20px;border-radius:4px}}
.pd h3{{font-family:'Inter Tight';font-weight:800;font-size:24px;letter-spacing:-0.02em;margin-top:2px}}
.price{{font-size:20px;font-weight:700;margin-top:6px}}
.tabby{{margin-top:10px;background:#e8fbf3;border-radius:12px;padding:10px 12px;font-size:13px}}.tabby b{{background:#3bffc1;color:#0f1f1b;border-radius:6px;padding:2px 6px;margin-right:6px}}
.sws{{display:flex;gap:8px;align-items:center;margin-top:12px}}.sw{{width:44px;height:44px;border-radius:12px;border:1.5px solid {LINE};overflow:hidden;padding:2px}}.sw img{{width:100%;height:100%;object-fit:cover;border-radius:9px}}.sw.on{{border:2px solid {INK}}}.sws small{{font-size:13px;color:{MUT};margin-left:6px}}
.row2{{display:flex;gap:10px;align-items:center;margin-top:12px;border-radius:12px;border:1.5px solid {LINE};padding:10px 12px}}.row2 span{{display:flex;flex-direction:column}}.row2 b{{font-size:13.5px}}.row2 small{{font-size:12px;color:{MUT}}}
.acc{{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-bottom:1px solid {LINE};font-size:14px;font-weight:600}}
.sticky{{position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid {LINE};display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 14px 26px}}
.sticky span:first-child{{display:flex;flex-direction:column}}.sticky small{{font-size:12px;color:{MUT}}}.sticky b{{font-size:18px}}.sticky .btn{{flex:none;width:170px}}
.scrim{{position:absolute;inset:0;background:rgba(15,31,27,.45)}}
.sheet{{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:26px 26px 0 0;padding:10px 16px 28px}}
.grab{{display:block;width:40px;height:5px;border-radius:3px;background:#cfd6d2;margin:0 auto 14px}}
.ok{{display:flex;gap:10px;align-items:center}}.ok svg{{background:#1f8a5b;border-radius:50%;padding:4px;width:28px;height:28px}}.ok b{{font-size:18px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.mini{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}.mini div{{position:relative;display:flex;flex-direction:column;gap:2px}}.mini img{{width:100%;aspect-ratio:1;object-fit:cover;border-radius:12px;background:{TILE}}}.mini b{{font-size:12px}}.mini small{{font-size:11.5px;color:{MUT}}}
.li{{display:flex;gap:12px;align-items:flex-start;padding:12px;border-radius:16px;background:{TILE}}}.li img{{width:80px;height:80px;border-radius:12px;object-fit:cover;background:#fff}}
.li span{{flex:1;display:flex;flex-direction:column;gap:2px}}.li b{{font-size:14.5px}}.li small{{font-size:12px;color:{MUT}}}.li em{{font-style:normal;font-weight:700;font-size:14px}}
.qty{{display:inline-flex!important;flex-direction:row!important;gap:18px;align-items:center;border:1.5px solid {LINE};border-radius:999px;padding:4px 12px;width:max-content;margin-top:6px;font-weight:700;font-size:14px;background:#fff}}.qty i{{font-style:normal;color:{MUT};font-size:16px;width:14px;text-align:center}}.qty u{{text-decoration:none;min-width:10px;text-align:center}}
.code{{display:flex;justify-content:space-between;align-items:center;margin-top:12px;border:1.5px solid {LINE};border-radius:12px;padding:13px 14px;font-size:14px;color:#6b7570}}.code b{{color:{INK}}}
.tot{{display:flex;justify-content:space-between;margin-top:14px;font-size:15px}}.tot.sm{{margin-top:6px;font-size:13px;color:{MUT}}}
.xp{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}.xp span{{height:48px;border-radius:12px;display:grid;place-items:center;font-weight:800;font-size:16px}}.ap{{background:#000;color:#fff}}.tb2{{background:#3bffc1;color:#0f1f1b}}
.osum{{display:flex;justify-content:space-between;align-items:center;background:{TILE};padding:14px 16px;font-size:14px}}.osum span{{display:flex;gap:4px;align-items:center;font-weight:600}}
.or{{display:flex;align-items:center;gap:10px;margin:14px 0;font-size:12.5px;color:{MUT}}}.or i{{flex:1;height:1px;background:{LINE}}}
.fld{{border:1.5px solid {LINE};border-radius:12px;padding:14px;font-size:14px;color:#6b7570;margin-top:8px;display:flex;justify-content:space-between;align-items:center}}.fld.sel{{color:{INK};font-weight:600}}
.okbig{{width:72px;height:72px;border-radius:50%;background:#1f8a5b;display:inline-grid;place-items:center}}
.appc{{margin-top:22px;border-radius:20px;background:{INK};color:#fff;padding:18px;display:flex;flex-direction:column;gap:8px}}.appc b{{font-family:'Inter Tight';font-size:20px}}.appc span{{font-size:13px;color:#cfdcd6}}
"""

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Setinone mobile flow, fixed</title><style>{css}</style></head><body>
<div class="artboard" id="fixed">
<h1>Mobile user flow, fixed: what we recommend</h1>
<p class="sub">The same journey as the current mobile flow (landing to first order), redesigned to remove the four friction points found on 21 Dec 2026. Real Setinone products and prices; designed in the modern v2 style. Placeholders in [brackets] need real data before build.</p>
<div class="cmps">{compare}</div>
{lane1}{lane2}{lane3}
</div></body></html>'''
open(f'{X}/fixed.html', 'w').write(doc)
print('ok', len(doc))
