"""Audit presentation: 1920x1080 slides as static HTML for Figma import."""
import base64, html, io, json
from PIL import Image

S = '/tmp/claude-0/s/893947392972/scratchpad'
IMG = '/home/user/setinone/reports/home-ui-ux/img'
F = f'{S}/figma/fonts'
OUT = f'{S}/deck/deck.html'
e = html.escape
M = json.load(open(f'{IMG}/metrics.json'))

def pic(path, box=None, w=1400, q=82):
    im = Image.open(path).convert('RGB')
    if box: im = im.crop(box)
    if im.width > w: im = im.resize((w, int(im.height * w / im.width)))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

G, R, INK, MUT, TILE, SAGE, LINE = '#13322b', '#c4502a', '#0f1f1b', '#4f5a55', '#f3f4f1', '#dfe7e2', '#e3e7e4'
slides = []
def slide(section, title, body, dark=False, n=None):
    n = len(slides) + 1
    cls = 'slide dark' if dark else 'slide'
    foot = f'<div class="foot"><span>setinone.ae · UI/UX audit and enhancement plan</span><span>{e(section)} · {n:02d}</span></div>'
    t = f'<h2>{title}</h2>' if title else ''
    slides.append(f'<div class="{cls}" id="s{n:02d}" data-name="{n:02d} · {e(section)}">{t}{body}{foot}</div>')

def bars(rows, maxv, unit='%', hi=None):
    out = ''
    for label, v, sub in rows:
        c = R if (hi and hi(label, v)) else G
        out += f'<div class="bar"><span class="bl">{e(label)}</span><span class="bt"><i style="width:{max(1.5, v / maxv * 100):.1f}%;background:{c}"></i></span><span class="bv">{v}{unit}{f"<small>{e(sub)}</small>" if sub else ""}</span></div>'
    return f'<div class="bars">{out}</div>'

# 1 cover
slides_cover = pic(f'{S}/cap/desktop-fold.png', w=1300)
slide('Cover', '', f'''<div class="cover"><div class="cl">
<span class="logo">SETIN<i>ONE</i></span>
<h1>Website UI/UX audit and enhancement plan</h1>
<p>From the study to heatmaps, focus maps and user flows, to a plan live by 30 December for the Home, Search, Product and Cart pages.</p>
<div class="meta"><span>Audit date<b>Mon 21 Dec 2026</b></span><span>Go-live target<b>Wed 30 Dec 2026</b></span><span>Scope<b>Desktop and mobile</b></span></div>
</div><div class="cr"><img src="{slides_cover}" alt=""></div></div>''', dark=True)

# 2 summary
slide('Summary', 'The catalogue is strong. The path to purchase is not.', f'''
<div class="kpis4">
<div><b>64<small>/100</small></b><span>Clarity score, desktop first screen</span></div>
<div><b>57<small>/100</small></b><span>Clarity score, mobile first screen</span></div>
<div class="hot"><b>926 px</b><span>Scroll on mobile before Add to cart appears</span></div>
<div class="hot"><b>4 taps</b><span>To reach a category from the mobile menu</span></div>
</div>
<div class="cols2">
<div><h3>What works</h3><ul>
<li>Big, well-organised catalogue: 9 departments, 295 categories, about 22,200 products, 114 brands</li>
<li>Consistent photography, one typeface, clear category tiles</li>
<li>88% of text passes WCAG AA; every first-screen item passes</li>
<li>Search is the first thing desktop visitors look at</li></ul></div>
<div><h3>What we fix by Wed 30 Dec</h3><ul>
<li><b>Home:</b> a real headline and promise, no overlay over search, a hero visitors can pause</li>
<li><b>Search:</b> results as you type, with filters that stay in reach</li>
<li><b>Product:</b> price, Tabby and Add to bag always visible on mobile</li>
<li><b>Cart:</b> a clear confirmation after adding, and express checkout</li></ul></div>
</div>''')

