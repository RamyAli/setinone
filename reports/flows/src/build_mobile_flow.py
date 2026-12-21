"""Mobile user-flow diagram with real iPhone 13 screens, as static HTML for Figma import."""
import base64, html, io
from PIL import Image

M = '/tmp/claude-0/s/893947392972/scratchpad/mflow'
F = '/tmp/claude-0/s/893947392972/scratchpad/figma/fonts'
OUT = '/tmp/claude-0/s/893947392972/scratchpad/sitemap/mflow.html'
e = html.escape
b64f = lambda f: base64.b64encode(open(f, 'rb').read()).decode()

def shot(name):
    im = Image.open(f'{M}/m-{name}.png').convert('RGB')
    im = im.resize((390, int(im.height * 390 / im.width)))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

G, R, INK, MUT, LINE, TILE = '#13322b', '#c4502a', '#0f1f1b', '#4f5a55', '#cfd8d3', '#f3f5f3'
ARROW = f'<div class="arr"><svg width="48" height="14" viewBox="0 0 48 14" fill="none"><path d="M0 7H38" stroke="{G}" stroke-width="2"/><path d="M37 1L46 7L37 13Z" fill="{G}"/></svg></div>'

def card(n, img, title, text, friction='', info=''):
    extra = ''
    if friction: extra += f'<div class="fr"><b>Friction</b>{e(friction)}</div>'
    if info: extra += f'<div class="inf">{e(info)}</div>'
    return f'''<div class="card"><div class="phone"><img src="{shot(img)}" alt=""></div>
<div class="cap"><span class="n">{n}</span><b>{e(title)}</b></div><p>{e(text)}</p>{extra}</div>'''

def box(n, title, text, key=False):
    return f'<div class="box{" key" if key else ""}"><div class="cap"><span class="n">{n}</span><b>{e(title)}</b></div><p>{e(text)}</p></div>'

def dec(t): return f'<div class="dec"><span>{e(t)}</span></div>'

