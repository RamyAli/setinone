"""Empty bag page and order-confirmed page (desktop 1440, mobile 390) for setinone.ae. Bodies only; header and
footer are added from the team's cart design in Figma. Prices written as "§12,345" get the dirham symbol in Figma."""
import sys, io, base64
sys.path.insert(0, '/tmp/claude-0/s/893947392972/scratchpad/cart')
import build_cart as B
from PIL import Image

S = '/tmp/claude-0/s/893947392972/scratchpad'
OUT = f'{S}/orderpages'
I, btn, G, INK, MUT, LINE, SAGE, RUST = B.I, B.btn, B.G, B.INK, B.MUT, B.LINE, B.SAGE, B.RUST
tabby, tamara = B.tabby, B.tamara
B.P.update({
  'copy': '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',
  'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  'user': '<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 5-6 8-6s6.5 2 8 6"/>',
  'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/>',
  'pack': '<path d="M4 8l8-4 8 4-8 4z"/><path d="M4 8v8l8 4 8-4V8M12 12v8"/>',
  'home': '<path d="M4 11 12 4l8 7v9H4z"/><path d="M10 20v-5h4v5"/>',
})
def img(p, s=360):
    im = Image.open(p).convert('RGB'); im.thumbnail((s, s)); b = io.BytesIO(); im.save(b, 'JPEG', quality=82)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
GREY = img(f'{S}/assets/p-lounge.jpg', 40)   # placeholder; real photos are set in Figma by layer name
CAT = {k: img(f'{S}/assets/c-{k}.jpg', 300) for k in ['furniture', 'lighting', 'kitchen', 'bathroom', 'outdoor', 'office']}
LOUNGE = img(f'{S}/assets/p-lounge.jpg', 300)
def ph(name, cls=''): return f'<img class="{cls}" src="{GREY}" alt="{name}">'
def money(v, cls=''): return f'<span class="mny {cls}">§{v}</span>'

ITEMS = [("Living Room", "Linden Lounge Chair", "Moss green", "78 × 82 cm", 1, "2,450", "2,450"),
         ("Dining Room", "Alder Dining Chair", "Natural oak", "48 × 52 cm", 1, "740", "740"),
         ("Living Room", "Cove Coffee Table", "Ivory travertine", "Ø 85 cm", 1, "1,890", "1,890"),
         ("Dining Room", "Reed Sideboard", "Smoked walnut", "160 × 42 cm", 3, "3,290", "9,870"),
         ("Bedroom", "Dune Bench", "Sand linen", "120 × 42 cm", 1, "1,150", "1,150")]
TOTAL, VAT, INST = "16,100", "766.67", "4,025"

def stepper3(active, mobile=False):
    names = ['Bag', 'Deliver Details & Payment', 'Done']
    out = []
    for i, n in enumerate(names):
        st = 'done' if i < active else ('on' if i == active else '')
        dot = I('check', 14, '#fff', 3) if i < active or (i == active and active == 2) else str(i + 1)
        out.append(f'<span class="st {st}"><i>{dot}</i>{n}</span>')
    return f'<div class="stepper s3{" m" if mobile else ""}">' + '<span class="sl"></span>'.join(out) + '</div>'

screens = []
def screen(name, w, body, cls=''):
    screens.append(f'<div class="screen {cls}" data-name="{name}" style="width:{w}px">{body}</div>')

PERKS = [("truck", "Delivery within 48 hours", "Free, anywhere in the UAE"), ("card", "Pay in 4, no interest", "With tabby or tamara"), ("ret", "Easy returns", "5–7 day return window"), ("shield", "2-year warranty", "On furniture")]
def perks(mobile=False):
    return f'<div class="perks{" m" if mobile else ""}">' + ''.join(f'<div class="pk">{I(k,22,G)}<span><b>{a}</b><small>{b}</small></span></div>' for k, a, b in PERKS) + '</div>'
RV = [("Living Room", "Linden Lounge Chair", "2,450"), ("Dining Room", "Alder Dining Chair", "740"), ("Living Room", "Cove Coffee Table", "1,890"), ("Bedroom", "Dune Bench", "1,150")]
def rail(title, mobile=False):
    cards = ''.join(f'<div class="rc">{ph(n)}<small>{r}</small><b>{n}</b>{money(p, "rust")}{btn("Add to bag","line sm")}</div>' for r, n, p in RV)
    return f'<div class="rl{" m" if mobile else ""}"><div class="rh"><h3>{title}</h3><span class="lk2">View all</span></div><div class="rg">{cards}</div></div>'