# 3 method
cards = [('Captures', 'Home page on desktop (1440 px) and iPhone 13 (390 px), full page and first screen.'),
         ('Attention model', 'Predicted heatmap, focus map and gaze order from image saliency and page layout. Directional, not eye-tracking.'),
         ('Accessibility', 'WCAG 2.2 AA contrast for every text item, link names, headings, tap targets, motion.'),
         ('Site structure', 'Live main menu, footer and the store’s own sitemap.xml: every page type counted.'),
         ('Journey walks', 'Search to checkout on desktop and mobile in a real browser. No order was placed.'),
         ('Design guidance', 'UI/UX Pro Max patterns for home-décor e-commerce, plus current e-commerce trends.')]
slide('Method', 'How we studied the site', '<div class="grid3">' + ''.join(f'<div class="card"><span class="ix">{i + 1}</span><b>{e(t)}</b><p>{e(x)}</p></div>' for i, (t, x) in enumerate(cards)) + '</div><p class="note">Limits: third-party widgets (chat, pop-ups, search app, card fields) were blocked in the test browser, so those parts need a check on a real device.</p>')

# 4 site at a glance
sm = pic(f'{S}/sitemap/board0.png', box=(0, 560, 2570, 2050), w=1500)
kp = [('9', 'Menu departments'), ('42', 'Category groups'), ('295', 'Categories in the menu'), ('580', 'Collections'), ('≈22,200', 'Products'), ('114', 'Brand pages'), ('31', 'Info pages'), ('10', 'Blog articles')]
slide('Site structure', 'A big catalogue behind a three-level menu', f'''<div class="split"><div class="kgrid">{''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in kp)}
<p class="note" style="margin-top:20px">sitemap.xml also lists 5 duplicate search-results pages and test pages such as hello-page, which search engines may index.</p></div>
<div class="shot"><img src="{sm}" alt=""></div></div>''')

# 5 heatmap desktop
aoi = {a['name']: a for a in M['desktop']['aoi_first_screen']}
rows = [(n, aoi[n]['attention'], f"{aoi[n]['area']}% of area") for n in ['Hero banner strip', 'Category tiles row', 'Collection grid (below)', 'Search bar', 'Category nav bar', 'Deals pill', 'Logo']]
slide('Heatmap', 'Desktop: the hero and search take half the attention; Deals and the logo get almost none', f'''<div class="split w"><div class="shot"><img src="{pic(f'{IMG}/heatmap-desktop-first-screen.jpg', w=1300)}" alt=""></div>
<div><h3>Share of first-screen attention</h3>{bars(rows, 45, hi=lambda l, v: l in ('Deals pill', 'Logo'))}<p class="note">Predicted attention, blue (low) to red (high). Hero 41% from 31% of the area; search 9% from 3%.</p></div></div>''')

# 6 heatmap mobile
aoim = {a['name']: a for a in M['mobile']['aoi_first_screen']}
rows = [(n, aoim[n]['attention'], f"{aoim[n]['area']}% of area") for n in ['Hero banner', 'App download banner', 'Logo + header icons', 'Category tiles row', 'Collection grid (below)']]
scr = M['mobile']['attention_by_screen']
rows2 = [(f'Screen {i + 1}', v, '') for i, v in enumerate(scr[:6])]
slide('Heatmap', 'Mobile: the app banner takes a fifth of first-screen attention', f'''<div class="split m"><div class="phone"><img src="{pic(f'{IMG}/heatmap-mobile-first-screen.png', w=390)}" alt=""></div>
<div><h3>Share of first-screen attention</h3>{bars(rows, 35, hi=lambda l, v: l == 'App download banner')}
<h3 style="margin-top:36px">Attention by screen while scrolling</h3>{bars(rows2, 45)}<p class="note">About 40% of all attention stays on the first screen; the Christmas row is on screen 4.</p></div></div>''')

# 7 focus maps
slide('Focus map', 'In the first 3–5 seconds: search, then the hero. On mobile, only the app banner.', f'''<div class="split w2"><div><div class="shot"><img src="{pic(f'{IMG}/focus-desktop-first-screen.jpg', w=1300)}" alt=""></div><p class="cap">Desktop gaze order: 1 search button, 2 search field, 3 hero (Santa), 4 and 6 category menu, 5 dining photo</p></div>
<div><div class="phone sm"><img src="{pic(f'{IMG}/focus-mobile-first-screen.png', w=390)}" alt=""></div><p class="cap">Mobile: the first four fixations land on the app banner; the hero and categories are not reached</p></div></div>''')

