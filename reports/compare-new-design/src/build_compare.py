"""Old live home page vs new Figma design: comparison slides (1920x1080) for Figma import."""
import base64, html, io, json
from PIL import Image

S = '/tmp/claude-0/s/893947392972/scratchpad'
O = f'{S}/compare/out'
IMG = '/home/user/setinone/reports/home-ui-ux/img'
F = f'{S}/figma/fonts'
e = html.escape
R_ = json.load(open(f'{O}/compare.json'))
NEW, OLD = R_['new'], R_['old']

def pic(path, box=None, w=1300, h=None, q=82):
    im = Image.open(path).convert('RGB')
    if box: im = im.crop(box)
    if h and im.height > h: im = im.resize((int(im.width * h / im.height), h))
    if im.width > w: im = im.resize((w, int(im.height * w / im.width)))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

G, R, INK, MUT, TILE, LINE, OK, BAD = '#13322b', '#c4502a', '#0f1f1b', '#4f5a55', '#f3f4f1', '#e3e7e4', '#1f8a5b', '#dc2626'
slides = []
def slide(section, title, body):
    n = len(slides) + 1
    slides.append(f'<div class="slide" id="c{n:02d}" data-name="{n:02d} · {e(section)}"><h2>{title}</h2>{body}<div class="foot"><span>setinone.ae · live site vs new design (Figma, 24 Dec 2026)</span><span>{e(section)} · {n:02d}</span></div></div>')

# 1 scorecard
rows = [('Clarity score, first screen', '64 / 100', f"{NEW['clarity']} / 100", 'worse'),
        ('Attention on the hero', '41%', f"{[a for a in NEW['aoi'] if a['name']=='Hero banner strip'][0]['attention']:.0f}%", 'note'),
        ('Attention on search', '8.9%', f"{[a for a in NEW['aoi'] if a['name']=='Search bar'][0]['attention']:.1f}%", 'worse'),
        ('Live headline in the first screen', 'No', 'No', 'same'),
        ('Page length', '8.5 screens', f"{NEW['height']/900:.1f} screens", 'worse'),
        ('Attention reaching screens 1–2', f"{sum(OLD['screens_same_model'][:2]):.0f}%", f"{sum(NEW['screens'][:2]):.0f}%", 'worse'),
        ('Text passing WCAG AA', '88% (170/193)', '88% (370/421)', 'same'),
        ('Text smaller than 12 px', '0', '61', 'worse'),
        ('H1 headings', '0', '5, none on screen 1', 'worse'),
        ('Clickable targets on screen 1', '27', '22', 'better')]