def cats(mobile=False):
    return f'<div class="cats{" m" if mobile else ""}"><h3>Shop by category</h3><div class="cg">' + ''.join(f'<div class="cat"><img src="{CAT[k]}" alt="{k.title()}"><b>{k.title()}</b></div>' for k in CAT) + '</div></div>'
def saved(mobile=False):
    return f'''<div class="sv{" m" if mobile else ""}"><div class="rh"><h3>Saved for later (1)</h3></div><div class="svr"><img src="{LOUNGE}" alt="Molaro Lounge Chair"><div><small>Conceptual</small><b>Molaro Lounge Chair</b>{money("10,400", "rust")}</div>{btn("Move to bag","line sm")}</div></div>'''

# ---------------- Empty bag ----------------
def empty(mobile=False):
    m = ' m' if mobile else ''
    return f'''<div class="top{m}"><span class="lk2">{I("back",18,G)}Continue shopping</span><h1>Your Bag</h1></div>
<div class="emp{m}"><span class="eico">{I("bag",40,G,1.6)}</span><h2>Your bag is empty</h2>
<p>Nothing here yet. Find something you love, or pick up where you left off below.</p>
<div class="cta2{m}">{btn("Continue shopping","dark")}{btn(I("heart",16,G)+"View wishlist (3)","line")}</div>
<p class="si">Have an account? <a>Sign in</a> to see pieces you added on another device.</p></div>
{perks(mobile)}{saved(mobile)}{rail("Recently viewed", mobile)}{cats(mobile)}'''
screen('Empty bag body · desktop', 1440, empty(), 'opg')
screen('Empty bag body · mobile', 390, empty(True), 'opg m')

# ---------------- Order confirmed ----------------
STAGES = [("Order placed", "Thu 31 Dec, 4:12 pm", "done"), ("Confirmed", "We're preparing your pieces", "on"), ("Packed", "Ready to leave our warehouse", ""), ("Out for delivery", "We'll WhatsApp you on the day", ""), ("Delivered", "Within 48 hours (1 to 2 business days)", "")]
def progress(mobile=False):
    st = ''.join(f'<div class="pg-s {s}"><i>{I("check",14,"#fff",3) if s=="done" else ("" if s!="on" else "<em></em>")}</i><b>{a}</b><small>{d}</small></div>' for a, d, s in STAGES)
    return f'<div class="prog{" m" if mobile else ""}"><div class="prh"><h3>Order status</h3><span class="eta">{I("clock",16,G)}Expected delivery: within 48 hours</span></div><div class="pgs">{st}</div></div>'
def order_list(mobile=False):
    rows = ''.join(f'''<div class="ol"><span class="oi">{ph(n)}<em>{q}</em></span><div class="on"><small>{r}</small><b>{n}</b><span>Colour: {c} · Size: {s}</span>{f"<span>Qty {q} × " + money(u) + "</span>" if q > 1 else ""}</div>{money(t, "b")}</div>''' for r, n, c, s, q, u, t in ITEMS)
    return f'<div class="box{" m" if mobile else ""}"><div class="bh"><h3>{I("pack",20,G)}Your order</h3><small>5 products · 7 pieces</small></div>{rows}</div>'