# 8 contrast
slide('Contrast', 'Text passes contrast almost everywhere. Two greys fail.', f'''<div class="split w"><div class="shot"><img src="{pic(f'{IMG}/contrast-desktop-first-screen.jpg', w=1300)}" alt=""></div>
<div><div class="kpis2"><div><b>170/193</b><span>Desktop text items pass AA</span></div><div><b>67/76</b><span>Mobile text items pass AA</span></div></div>
<table><tr><th>Text</th><th>Now</th><th>Fix</th></tr>
<tr><td>Brand names under products</td><td><i class="sw" style="background:#999b96"></i>#999B96 · 2.81:1</td><td><i class="sw" style="background:#747571"></i>#747571 · 4.64:1</td></tr>
<tr><td>Blog excerpts</td><td><i class="sw" style="background:#808080"></i>#808080 · 3.95:1</td><td><i class="sw" style="background:#757575"></i>#757575 · 4.61:1</td></tr></table>
<p class="note">Green boxes pass. One CSS change clears all 23 desktop and 9 mobile failures. Text inside banner images can’t be checked or read aloud.</p></div></div>''')

# 9 clarity
def sub(dev): return [(k.replace('_', ' ').capitalize(), v['score'], '') for k, v in M[dev]['clarity_sub'].items() if v['score'] is not None]
slide('Clarity score', 'Clarity: tidy and legible, but no headline and no single focus', f'''<div class="cols2">
<div><h3>Desktop · 64/100</h3>{bars(sub('desktop'), 100, unit='', hi=lambda l, v: v < 50)}</div>
<div><h3>Mobile · 57/100</h3>{bars(sub('mobile'), 100, unit='', hi=lambda l, v: v < 50)}</div></div>
<p class="note" style="margin-top:36px">Headline clarity scores 30: the only message is text inside rotating banner images. Attention focus is low because many elements compete. Target after the sprint: 75+ on both.</p>''')

# 10 findings
F_ = [('High', 'Home', 'No live headline; offers exist only inside banner images'),
      ('High', 'Home · mobile', 'App banner covers the search field on arrival'),
      ('High', 'Home', 'Hero rotates by itself with no pause control (WCAG 2.2.2)'),
      ('High', 'Product · mobile', 'Add to cart starts 926 px down; no sticky bar'),
      ('High', 'Cart', 'No confirmation after adding; only the bag badge changes'),
      ('High', 'Global', '4 links per device have no accessible name (logo, wishlist, hero, app icon)'),
      ('Medium', 'Menu · mobile', 'Three nested accordions: 4 taps to reach a category'),
      ('Medium', 'Global', 'Two greys fail contrast (brand names, blog excerpts)'),
      ('Medium', 'Global', 'No H1; 38 H2s, most of them product names'),
      ('Medium', 'Performance', '1.6 MB of HTML, 492 images of which 51 lazy-load'),
      ('Low', 'SEO', 'Duplicate search and test pages listed in sitemap.xml'),
      ('Low', 'Product cards', '“48 Hrs” badge is never explained')]
slide('Findings', 'Twelve findings, six of them high impact', '<table class="ft"><tr><th>Severity</th><th>Where</th><th>Finding</th></tr>' + ''.join(f'<tr><td><span class="sev {s.lower()}">{s}</span></td><td>{e(w)}</td><td>{e(t)}</td></tr>' for s, w, t in F_) + '</table>')

# 11 desktop flow
slide('User flow · desktop', 'Desktop journey: four stages, and the cart barely confirms an add', f'''<div class="shot full"><img src="{pic(f'{S}/sitemap/board1.png', w=1700)}" alt=""></div>''')