tag = {'worse': ('Worse', BAD), 'better': ('Better', OK), 'same': ('No change', '#64748b'), 'note': ('Bigger', '#d97706')}
slide('Scorecard', 'The new design is richer, but the audit’s top fixes are not in it yet', '<table class="sc"><tr><th>Measure (desktop)</th><th>Live site</th><th>New design</th><th></th></tr>' + ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td><b>{e(c)}</b></td><td><span class="pill" style="background:{tag[d][1]}">{tag[d][0]}</span></td></tr>' for a, b, c, d in rows) + '</table><p class="note">Same attention, contrast and clarity model as the 21 Dec audit. New design: Figma node 221:4948, desktop 1440 px. Mobile was not part of this design.</p>')

# 2 first screen heatmaps
slide('First screen', 'First screen: the hero takes three quarters of the attention; search almost disappears', f'''<div class="two">
<div><div class="lab">Live site</div><div class="shot"><img src="{pic(f'{IMG}/heatmap-desktop-first-screen.jpg', w=820)}" alt=""></div><p class="cap">Hero 41% · search 9% · category tiles 18% (visible on screen 1)</p></div>
<div><div class="lab new">New design</div><div class="shot"><img src="{pic(f'{O}/new-heatmap-first-screen.jpg', w=820)}" alt=""></div><p class="cap">Hero 76% from 68% of the area · search 1.3% · categories pushed below the first screen</p></div></div>''')

# 3 focus
slide('Focus map', 'In the first seconds, eyes go to the tree, not to search or a message', f'''<div class="two">
<div><div class="lab">Live site</div><div class="shot"><img src="{pic(f'{IMG}/focus-desktop-first-screen.jpg', w=820)}" alt=""></div><p class="cap">1 search button · 2 search field · 3 hero · 4, 6 menu · 5 dining photo</p></div>
<div><div class="lab new">New design</div><div class="shot"><img src="{pic(f'{O}/new-focus-first-screen.jpg', w=820)}" alt=""></div><p class="cap">1 tree thumbnails · 2, 5, 6 top bar · 3 armchair · 4 kids’ room. Search is not among the first six.</p></div></div>''')

# 4 clarity
lab = {'visual_complexity': 'Visual complexity', 'attention_focus': 'Attention focus', 'competing_targets': 'Competing targets', 'headline_clarity': 'Headline clarity', 'text_legibility': 'Text legibility'}
bars = ''
for k, l in lab.items():
    o, n = OLD['sub'][k]['score'], NEW['sub'][k]['score']
    bars += f'<div class="cb"><span class="cl">{l}</span><div class="ct"><div class="r"><i style="width:{max(1,o)}%;background:#9aa59f"></i><em>{o}</em></div><div class="r"><i style="width:{max(1,n)}%;background:{R if n < o else G}"></i><em>{n}</em></div></div></div>'
slide('Clarity', f'Clarity drops from 64 to {NEW["clarity"]}: many pictures compete and none leads', f'''<div class="leg2"><span><i style="background:#9aa59f"></i>Live site · 64</span><span><i style="background:{G}"></i>New design · {NEW["clarity"]}</span></div><div class="cbs">{bars}</div>
<p class="note">Attention focus falls from 26% to {NEW['sub']['attention_focus']['value']}% of attention in the hottest tenth of the screen: five hero pictures of equal weight split the eye. Headline clarity stays at 30: the message is still inside images.</p>''')

# 5 checklist
CK = [('Fixed', 'Perks strip under the hero (brands, Tabby/Tamara, delivery, photo search)'),
      ('Fixed', 'Wishlist and Add to cart on every product card'),
      ('Fixed', 'Shop the look with a product list beside the photo'),
      ('Fixed', 'App offer moved off search, into its own band'),
      ('Fixed', 'New “Need a hand?” with WhatsApp and email, and a full category directory in the footer'),
      ('Partly', 'Seasonal campaign higher: Winter Offers on screen 3, but the Christmas Gift Kit is on screen 7'),
      ('Not yet', 'Live headline and promise in the first screen (it is on screen 7; the hero is images with text)'),
      ('Not yet', 'Hero: whole slides only, with a pause control (left banner cut at the edge; no controls)'),
      ('Not yet', 'Brand-name grey #999B96 → #747571 (25 items still fail at 2.81:1)'),
      ('Not yet', 'One H1, sections H2 (the design has 5 H1s)'),
      ('Worse', 'Search prominence: pale outlined field, attention 9% → 1%')]
col = {'Fixed': OK, 'Partly': '#d97706', 'Not yet': BAD, 'Worse': BAD}
slide('Audit checklist', 'Against the audit: five fixes in, five still open, one step back', '<table class="ck">' + ''.join(f'<tr><td><span class="pill" style="background:{col[s]}">{s}</span></td><td>{e(t)}</td></tr>' for s, t in CK) + '</table>')

# 6 content issues
IS = [('Repeated products', 'You recently viewed, Christmas collection and The furniture collection show the same five products.'),
      ('Wrong product data', 'The Christmas collection shows furniture names and prices under Christmas photos (a wreath labelled “Arco Sideboard - Green”).'),
      ('Repeated sections', 'The Christmas banner appears 3 times, the Outdoor banner twice, Shop the look twice, the perks strip twice.'),
      ('Wrong language', 'Hero banner in Italian (“L’albero di Natale come protagonista”); Decor tile in Turkish (“Yeni yıl. Yeni anılar. Aynı konfor.”).'),
      ('Placeholder text', '“48h on marked items [confirm wording]” is still shown, twice.'),
      ('Tiny text', '61 texts are under 12 px, mostly old prices and Add to cart labels at 10.7–11.4 px.'),
      ('New contrast failures', 'Old prices #838383 (3.79:1), New-arrival prices on taupe (2.26–3.62:1), room-card price and “View product” (2.3–3.4:1), orange label on a light photo (2.2:1).'),
      ('Image alt text', 'Every product image has the same description: “A mid-century modern sideboard…”.')]
slide('Fix before build', 'Eight content and build issues to fix in the file before development', '<div class="grid2">' + ''.join(f'<div class="card"><b>{e(t)}</b><p>{e(x)}</p></div>' for t, x in IS) + '</div>')

# 7 page length
so, sn = OLD['screens_same_model'], NEW['screens']
mx = max(so + sn)
def series(v, c): return ''.join(f'<div class="sbar"><i style="height:{x / mx * 100:.0f}%;background:{c}"></i><em>{x:.0f}</em></div>' for x in v)
slide('Page length', 'The page grew from 8.5 to 14.8 screens, so most sections are seen by few', f'''<div class="pl"><div>
<h3>Share of attention by screen, scrolling down</h3>
<div class="sr"><span class="sl">Live site</span><div class="sbs">{series(so, '#9aa59f')}</div></div>
<div class="sr"><span class="sl">New design</span><div class="sbs">{series(sn, G)}</div></div>
<p class="note">Same page-level model for both (image saliency, screen position and scroll drop-off). Screens 3 to 15 of the new page each get 2–6%: Christmas, Shop the look and the outdoor sections sit there.</p></div>
<div class="tall"><div><img src="{pic(f'{O}/old-heatmap-full-same-model.jpg', w=1440)}" style="width:{1440*760/NEW['height']:.0f}px" alt=""><span>Live site<br>8.5 screens</span></div><div><img src="{pic(f'{O}/new-heatmap-full.jpg', w=1440)}" style="width:{1440*760/NEW['height']:.0f}px" alt=""><span>New design<br>{NEW['height']/900:.1f} screens</span></div></div></div>''')

# 8 recommendations
slide('Next steps', 'Keep the new sections, fix the first screen, and cut the page by a third', '''<div class="grid3">
<div class="card"><b>Keep</b><ul><li>Perks strip under the hero</li><li>Wishlist and Add to cart on cards</li><li>Shop the look with its list</li><li>Need a hand? and the footer directory</li><li>App band away from search</li></ul></div>
<div class="card"><b>Change on screen 1</b><ul><li>One hero with a live H1 and button</li><li>Whole slides, with pause</li><li>Dark search button again</li><li>Category tiles back above the fold</li><li>English (and Arabic) banner text only</li></ul></div>
<div class="card"><b>Tidy the page</b><ul><li>Remove repeated rails and banners: aim for 9–10 screens</li><li>Real data in each rail</li><li>Brand names #747571; nothing under 12 px</li><li>One H1; unique alt text</li><li>Replace “[confirm wording]”</li></ul></div></div>''')

css = f"""
@font-face{{font-family:'Inter';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/inter.woff2','rb').read()).decode()}) format('woff2')}}
@font-face{{font-family:'Inter Tight';font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(F+'/intertight.woff2','rb').read()).decode()}) format('woff2')}}
*{{box-sizing:border-box}}body{{margin:0;background:#d9dcd8;font-family:Inter,sans-serif;color:{INK}}}
.wrap{{display:flex;flex-direction:column;gap:80px;padding:40px}}
.slide{{width:1920px;height:1080px;background:#fff;position:relative;padding:84px 110px 120px;overflow:hidden;flex:none}}
h2{{font-family:'Inter Tight';font-weight:800;font-size:52px;line-height:1.04;letter-spacing:-0.03em;max-width:1650px;margin:0 0 40px}}
h3{{font-size:22px;margin:0 0 18px}}p{{margin:0}}
.foot{{position:absolute;left:110px;right:110px;bottom:44px;display:flex;justify-content:space-between;font-size:16px;color:{MUT}}}
.note{{font-size:17px;color:{MUT};line-height:1.5;margin-top:18px}}.cap{{font-size:17px;color:{MUT};margin-top:12px;line-height:1.45}}
table{{width:100%;border-collapse:collapse}}th{{text-align:left;font-size:15px;color:{MUT};font-weight:600;padding:8px 14px;border-bottom:2px solid {LINE}}}
td{{padding:11px 14px;border-bottom:1px solid {LINE};font-size:21px;vertical-align:middle}}
.pill{{display:inline-block;border-radius:999px;padding:5px 14px;font-size:15px;font-weight:700;color:#fff;white-space:nowrap}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:40px}}
.lab{{font-weight:700;font-size:20px;margin-bottom:12px;color:{MUT}}}.lab.new{{color:{G}}}
.shot{{border-radius:16px;overflow:hidden;border:1px solid {LINE}}}.shot img{{width:100%;display:block}}
.leg2{{display:flex;gap:30px;font-size:18px;margin-bottom:26px}}.leg2 i{{display:inline-block;width:18px;height:18px;border-radius:5px;vertical-align:-3px;margin-right:8px}}
.cbs{{display:grid;gap:22px}}.cb{{display:grid;grid-template-columns:280px 1fr;gap:20px;align-items:center}}.cl{{font-size:21px;font-weight:600}}
.ct{{display:grid;gap:6px}}.r{{display:flex;align-items:center;gap:12px;height:24px}}.r i{{display:block;height:24px;border-radius:12px}}.r em{{font-style:normal;font-weight:700;font-size:18px}}
.ck td{{font-size:20px;padding:10px 14px}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
.card{{background:{TILE};border-radius:20px;padding:20px 26px}}.card b{{display:block;font-size:21px;margin-bottom:6px}}.card p{{font-size:17px;color:{MUT};line-height:1.45}}
.card ul{{padding-left:22px;margin:8px 0 0}}.card li{{font-size:20px;line-height:1.45;margin-bottom:8px}}
.pl{{display:grid;grid-template-columns:1fr 560px;gap:50px}}
.sr{{display:grid;grid-template-columns:150px 1fr;gap:16px;align-items:end;margin-bottom:26px}}.sl{{font-weight:700;font-size:18px;padding-bottom:28px}}
.sbs{{display:flex;gap:6px;align-items:flex-end;height:220px}}.sbar{{width:56px;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:4px;flex:none}}
.sbar i{{display:block;width:100%;border-radius:6px 6px 0 0}}.sbar em{{font-style:normal;font-size:13px;color:{MUT};order:2}}
.tall{{display:flex;gap:40px;align-items:flex-start;height:760px;justify-content:center}}.tall div{{display:flex;gap:14px;align-items:flex-start}}.tall img{{border-radius:6px;border:1px solid {LINE};display:block}}.tall span{{font-size:17px;font-weight:700;color:{MUT};line-height:1.4}}
"""
doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Setinone live site vs new design</title><style>{css}</style></head><body><div class="wrap">{"".join(slides)}</div></body></html>'
open(f'{S}/compare/compare.html', 'w').write(doc)
print('slides', len(slides), len(doc))