def delivery(mobile=False):
    return f'''<div class="box{" m" if mobile else ""}"><div class="bh"><h3>{I("truck",20,G)}Delivery</h3></div>
<div class="kv"><small>Deliver to</small><span><b>Layla Hassan</b><br>Marina Gate 1, apartment 2304<br>Dubai Marina, Dubai<br>United Arab Emirates</span></div>
<div class="kv"><small>Phone</small><span>+971 50 123 4567</span></div>
<div class="kv"><small>Method</small><span><b>Delivery within 48 hours</b> · Free<br>1 to 2 business days</span></div>
<p class="note2">Need to change the address? <a>WhatsApp us</a> before your order is packed.</p></div>'''
def payment(mobile=False):
    return f'''<div class="box{" m" if mobile else ""}"><div class="bh"><h3>{I("card",20,G)}Payment</h3></div>
<div class="kv"><small>Paid with</small><span class="pw">{B.VISA}<b>Visa ending 4242</b></span></div>
<div class="kv"><small>Billing address</small><span>Same as delivery address</span></div>
<div class="tl2"><div class="tr"><span>Subtotal (7 pieces)</span>{money(TOTAL)}</div><div class="tr"><span>Delivery within 48 hours</span><b>Free</b></div>
<div class="tr"><span>VAT (5%, included)</span>{money(VAT)}</div><div class="tr big"><span>Total paid</span>{money(TOTAL, "b")}</div></div>
{btn(I("dl",18,"#fff")+"Download invoice (PDF)","dark wide")}<p class="note2 c">Invoice INV-10482 · also sent to your email and WhatsApp</p></div>'''
NEXT = [("Now", "We check stock and prepare your pieces."), ("Before delivery", "We send a WhatsApp message with the delivery time."), ("On delivery", "Our team brings your order to your door, within 48 hours.")]
def extras(mobile=False):
    m = ' m' if mobile else ''
    nx = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in NEXT)
    return f'''<div class="ex{m}"><div class="box"><div class="bh"><h3>{I("clock",20,G)}What happens next</h3></div><ol class="nx">{nx}</ol></div>
<div class="box"><div class="bh"><h3>{I("ret",20,G)}Returns</h3></div><p class="txt">Changed your mind? You can return items within the 5–7 day return window. Keep the packaging until you're happy.</p><a class="lk2">Read the returns policy</a></div>
<div class="box"><div class="bh"><h3>{I("wa",20,G)}Need a hand?</h3></div><p class="txt">Questions about your order or delivery? We're here.</p><span class="lk2">{I("wa",16,G)}+971 50 994 8983</span><span class="lk2">{I("mail",16,G)}customerservice@setinone.ae</span></div></div>'''
def confirmed(mobile=False):
    m = ' m' if mobile else ''
    head = f'''<div class="okh{m}"><span class="big-ok">{I("check",34,"#fff",2.6)}</span><div class="okt"><h1>Thank you, Layla! Your order is confirmed.</h1>
<div class="ref"><span>Order number</span><b>#SET-10482</b><span class="cpy">{I("copy",16,G)}Copy</span></div>
<small>Placed on Thu 31 Dec 2026, 4:12 pm</small></div></div>
<div class="sent{m}">{I("mail",22,G)}<div><b>Your invoice is on its way</b><span>We sent invoice INV-10482 and your order details to <b>layla@example.com</b> and on WhatsApp to <b>+971 50 123 4567</b>.</span><a>Didn't get it? Resend</a></div></div>'''
    acct = f'''<div class="acct{m}">{I("user",22,G)}<div><b>Save your details for next time</b><span>Create an account with layla@example.com to track orders and check out faster.</span></div>{btn("Create account","line sm")}</div>'''
    app = f'''<div class="appb{m}"><span><b>Track your order in the Setinone app</b><small>Live delivery updates, and 50 AED off your first app order.</small></span><span class="stores">{btn("App Store","apple sm")}{btn("Google Play","apple sm")}</span></div>'''
    cta = f'<div class="cta2{m}">{btn("Track my order","dark")}{btn("Continue shopping","line")}</div>'
    if mobile:
        return f'{stepper3(2, True)}<div class="wrapm">{head}{progress(True)}{order_list(True)}{delivery(True)}{payment(True)}{cta}{extras(True)}{acct}{app}</div>'
    return f'''{stepper3(2)}<div class="wrapd">{head}{progress()}<div class="two2"><div class="colL">{order_list()}{cta}</div><div class="colR">{delivery()}{payment()}</div></div>{extras()}{acct}{app}</div>'''
screen('Order confirmed body · desktop', 1440, confirmed(), 'opg')
screen('Order confirmed body · mobile', 390, confirmed(True), 'opg m')