# 12 mobile flow today
mf = pic(f'{S}/sitemap/mprev.png', box=(0, 540, 1702, 3073), w=1100)
slide('User flow · mobile', 'Mobile journey today: four points where visitors lose momentum', f'''<div class="split m2"><div class="shot tall"><img src="{mf}" alt=""></div>
<div class="kgrid two">{''.join(f'<div class="hotb"><b>{a}</b><span>{b}</span></div>' for a, b in [('926 px', 'Scroll before Add to cart; the screen is 664 px'), ('0', 'Sticky Add to cart bars or cart drawers'), ('4 taps', 'Menu → Furniture → Sofas & Armchairs → Sofas'), ('1 overlay', 'The app banner covers search on arrival')])}
<p class="note" style="grid-column:1/-1">Every screen is a real iPhone 13 screenshot from the walk on 21 Dec 2026.</p></div></div>''')

# 13 fixed flow
ff = pic(f'{S}/fixed/fprev.png', box=(0, 400, 1660, 2540), w=1200)
cmp = [('Add to bag on product page', '926 px down', 'Always visible, sticky'), ('Feedback after adding', 'Badge only', 'Sheet with Checkout'), ('Taps to Sofas', '4', '2'), ('Overlay on arrival', 'App banner', 'None')]
slide('Fixed flow', 'Recommended mobile flow: the same journey with the friction removed', f'''<div class="split m2"><div class="shot tall"><img src="{ff}" alt=""></div>
<div><table><tr><th>Problem</th><th>Today</th><th>Fixed</th></tr>{''.join(f'<tr><td>{a}</td><td class="was">{b}</td><td class="now">{c}</td></tr>' for a, b, c in cmp)}</table>
<p class="note">Nine screens in Figma, Page 1: Shop tab, search as you type, sticky Add to bag, added-to-bag sheet, express checkout, order tracking with the app offer.</p></div></div>''')

# 14 redesign direction
md = pic(f'{S}/figma/modern-desktop.png', box=(0, 0, 1440, 1180), w=1300)
mm = pic(f'{S}/figma/modern-mobile.png', box=(0, 0, 390, 844), w=390)
slide('Redesign', 'Design direction: modern, editorial, and built around the trends that sell', f'''<div class="split w3"><div class="shot"><img src="{md}" alt=""></div><div class="phone sm"><img src="{mm}" alt=""></div>
<div><ul class="tick">{''.join(f'<li>{t}</li>' for t in ['Bento hero: five offers at once instead of one rotating slide', 'Story circles for campaigns and rooms', 'Search that understands plain sentences, plus photo search', 'Product rails with quick Add and Save', 'Shoppable room photos', 'Bottom tab bar on mobile'])}</ul>
<p class="note">Full designs in Figma, Page 3 (modern and classic, desktop and mobile).</p></div></div>''')

# 15 page by page
pages = [('Home', ['Live H1 and one-line promise in the hero', 'App banner after scroll, never over search', 'Hero you can pause, whole slides only', 'Perks strip: Tabby/Tamara, delivery, 100+ brands', 'Christmas edit on screen 2'], 'Clarity score 75+'),
         ('Search', ['Results as you type: categories, brands, products with prices', 'Results page with sticky Filters and Sort', 'Useful page when nothing matches', 'Photo search kept in the search bar'], 'Search to product clicks'),
         ('Product details', ['Price, Tabby split, delivery and options in the first screen', 'Sticky Add to bag bar on mobile', 'Real H1, image alt text, tidy accordions', 'Complete the look'], 'Mobile add-to-cart rate'),
         ('Cart', ['Added-to-bag sheet with View bag and Checkout', 'One clear total and discount code', 'Express Apple Pay and Tabby', 'Location choice moves to checkout'], 'Cart to checkout rate')]
slide('Plan by page', 'What changes on each page', '<div class="grid4">' + ''.join(f'<div class="pcol"><h3>{e(t)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul><div class="meas">Measure<b>{e(m)}</b></div></div>' for t, xs, m in pages) + '</div>')