css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{b64f(F+'/inter.woff2')}) format('woff2')}}
@font-face{{font-family:'Inter Tight';font-weight:100 900;src:url(data:font/woff2;base64,{b64f(F+'/intertight.woff2')}) format('woff2')}}
body{{margin:0;background:#e9ebe8;font-family:Inter,sans-serif;color:{INK}}}
.artboard{{background:#fff;padding:72px 80px 80px;width:max-content;box-sizing:border-box}}
h1{{font-family:'Inter Tight',Inter,sans-serif;font-weight:800;font-size:56px;letter-spacing:-0.03em;margin:0}}
p{{margin:0}}
.sub{{font-size:18px;color:{MUT};margin-top:10px;max-width:1150px;line-height:1.5}}
.legend{{display:flex;gap:22px;margin-top:22px;font-size:14px;color:{MUT};align-items:center}}
.sw{{display:inline-block;width:14px;height:14px;border-radius:4px;margin-right:6px;vertical-align:-2px}}
.lane{{display:flex;gap:0;margin-top:56px;align-items:flex-start}}
.lab{{width:170px;flex:none;font-family:'Inter Tight',Inter,sans-serif;font-weight:800;font-size:22px;color:{G};padding-top:8px}}
.lab small{{display:block;font-family:Inter,sans-serif;font-weight:500;font-size:13px;color:{MUT};margin-top:6px;line-height:1.4}}
.row{{display:flex;align-items:flex-start}}
.col{{display:flex;flex-direction:column;gap:36px}}
.card{{width:236px;flex:none}}
.phone{{width:236px;height:400px;border-radius:30px;border:8px solid {INK};overflow:hidden;box-sizing:border-box;background:#fff}}
.phone img{{width:100%;display:block}}
.cap{{display:flex;gap:8px;align-items:center;margin-top:14px}}
.cap b{{font-size:16px}}
.n{{width:26px;height:26px;border-radius:50%;background:{G};color:#fff;display:grid;place-items:center;font-size:12px;font-weight:700;flex:none}}
.card p,.box p{{font-size:13px;color:{MUT};line-height:1.45;margin-top:6px}}
.fr{{margin-top:10px;border-radius:12px;background:#fff6f2;border:1.5px dashed {R};padding:10px 12px;font-size:12.5px;line-height:1.45}}
.fr b{{display:block;color:{R};margin-bottom:2px}}
.inf{{margin-top:10px;border-radius:12px;background:{TILE};padding:10px 12px;font-size:12px;line-height:1.45;color:{MUT}}}
.arr{{width:48px;flex:none;height:400px;display:flex;align-items:center}}
.box{{width:236px;flex:none;border:1.5px solid {LINE};border-radius:16px;padding:16px;box-sizing:border-box;margin-top:150px}}
.key{{background:{G};border-color:{G};color:#fff}}.key p{{color:#cfe0da}}.key .n{{background:#fff;color:{G}}}
.dec{{width:150px;height:400px;flex:none;display:grid;place-items:center;position:relative}}
.dec::before{{content:'';position:absolute;width:106px;height:106px;transform:rotate(45deg);background:#fff6f2;border:1.5px solid {R};border-radius:10px;top:147px;left:22px}}
.dec span{{position:relative;font-size:13px;font-weight:700;text-align:center;width:96px}}
.branch{{font-size:13px;font-weight:700;color:{R};margin:0 0 8px 2px}}
.sum{{display:flex;gap:16px;margin-top:64px}}
.sum div{{background:{TILE};border-radius:16px;padding:18px 22px;width:300px;font-size:14px;line-height:1.5;color:{MUT}}}
.sum b{{display:block;font-family:'Inter Tight',Inter,sans-serif;font-size:30px;font-weight:800;color:{INK};letter-spacing:-0.02em}}
"""

lane1 = f'''<div class="lane"><div class="lab">1 · Arrive and find<small>Home, menu drawer, search</small></div><div class="row">
{card(1, '01-home', 'Home page', 'Hero banners, category tiles, room collections.', friction='The app download banner covers the search field until it is closed.')}
{ARROW}{dec('Menu or search?')}
<div class="col">
<div><p class="branch" style="margin-left:50px">Menu</p><div class="row">{ARROW}
{card(2, '02-menu', 'Menu drawer', '8 departments and Deals, with account and search at the top.')}{ARROW}
{card(3, '03-menu-l2', 'Department open', 'Groups expand inside the same drawer.')}{ARROW}
{card(4, '04-menu-l3', 'Group open', 'Categories expand one level deeper.', friction='Three nested accordions in one drawer: reaching Sofas takes 4 taps and a long scroll.')}
</div></div>
<div><p class="branch" style="margin-left:50px">Search</p><div class="row">{ARROW}
{card(5, '05-search-typing', 'Search box', 'Type a query, or use the camera icon for visual search.')}{ARROW}
{card(6, '06-search-results', 'Search results', 'Filters button above the results.', info='Results come from a third-party search app, which our test browser blocked, so this screen is blank here.')}
</div></div>
</div></div></div>'''

lane2 = f'''<div class="lane"><div class="lab">2 · Decide<small>Category, product, add to cart</small></div><div class="row">
{card(7, '07-collection', 'Category page', 'Breadcrumb, intro text, subcategory chips, Filters, Sort, grid or list, 2 products per row.')}{ARROW}
{card(8, '08-product', 'Product page', 'Title, gallery with tap to zoom, thumbnails.', friction='Price and Add to cart start about 926 px down; the first screen ends at 664 px.')}{ARROW}
{card(9, '09-product-scrolled', 'Scrolling the product', 'Details, then similar products and the footer.', friction='No sticky Add to cart bar appears while scrolling.')}{ARROW}
{card(10, '10-added', 'Added to cart', 'Stays on the product page.', friction='Only the small bag badge changes to 1; no drawer or confirmation.')}
</div></div>'''

lane3 = f'''<div class="lane"><div class="lab">3 · Buy<small>Cart, checkout, order</small></div><div class="row">
{card(11, '11-cart', 'Cart', 'Select location, Check out button at the top, quantity, gift note.')}{ARROW}
{card(12, '12-checkout', 'Checkout', 'Order summary collapsed with the total; Contact (or Sign in) and Delivery.')}{ARROW}
{card(13, '13-checkout-payment', 'Shipping and payment', 'Shipping method after the address; card, or cards, wallets and instalments (Tabby).', info='Card fields load from Shopify’s secure frame, which our test browser blocked, so they show as placeholders here.')}{ARROW}
{box(14, 'Pay now', 'Places the order.', key=True)}{ARROW}
{box(15, 'Order confirmation', 'Shopify thank-you page and email.')}
</div></div>'''

summary = f'''<div class="sum">
<div><b>4 taps</b>to reach a category from the menu (Menu, Furniture, Sofas &amp; Armchairs, Sofas)</div>
<div><b>926 px</b>down the product page before Add to cart; the first screen shows 664 px</div>
<div><b>0</b>sticky Add to cart bars or cart drawers on mobile</div>
<div><b>1 overlay</b>covers search on arrival: the app download banner</div>
</div>'''

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Setinone mobile user flow</title><style>{css}</style></head><body>
<div class="artboard" id="mflow">
<h1>Mobile user flow: from landing to first order</h1>
<p class="sub">The current mobile journey on setinone.ae, walked on an emulated iPhone 13 (390 × 664) on 21 Dec 2026: menu and search, Sofas category, a Conceptual sofa, cart, and checkout up to payment. No order was placed. Every screen is a real screenshot of that walk.</p>
<div class="legend"><span><span class="sw" style="background:{G}"></span>Step</span><span><span class="sw" style="background:#fff6f2;border:1.5px solid {R}"></span>Decision</span><span><span class="sw" style="background:#fff6f2;border:1.5px dashed {R}"></span>Friction observed</span><span><span class="sw" style="background:{TILE}"></span>Test-browser note</span></div>
{summary}{lane1}{lane2}{lane3}
</div></body></html>'''
open(OUT, 'w').write(doc)
print('ok', len(doc))