css = B.css + f"""
.opg{{padding-bottom:56px}}.opg.m{{padding-bottom:36px}}
.mny{{white-space:nowrap}}.mny.b{{font-weight:700}}.mny.rust{{color:{RUST};font-weight:700}}
.top{{padding:20px 80px 0;display:flex;flex-direction:column;gap:18px}}.top h1{{font-size:40px;font-weight:700;letter-spacing:-0.02em}}.top.m{{padding:14px 16px 0;gap:12px}}.top.m h1{{font-size:28px}}
.emp{{margin:22px 80px 0;border:1.5px solid {LINE};border-radius:20px;padding:48px 40px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:14px}}
.emp .eico{{width:96px;height:96px;border-radius:48px;background:{SAGE};display:flex;align-items:center;justify-content:center}}.emp h2{{font-size:30px;font-weight:700}}.emp p{{color:{MUT};font-size:16px;max-width:520px;line-height:1.5}}
.emp .si{{font-size:14px}}.emp .si a{{color:{G};font-weight:600;text-decoration:underline}}
.emp.m{{margin:16px 16px 0;padding:32px 20px}}.emp.m h2{{font-size:24px}}.emp.m p{{font-size:14px}}
.cta2{{display:flex;gap:12px}}.cta2.m{{flex-direction:column;width:100%}}.cta2.m .btn{{width:100%}}
.perks{{margin:24px 80px 0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}.pk{{display:flex;gap:12px;align-items:center;background:{SAGE};border-radius:14px;padding:16px 18px}}.pk span{{display:flex;flex-direction:column;font-size:14px}}
.perks.m{{margin:16px 16px 0;grid-template-columns:1fr 1fr;gap:10px}}.perks.m .pk{{padding:12px;flex-direction:column;align-items:flex-start;gap:8px}}.perks.m .pk span{{font-size:13px}}
.sv{{margin:36px 80px 0;border:1.5px solid {LINE};border-radius:18px;padding:22px}}.svr{{display:flex;align-items:center;gap:18px;margin-top:12px}}.svr img{{width:96px;height:96px;border-radius:12px;object-fit:cover}}.svr>div{{flex:1;display:flex;flex-direction:column;gap:3px}}
.sv.m{{margin:24px 16px 0;padding:16px}}.sv.m .svr{{flex-wrap:wrap}}.sv.m .svr>div{{width:200px}}.sv.m .svr .btn{{width:100%}}
.rh{{display:flex;justify-content:space-between;align-items:center}}.rh h3,.cats h3{{font-size:24px;font-weight:700}}
.rl{{padding:40px 80px 0}}.rg{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:18px}}.rc{{display:flex;flex-direction:column;gap:4px;font-size:14px}}.rc img{{width:100%;height:280px;object-fit:cover;border-radius:16px;background:{SAGE};margin-bottom:6px}}.rc b{{font-size:16px}}.rc .mny{{margin-bottom:8px}}.rc .btn{{align-self:flex-start}}
.rl.m{{padding:28px 16px 0}}.rl.m .rg{{grid-template-columns:1fr 1fr;gap:14px}}.rl.m .rc img{{height:160px}}.rl.m h3,.cats.m h3,.sv.m h3{{font-size:20px}}
.cats{{padding:44px 80px 0}}.cg{{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;margin-top:18px}}.cat{{display:flex;flex-direction:column;gap:10px;align-items:center;font-size:15px}}.cat img{{width:100%;height:180px;object-fit:cover;border-radius:16px;background:{SAGE}}}
.cats.m{{padding:28px 16px 0}}.cats.m .cg{{grid-template-columns:repeat(3,1fr);gap:12px}}.cats.m .cat img{{height:100px}}.cats.m .cat{{font-size:13px}}
.stepper.s3{{justify-content:flex-start;padding:24px 80px 0}}.stepper.s3.m{{padding:14px 16px 0;flex-wrap:wrap}}.stepper.s3.m .sl{{width:14px}}
.wrapd{{padding:24px 80px 0;display:flex;flex-direction:column;gap:20px}}.wrapm{{padding:16px 16px 0;display:flex;flex-direction:column;gap:14px}}
.okh{{display:flex;gap:22px;align-items:center}}.okh .big-ok{{width:72px;height:72px;border-radius:36px;background:{G};display:flex;align-items:center;justify-content:center;flex:none}}
.okt{{display:flex;flex-direction:column;gap:8px}}.okt h1{{font-size:36px;font-weight:700;letter-spacing:-0.02em;line-height:1.15}}.ref{{display:flex;align-items:center;gap:10px;font-size:15px}}.ref>span:first-child{{color:{MUT}}}.ref b{{font-size:18px}}
.cpy{{display:inline-flex;gap:5px;align-items:center;font-size:13px;font-weight:600;color:{G};border:1.5px solid {LINE};border-radius:999px;padding:4px 10px}}
.okh.m{{flex-direction:column;align-items:flex-start;gap:14px}}.okh.m .okt h1{{font-size:26px}}.okh.m .big-ok{{width:60px;height:60px}}
.sent{{display:flex;gap:14px;background:{SAGE};border-radius:16px;padding:18px 20px}}.sent>div{{display:flex;flex-direction:column;gap:4px;font-size:15px;line-height:1.5}}.sent a{{font-size:14px;font-weight:600;color:{G};text-decoration:underline}}
.sent.m{{padding:14px}}.sent.m>div{{font-size:14px}}
.prog{{border:1.5px solid {LINE};border-radius:18px;padding:22px 24px}}.prh{{display:flex;justify-content:space-between;align-items:center;margin-bottom:28px}}.prh h3{{font-size:20px}}.eta{{display:inline-flex;gap:6px;align-items:center;font-size:14px;font-weight:600;color:{G}}}
.pgs{{display:flex}}.pg-s{{flex:1;display:flex;flex-direction:column;gap:4px;padding-top:30px;position:relative;border-top:4px solid #d3dad5}}.pg-s.done{{border-top-color:{G}}}
.pg-s i{{position:absolute;top:-16px;left:0;width:28px;height:28px;border-radius:14px;background:#fff;border:2px solid #b9c2bd;display:flex;align-items:center;justify-content:center}}.pg-s.done i{{background:{G};border-color:{G}}}.pg-s.on i{{border:2px solid {G}}}.pg-s.on i em{{width:12px;height:12px;border-radius:6px;background:{G}}}
.pg-s b{{font-size:15px}}.pg-s small{{font-size:13px;padding-right:12px}}.pg-s.on b{{color:{G}}}
.prog.m{{padding:16px}}.prog.m .prh{{flex-direction:column;align-items:flex-start;gap:6px;margin-bottom:18px}}.prog.m .pgs{{flex-direction:column}}.prog.m .pg-s{{border-top:none;border-left:4px solid #d3dad5;padding:0 0 18px 24px;margin-left:12px}}.prog.m .pg-s.done{{border-left-color:{G}}}.prog.m .pg-s i{{top:-2px;left:-16px}}
.two2{{display:flex;gap:24px;align-items:flex-start}}.colL{{flex:1;display:flex;flex-direction:column;gap:16px}}.colR{{width:440px;display:flex;flex-direction:column;gap:16px}}
.box{{border:1.5px solid {LINE};border-radius:18px;padding:20px 22px;display:flex;flex-direction:column;gap:12px;background:#fff}}.bh{{display:flex;justify-content:space-between;align-items:center}}.bh h3{{display:flex;align-items:center;gap:10px;font-size:18px}}
.box.m{{padding:16px}}
.ol{{display:flex;align-items:center;gap:14px;padding:12px 0;border-top:1px solid {LINE}}}.oi{{position:relative;flex:none}}.oi img{{width:80px;height:80px;border-radius:12px;object-fit:cover;background:{SAGE}}}
.oi em{{position:absolute;top:-6px;right:-6px;width:22px;height:22px;border-radius:11px;background:{INK};color:#fff;font-size:12px;font-style:normal;font-weight:700;display:flex;align-items:center;justify-content:center}}
.on{{flex:1;display:flex;flex-direction:column;gap:2px;font-size:13px;color:{MUT}}}.on b{{font-size:15px;color:{INK}}}.ol>.mny{{font-size:16px}}
.box.m .oi img{{width:64px;height:64px}}.box.m .on b{{font-size:14px}}.box.m .on{{font-size:12px}}
.kv{{display:grid;grid-template-columns:120px 1fr;gap:12px;font-size:14px;line-height:1.5;padding:4px 0}}.kv small{{font-size:13px}}.pw{{display:flex;gap:8px;align-items:center}}
.box.m .kv{{grid-template-columns:96px 1fr}}
.tl2{{border-top:1px solid {LINE};padding-top:10px;display:flex;flex-direction:column;gap:8px}}
.note2{{font-size:13px;color:{MUT}}}.note2 a{{color:{G};font-weight:600;text-decoration:underline}}.note2.c{{text-align:center}}
.ex{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}.ex.m{{grid-template-columns:1fr;gap:14px}}
.nx{{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:10px}}.nx li{{font-size:14px;line-height:1.45}}.nx li b{{display:block}}.nx li span{{color:{MUT}}}
.txt{{font-size:14px;color:{MUT};line-height:1.5}}
.acct{{display:flex;gap:14px;align-items:center;border:1.5px dashed {G};border-radius:16px;padding:18px 20px}}.acct>div{{flex:1;display:flex;flex-direction:column;gap:3px;font-size:14px}}
.acct.m{{flex-wrap:wrap}}.acct.m>div{{width:260px}}.acct.m .btn{{width:100%}}
.appb.m{{flex-direction:column;align-items:flex-start}}
"""
doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Setinone empty bag and order confirmed</title><style>{css}</style></head><body><div class="wrap">{"".join(screens)}</div></body></html>'
open(f'{OUT}/orderpages.html', 'w').write(doc)
print('screens', len(screens), len(doc))