# 16 timeline
days = [('Mon', '21'), ('Tue', '22'), ('Wed', '23'), ('Thu', '24'), ('Fri', '25'), ('Sat', '26'), ('Sun', '27'), ('Mon', '28'), ('Tue', '29'), ('Wed', '30')]
ND = len(days)
tl = [('Audit and plan', [(0, 1, 'Audit done', 'done')]),
      ('Quick wins: a11y', [(1, 1, 'Ship fixes', 'build')]),
      ('Home', [(1, 1, 'Design', 'design'), (2, 2, 'Build', 'build')]),
      ('Search', [(1, 2, 'Design', 'design'), (3, 2, 'Build', 'build')]),
      ('Product details', [(2, 1, 'Design', 'design'), (3, 2, 'Build', 'build')]),
      ('Cart', [(2, 1, 'Design', 'design'), (4, 1, 'Build', 'build'), (5, 2, 'Buffer', 'buffer')]),
      ('Testing and QA', [(5, 2, 'Buffer · device QA', 'buffer'), (7, 1, 'Final fixes', 'build'), (8, 2, 'Testing and QA', 'qa')]),
      ('Go live', [(9, 1, 'Go live', 'launch')])]
grid = '<div class="tl"><div class="tlh"><span></span>' + ''.join(f'<span class="{"we" if d[0] in ("Sat", "Sun") else ""}">{d[0]}<b>{d[1]} Dec</b></span>' for d in days) + '</div>'
for name, segs in tl:
    cells = ''.join(f'<span class="cell{" we" if d[0] in ("Sat", "Sun") else ""}"></span>' for d in days)
    bars_ = ''.join(f'<i class="seg {k}" style="left:calc({s} * 100% / {ND} + 4px);width:calc({w} * 100% / {ND} - 8px)">{e(t)}</i>' for s, w, t, k in segs)
    grid += f'<div class="tlr"><span class="tln">{e(name)}</span><div class="tlc">{cells}{bars_}</div></div>'
ms = [(0, 'Audit sign-off'), (2, 'Designs approved'), (7, 'Code complete on staging'), (9, 'Go live')]
grid += '<div class="tlr ms"><span class="tln">Milestones</span><div class="tlc">' + ''.join(f'<span class="cell"></span>' for _ in days) + ''.join(f'<i class="mile" style="left:calc({d} * 100% / {ND} + 6px)"><em></em>{e(t)}</i>' for d, t in ms) + '</div></div></div>'
slide('Timeline', 'Plan: tested on 29–30 December, live on Wednesday 30', grid + '<div class="leg"><span><i class="seg done"></i>Done</span><span><i class="seg design"></i>Design</span><span><i class="seg build"></i>Build</span><span><i class="seg buffer"></i>Buffer</span><span><i class="seg qa"></i>Testing</span><span><i class="seg launch"></i>Go live</span><span class="note" style="margin:0">Build happens on a duplicate (unpublished) Shopify theme; publish on Wed 30 after testing.</span></div>')

# 17 risks and measure
slide('Risks and measurement', 'What could slow us down, and how we’ll know it worked', f'''<div class="grid3">
<div class="card"><b>Needs from Setinone</b><ul><li>Theme and app admin access by Tue 22</li><li>Wording for the 48h badge and the delivery promise</li><li>Search app settings for results as you type</li><li>Tabby and Tamara widget on the product page</li></ul></div>
<div class="card"><b>Risks</b><ul><li>Christmas week: confirm who works on Thu 24 and Fri 25</li><li>Checkout layout changes depend on the Shopify plan; express buttons do not</li><li>Third-party apps can slow pages and override styles</li></ul></div>
<div class="card"><b>How we measure</b><ul><li>Re-run this audit on Wed 30: clarity, contrast, heatmap</li><li>Real heatmaps with Microsoft Clarity or Hotjar</li><li>Compare one week before and after: mobile add-to-cart, cart to checkout, search exits</li></ul></div></div>''')

