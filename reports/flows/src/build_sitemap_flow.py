"""Build sitemap + user-flow diagrams (static HTML) for Figma import."""
import base64, json, html

D = '/tmp/claude-0/s/893947392972/scratchpad/sitemap'
F = '/tmp/claude-0/s/893947392972/scratchpad/figma/fonts'
nav = json.load(open(f'{D}/nav.json'))
e = html.escape
font = lambda f: base64.b64encode(open(f, 'rb').read()).decode()

G, R, INK, MUT, LINE, TILE = '#13322b', '#c4502a', '#0f1f1b', '#4f5a55', '#cfd8d3', '#f3f5f3'

css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{font(F+'/inter.woff2')}) format('woff2')}}
@font-face{{font-family:'Inter Tight';font-weight:100 900;src:url(data:font/woff2;base64,{font(F+'/intertight.woff2')}) format('woff2')}}
body{{margin:0;background:#e9ebe8;font-family:Inter,sans-serif;color:{INK}}}
.wrap{{display:flex;flex-direction:column;gap:160px;width:max-content}}
.artboard{{background:#ffffff;padding:72px 80px 80px;box-sizing:border-box}}
h1{{font-family:'Inter Tight',Inter,sans-serif;font-weight:800;font-size:56px;letter-spacing:-0.03em;margin:0}}
h2{{font-family:'Inter Tight',Inter,sans-serif;font-weight:800;font-size:26px;letter-spacing:-0.02em;margin:0}}
p{{margin:0}}
.sub{{font-size:18px;color:{MUT};margin-top:10px;max-width:1100px;line-height:1.5}}
.kpis{{display:flex;gap:16px;margin-top:28px}}
.kpi{{background:{TILE};border-radius:16px;padding:16px 22px;min-width:150px}}
.kpi b{{display:block;font-family:'Inter Tight',Inter,sans-serif;font-size:34px;font-weight:800;letter-spacing:-0.02em}}
.kpi span{{font-size:14px;color:{MUT}}}
.root{{display:flex;justify-content:center;margin:48px 0 0}}
.node{{border-radius:14px;padding:14px 18px;font-weight:700;font-size:17px}}
.home{{background:{G};color:#fff;font-size:22px;padding:18px 36px;border-radius:999px}}
.bus{{height:2px;background:{G};margin:0 auto}}
.stem{{width:2px;height:28px;background:{G};margin:0 auto}}
.band{{margin-top:0}}
.cols{{display:flex;gap:20px;align-items:flex-start}}
.col{{width:250px;flex:none;display:flex;flex-direction:column;align-items:stretch}}
.dept{{background:{G};color:#fff;border-radius:14px;padding:14px 16px}}
.dept b{{display:block;font-size:18px}}
.dept span{{font-size:13px;color:#cfe0da}}
.vline{{width:2px;background:{LINE};margin-left:22px;height:14px}}
.grp{{border:1.5px solid {LINE};border-radius:12px;padding:12px 14px;background:#fff}}
.grp b{{display:block;font-size:14px;margin-bottom:6px}}
.grp i{{font-style:normal;display:block;font-size:12px;color:{MUT};line-height:1.55}}
.sect{{display:flex;flex-direction:column;gap:0;flex:none}}
.shead{{background:{R};color:#fff;border-radius:14px;padding:14px 18px}}
.shead b{{display:block;font-size:18px}}
.shead span{{font-size:13px;color:#ffe3d6}}
.leaf{{border:1.5px solid {LINE};border-radius:12px;padding:10px 14px;background:#fff;font-size:14px;font-weight:600}}
.leaf small{{display:block;font-weight:400;font-size:12px;color:{MUT};margin-top:2px}}
.warn{{border-color:#e0a58f;background:#fff6f2}}
.legend{{display:flex;gap:22px;margin-top:22px;font-size:14px;color:{MUT};align-items:center}}
.sw{{display:inline-block;width:14px;height:14px;border-radius:4px;margin-right:6px;vertical-align:-2px}}
"""

# ---------------- SITEMAP ----------------
cols = []
for d in nav:
    n_items = sum(len(g['items']) for g in d['groups'])
    groups = ''.join(
        f'<div class="vline"></div><div class="grp"><b>{e(g["name"])}</b>' + ''.join(f'<i>{e(x)}</i>' for x in g['items']) + '</div>'
        for g in d['groups'])
    meta = f'{len(d["groups"])} groups · {n_items} categories' if d['groups'] else 'Sale collection'
    cols.append(f'<div class="col"><div class="dept"><b>{e(d["name"])}</b><span>{e(d["href"])}</span><span style="display:block">{meta}</span></div>{groups}</div>')

def sect(title, sub, leaves, warn=()):
    items = ''.join(f'<div class="vline"></div><div class="leaf{" warn" if l[0] in warn else ""}">{e(l[0])}<small>{e(l[1])}</small></div>' for l in leaves)
    return f'<div class="sect" style="width:290px"><div class="shead"><b>{e(title)}</b><span>{e(sub)}</span></div>{items}</div>'

other = [
    sect('Find', 'Search and browse beyond the menu', [
        ('Search results', '/search?q= · filters: Brand, Category'),
        ('Visual search', 'Camera icon in header (app)'),
        ('All collections', '/collections · 580 collections'),
        ('All products', '/collections/all · about 22,200 products'),
        ('Product page', '/collections/…/products/… or /products/…'),
    ]),
    sect('Brands & designers', 'Metaobject pages', [
        ('Brands index', '/pages/brands'),
        ('Brand pages', '/pages/brand/<name> · 114 brands'),
        ('Designers index', '/pages/designers'),
        ('Designer page', '/pages/designer/ron-arad · 1 page'),
        ('Ready sets & packages', '/pages/ready-sets · /pages/packages'),
    ]),
    sect('Buy', 'Cart, checkout and account', [
        ('Cart', '/cart · location, quantity, gift note'),
        ('Checkout', '/checkouts/cn/… · one page'),
        ('Order confirmation', 'Shopify thank-you page'),
        ('Account', '/account/login · register · orders'),
        ('Wishlist', '/pages/wishlist · shared wishlists'),
        ('Gift cards', '/collections/gift-cards'),
        ('My invoices', '/pages/my-invoices'),
    ]),
    sect('Content', 'Journal', [
        ('Blog index', '/blogs/our-blogs'),
        ('Articles', '10 articles · latest 16 Dec 2026'),
        ('Reviews', '/pages/reviews'),
    ]),
    sect('Help & company', 'Footer links and info pages', [
        ('FAQ', '/pages/faq'),
        ('Delivery and returns', '/policies/refund-policy · /pages/delivery-return'),
        ('Terms and conditions', '/policies/terms-of-service'),
        ('Contact', '/pages/contact'),
        ('About us', '/pages/about-us'),
        ('Partner with us', '/pages/partner-with-us · /pages/our-partner'),
        ('Advertise · Work with us', '/pages/advertise-with-us · /pages/work-with-us'),
        ('Data sharing opt-out', '/pages/data-sharing-opt-out'),
    ]),
    sect('Indexed utility pages', 'In sitemap.xml, not meant for visitors', [
        ('5 search-results pages', 'search-results, -page, ssr-, -v-next, rapid-'),
        ('Test and app pages', 'hello-page, avada-faqs, thank-page, packages-form'),
        ('App pages', 'collection-bundle, seller-profile, review-in-store-bookings'),
    ], warn=('5 search-results pages', 'Test and app pages', 'App pages')),
]

n_groups = sum(len(d['groups']) for d in nav)
n_cats = sum(len(g['items']) for d in nav for g in d['groups'])
width_shop = 9 * 250 + 8 * 20
sitemap = f'''<div class="artboard" data-name="Sitemap" style="width:{width_shop+160}px">
<h1>setinone.ae sitemap, as it is today</h1>
<p class="sub">Built on 21 Dec 2026 from the live main menu, footer and the store's own sitemap.xml. The menu tree shows every department, group and category link; the lower band shows every other page type.</p>
<div class="kpis">
<div class="kpi"><b>9</b><span>Menu departments</span></div>
<div class="kpi"><b>{n_groups}</b><span>Category groups</span></div>
<div class="kpi"><b>{n_cats}</b><span>Category links in menu</span></div>
<div class="kpi"><b>580</b><span>Collections</span></div>
<div class="kpi"><b>≈22,200</b><span>Products</span></div>
<div class="kpi"><b>114</b><span>Brand pages</span></div>
<div class="kpi"><b>31</b><span>Info pages</span></div>
<div class="kpi"><b>10</b><span>Blog articles</span></div>
</div>
<div class="legend"><span><span class="sw" style="background:{G}"></span>Main menu</span><span><span class="sw" style="background:{R}"></span>Other sections</span><span><span class="sw" style="background:#fff6f2;border:1.5px solid #e0a58f"></span>Indexed but not for visitors</span></div>
<div class="root"><div class="node home">Home  ·  setinone.ae</div></div>
<div class="stem"></div>
<div class="bus" style="width:{width_shop-250}px"></div>
<div style="display:flex;gap:20px;justify-content:space-between;width:{width_shop}px">{''.join('<div style="width:250px"><div class="stem"></div></div>' for _ in nav)}</div>
<div class="cols">{''.join(cols)}</div>
<div style="height:64px"></div>
<h2>Everything outside the main menu</h2>
<div style="height:24px"></div>
<div class="cols" style="gap:24px">{''.join(other)}</div>
</div>'''

# ---------------- USER FLOW ----------------
fcss = f"""
.lane{{display:flex;align-items:stretch;gap:0;margin-top:26px}}
.lab{{width:170px;flex:none;font-family:'Inter Tight',Inter,sans-serif;font-weight:800;font-size:20px;color:{G};padding-top:16px}}
.row{{display:flex;align-items:center;gap:0;flex-wrap:nowrap}}
.step{{width:220px;flex:none;border:1.5px solid {LINE};background:#fff;border-radius:16px;padding:14px 16px;box-sizing:border-box}}
.step b{{display:block;font-size:16px}}
.step small{{display:block;font-size:12.5px;color:{MUT};line-height:1.45;margin-top:4px}}
.step .u{{display:inline-block;margin-top:8px;font-size:11.5px;font-weight:600;color:{G};background:#e5ede9;border-radius:6px;padding:3px 7px}}
.entry{{background:{TILE};border-color:{TILE}}}
.key{{background:{G};border-color:{G};color:#fff}}.key small{{color:#cfe0da}}.key .u{{background:#28463e;color:#fff}}
.dec{{width:150px;height:150px;flex:none;display:grid;place-items:center;position:relative}}
.dec::before{{content:'';position:absolute;width:106px;height:106px;transform:rotate(45deg);background:#fff6f2;border:1.5px solid {R};border-radius:10px}}
.dec span{{position:relative;font-size:13px;font-weight:700;text-align:center;width:96px;color:{INK}}}
.arr{{width:44px;flex:none;display:flex;align-items:center}}
.arr i{{flex:1;height:2px;background:{G}}}
.arr em{{width:0;height:0;border-left:9px solid {G};border-top:6px solid transparent;border-bottom:6px solid transparent}}
.note{{border-radius:14px;background:#fff6f2;border:1.5px dashed {R};padding:12px 14px;font-size:13px;line-height:1.45;width:300px;box-sizing:border-box}}
.note b{{color:{R};display:block;margin-bottom:2px}}
.stack{{display:flex;flex-direction:column;gap:10px}}
.branch{{font-size:12px;font-weight:700;color:{R};margin:0 0 4px 4px}}
"""
A = '<div class="arr"><svg width="44" height="14" viewBox="0 0 44 14" fill="none"><path d="M0 7H34" stroke="#13322b" stroke-width="2"/><path d="M33 1L42 7L33 13Z" fill="#13322b"/></svg></div>'
def step(t, s, u='', cls=''):
    return f'<div class="step {cls}"><b>{e(t)}</b><small>{e(s)}</small>{f"<span class=u>{e(u)}</span>" if u else ""}</div>'
def dec(t): return f'<div class="dec"><span>{e(t)}</span></div>'
def note(t, s): return f'<div class="note"><b>{e(t)}</b>{e(s)}</div>'

flow = f'''<div class="artboard" id="flow" data-name="User flow" style="width:max-content">
<h1>User flow: from landing to first order</h1>
<p class="sub">The current journey on setinone.ae, walked in a browser on 21 Dec 2026 (search for "sofa", Sofas collection, a Conceptual sofa, cart, checkout up to payment; no order placed). Dashed notes mark friction seen on the way.</p>
<div class="legend"><span><span class="sw" style="background:{TILE}"></span>Entry point</span><span><span class="sw" style="background:#fff;border:1.5px solid {LINE}"></span>Page or step</span><span><span class="sw" style="background:{G}"></span>Key conversion step</span><span><span class="sw" style="background:#fff6f2;border:1.5px solid {R}"></span>Decision</span><span><span class="sw" style="background:#fff6f2;border:1.5px dashed {R}"></span>Friction observed</span></div>

<div class="lane"><div class="lab">1 · Arrive</div><div class="row">
<div class="stack">{step('Home page', 'Hero carousel, category tiles, collections', '/', 'entry')}{step('Google or ads', 'Lands straight on a product or collection', '/products/…', 'entry')}</div>{A}
<div class="stack">{step('Social and WhatsApp', 'Instagram, TikTok, Facebook links', 'external', 'entry')}{step('Mobile app banner', 'Download and get 50 AED', 'overlay on mobile', 'entry')}</div>{A}
{dec('How do they look?')}{A}
<div class="stack"><p class="branch">Browse</p>{step('Mega menu', '8 departments → 42 groups → 295 categories, plus Deals', 'header nav')}<p class="branch">Search</p>{step('Search box', 'Type a query, or tap the camera for visual search', '/search?q=')}<p class="branch">Inspire</p>{step('Home collections', 'Rooms, Christmas, Furniture, Decor, Shop the look', 'home sections')}</div>{A}
<div class="stack">{step('Category collection', 'Product grid, 9 sort options', '/collections/sofas')}{step('Search results', 'Filters: Brand (logos), Category with counts', '/search')}{step('Brand page', '114 brand pages', '/pages/brand/…')}</div><div style="width:44px"></div>
{note('Friction', 'On mobile, the app download banner covers the search field when the page loads (21 Dec audit).')}
</div></div>

<div class="lane"><div class="lab">2 · Decide</div><div class="row">
{step('Product page', 'Breadcrumbs, gallery with zoom, brand, price in AED, Tabby and Tamara note', '/collections/…/products/…')}{A}
{step('Product details', 'Accordions: Description, Specifications, Material, Dimensions', 'same page')}{A}
{dec('Has variants?')}{A}
<div class="stack"><p class="branch">Yes</p>{step('Choose options', 'Pick size or colour', 'variant picker')}<p class="branch">No</p>{step('Set quantity', '− / + stepper', 'same page')}</div>{A}
{step('Add to cart', 'Stays on the page; cart icon count goes up', 'ADD TO CART', 'key')}{A}
<div class="stack">{step('Go to cart', 'Cart icon in the header', 'continues in step 3')}{step('Save to wishlist', 'Heart icon', '/pages/wishlist')}{step('Keep browsing', 'Back to collection or search', 'loop to step 1')}</div><div style="width:44px"></div>
{note('Friction', 'No cart drawer or confirmation panel after adding: only the small header badge changes, easy to miss.')}
</div></div>

<div class="lane"><div class="lab">3 · Buy</div><div class="row">
{step('Cart', 'Select location, quantity, remove, gift note, subtotal', '/cart')}{A}
{dec('Check out or continue?')}{A}
{step('Checkout: Contact', 'Email, or Sign in to an account', '/checkouts/cn/…', 'key')}{A}
{step('Delivery', 'UAE address, emirate, phone', 'same page')}{A}
{step('Shipping method', 'Shown after the address', 'same page')}{A}
{step('Payment', 'Apple Pay · cards, wallets, instalments (Tabby, Tamara) · discount code', 'same page')}{A}
{step('Pay now', 'Places the order', 'key step', 'key')}{A}
{step('Order confirmation', 'Shopify thank-you page and email', 'thank you')}
</div></div>

<div class="lane"><div class="lab">4 · After</div><div class="row">
{step('Account', 'Log in or register, see orders', '/account/login')}{A}
{step('Invoices', 'Order invoices page', '/pages/my-invoices')}{A}
{step('Delivery and returns', 'Policy page', '/policies/refund-policy')}{A}
{step('Contact or WhatsApp', 'Customer service', '/pages/contact')}{A}
{step('Review', 'Leave a review', '/pages/reviews')}
</div></div>
</div>'''

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Setinone sitemap and user flow</title><style>{css}{fcss}</style></head>
<body><div class="wrap">{sitemap}{flow}</div></body></html>'''
open(f'{D}/diagrams.html', 'w').write(doc)
print('ok', len(doc))