css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/inter.woff2','rb').read()).decode()}) format('woff2')}}
@font-face{{font-family:'Inter Tight';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/intertight.woff2','rb').read()).decode()}) format('woff2')}}
*{{box-sizing:border-box}}body{{margin:0;background:#d9dcd8;font-family:Inter,sans-serif;color:{INK}}}
.wrap{{display:flex;flex-direction:column;gap:80px;padding:40px}}
.slide{{width:1920px;height:1080px;background:#fff;position:relative;padding:88px 110px 120px;overflow:hidden;flex:none}}
.slide.dark{{background:{G};color:#fff}}
h1,h2,h3,p,ul{{margin:0}}
h2{{font-family:'Inter Tight';font-weight:800;font-size:54px;line-height:1.04;letter-spacing:-0.03em;max-width:1600px;margin-bottom:48px}}
h3{{font-size:22px;font-weight:700;margin-bottom:16px}}
.foot{{position:absolute;left:110px;right:110px;bottom:44px;display:flex;justify-content:space-between;font-size:16px;color:{MUT}}}
.dark .foot{{color:#a9c4bb}}
.note{{font-size:17px;color:{MUT};line-height:1.5;margin-top:18px}}
.cap{{font-size:17px;color:{MUT};margin-top:14px;line-height:1.45}}
ul{{padding-left:22px}}li{{font-size:21px;line-height:1.45;margin-bottom:10px}}
.cover{{display:grid;grid-template-columns:860px 1fr;gap:70px;height:100%;align-items:center}}
.logo{{font-family:'Inter Tight';font-weight:800;font-size:34px;letter-spacing:-0.03em}}.logo i{{font-style:normal;color:#e0754f}}
.cover h1{{font-family:'Inter Tight';font-weight:800;font-size:84px;line-height:0.98;letter-spacing:-0.035em;margin-top:40px}}
.cover p{{font-size:24px;color:#cfdcd6;line-height:1.45;margin-top:28px;max-width:760px}}
.meta{{display:flex;gap:40px;margin-top:48px}}.meta span{{font-size:16px;color:#a9c4bb}}.meta b{{display:block;font-size:24px;color:#fff;margin-top:4px}}
.cr img{{width:100%;border-radius:20px;box-shadow:0 30px 60px rgba(0,0,0,.35)}}
.kpis4{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}}
.kpis4 div,.kpis2 div{{background:{TILE};border-radius:22px;padding:26px 28px}}
.kpis4 b,.kpis2 b{{display:block;font-family:'Inter Tight';font-size:62px;font-weight:800;letter-spacing:-0.03em;line-height:1}}
.kpis4 small{{font-size:26px;color:{MUT}}}
.kpis4 span,.kpis2 span{{display:block;font-size:18px;color:{MUT};margin-top:10px}}
.kpis4 .hot{{background:{R};color:#fff}}.kpis4 .hot span{{color:#ffe3d6}}
.cols2{{display:grid;grid-template-columns:1fr 1fr;gap:60px;margin-top:44px}}
.grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
.card{{background:{TILE};border-radius:22px;padding:28px 30px}}.card b{{font-size:23px;display:block;margin-bottom:10px}}.card p{{font-size:18px;color:{MUT};line-height:1.5}}
.card li{{font-size:19px}}
.ix{{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:{G};color:#fff;font-weight:700;margin-bottom:16px}}
.split{{display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:start}}
.split.w{{grid-template-columns:1.25fr 1fr}}.split.m{{grid-template-columns:400px 1fr;gap:80px}}.split.w2{{grid-template-columns:1.3fr 0.6fr;gap:70px}}
.split.m2{{grid-template-columns:1fr 1fr}}.split.w3{{grid-template-columns:1.25fr 300px 1fr;gap:44px}}
.shot{{border-radius:18px;overflow:hidden;border:1px solid {LINE}}}.shot img{{width:100%;display:block}}
.shot.full{{max-height:780px}}.shot.tall{{height:740px}}.shot.tall img{{object-fit:cover;object-position:top}}
.phone{{width:400px;border-radius:44px;border:10px solid {INK};overflow:hidden}}.phone img{{width:100%;display:block}}
.phone.sm{{width:300px;border-width:8px;border-radius:36px}}
.kgrid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.kgrid div{{background:{TILE};border-radius:18px;padding:20px 22px}}
.kgrid b{{display:block;font-family:'Inter Tight';font-size:46px;font-weight:800;letter-spacing:-0.03em;line-height:1}}.kgrid span{{display:block;font-size:17px;color:{MUT};margin-top:8px}}
.kgrid .hotb{{background:#fff3ee}}.kgrid .hotb b{{color:{R}}}
.bars{{display:grid;gap:14px}}
.bar{{display:grid;grid-template-columns:230px 1fr 140px;gap:14px;align-items:center;font-size:18px}}
.bt{{height:18px;background:{LINE};border-radius:9px;overflow:hidden}}.bt i{{display:block;height:100%;border-radius:9px}}
.bv{{font-weight:700;text-align:right}}.bv small{{display:block;font-weight:400;font-size:13px;color:{MUT}}}
.kpis2{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:28px}}.kpis2 b{{font-size:48px}}
table{{width:100%;border-collapse:collapse;font-size:19px}}th{{text-align:left;font-size:15px;color:{MUT};font-weight:600;padding:10px 12px;border-bottom:2px solid {LINE}}}
td{{padding:14px 12px;border-bottom:1px solid {LINE};vertical-align:middle}}
.sw{{display:inline-block;width:16px;height:16px;border-radius:4px;margin-right:8px;vertical-align:-2px}}
td.was{{color:{MUT};text-decoration:line-through;text-decoration-color:{R}}}td.now{{font-weight:700;color:{G}}}
.ft td{{padding:11px 12px;font-size:19px}}
.sev{{display:inline-block;border-radius:999px;padding:4px 12px;font-size:14px;font-weight:700;color:#fff}}.sev.high{{background:#dc2626}}.sev.medium{{background:#d97706}}.sev.low{{background:#64748b}}
.tick{{list-style:none;padding:0}}.tick li{{padding-left:34px;position:relative}}.tick li::before{{content:'';position:absolute;left:0;top:8px;width:18px;height:18px;border-radius:50%;background:{R}}}
.grid4{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}}
.pcol{{background:{TILE};border-radius:22px;padding:28px 26px;display:flex;flex-direction:column;min-height:640px}}
.pcol h3{{font-family:'Inter Tight';font-size:30px;font-weight:800;letter-spacing:-0.02em}}.pcol li{{font-size:19px}}
.meas{{margin-top:auto;background:#fff;border-radius:14px;padding:14px 16px;font-size:14px;color:{MUT}}}.meas b{{display:block;font-size:19px;color:{G};margin-top:2px}}
.tl{{border:1px solid {LINE};border-radius:20px;overflow:hidden}}
.tlh,.tlr{{display:grid;grid-template-columns:240px 1fr}}
.tlh{{grid-template-columns:240px repeat(10,1fr);background:{TILE};font-size:15px;color:{MUT}}}.tlh span{{padding:12px 10px;text-align:center}}.tlh b{{display:block;font-size:19px;color:{INK}}}.tlh .we{{background:#e8ebe8}}
.tln{{padding:0 18px;display:flex;align-items:center;font-weight:700;font-size:19px;border-top:1px solid {LINE}}}
.tlc{{position:relative;display:grid;grid-template-columns:repeat(10,1fr);height:70px;border-top:1px solid {LINE}}}
.cell{{border-left:1px solid {LINE}}}.cell.we{{background:repeating-linear-gradient(135deg,#f3f4f1 0 8px,#eceee9 8px 16px)}}
.seg{{position:absolute;top:16px;height:46px;border-radius:12px;display:flex;align-items:center;padding:0 14px;font-style:normal;font-size:15px;font-weight:700;color:#fff;white-space:nowrap;overflow:hidden}}
.seg.done{{background:#64748b}}.seg.design{{background:#3b6f61}}.seg.build{{background:{G}}}.seg.buffer{{background:#fff;color:{MUT};border:2px dashed #9aa59f}}.seg.launch{{background:{R}}}.seg.qa{{background:#2f6f8f}}
.ms .tlc{{height:70px}}
.mile{{position:absolute;top:14px;display:flex;align-items:center;gap:8px;font-style:normal;font-size:14px;font-weight:700;white-space:nowrap}}
.mile em{{width:18px;height:18px;transform:rotate(45deg);background:{R};display:inline-block}}
.leg{{display:flex;gap:26px;align-items:center;margin-top:22px;font-size:16px;color:{MUT}}}.leg .seg{{position:static;width:34px;height:18px;padding:0;display:inline-block;vertical-align:-4px;margin-right:8px;border-radius:6px}}
"""
doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Setinone audit presentation</title><style>{css}</style></head><body><div class="wrap">{"".join(slides)}</div></body></html>'
open(OUT, 'w').write(doc)
print('slides', len(slides), 'bytes', len(doc))
