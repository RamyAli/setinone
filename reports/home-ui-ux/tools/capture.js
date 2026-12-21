// Capture setinone.ae home page: full-page screenshots + DOM metrics (desktop + mobile)
const { chromium, devices } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUT = process.argv[2];
const PAGE_URL = 'https://setinone.ae/';

const profiles = [
  { name: 'desktop', ctx: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 } },
  { name: 'mobile', ctx: { ...devices['iPhone 13'], deviceScaleFactor: 1 } },
];

async function collect(page) {
  return page.evaluate(() => {
    const vw = window.innerWidth, vh = window.innerHeight;
    const parseRGBA = (s) => {
      const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null;
      const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number);
      return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
    };
    const visible = (el) => {
      const cs = getComputedStyle(el);
      if (cs.visibility === 'hidden' || cs.display === 'none' || Number(cs.opacity) === 0) return false;
      const r = el.getBoundingClientRect();
      return r.width > 1 && r.height > 1;
    };
    // effective opacity along the ancestor chain
    const effOpacity = (el) => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) o *= Number(getComputedStyle(e).opacity); return o; };
    // walk up for solid background; flag images/gradients
    const bgInfo = (el) => {
      for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
        const cs = getComputedStyle(e);
        if (cs.backgroundImage && cs.backgroundImage !== 'none') return { kind: 'image' };
        const c = parseRGBA(cs.backgroundColor);
        if (c && c.a > 0.95) return { kind: 'solid', color: c };
        if (c && c.a > 0.05) return { kind: 'translucent', color: c };
      }
      return { kind: 'solid', color: { r: 255, g: 255, b: 255, a: 1 } };
    };
    // is there an img/video/picture painted under this box?
    const overMedia = (r) => {
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      if (cy < 0 || cy > vh || cx < 0 || cx > vw) return null; // checked later per-scroll
      return null;
    };
    const sy = window.scrollY;
    const abs = (r) => ({ x: r.left + window.scrollX, y: r.top + sy, w: r.width, h: r.height });

    const texts = [];
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
      acceptNode: (n) => n.textContent.trim().length > 1 ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT,
    });
    const seen = new Set();
    let n;
    while ((n = walker.nextNode())) {
      const el = n.parentElement;
      if (!el || seen.has(el)) continue;
      if (['SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE'].includes(el.tagName)) continue;
      if (!visible(el)) continue;
      const range = document.createRange(); range.selectNodeContents(n);
      const r = range.getBoundingClientRect();
      if (r.width < 2 || r.height < 2) continue;
      seen.add(el);
      const cs = getComputedStyle(el);
      texts.push({
        text: n.textContent.trim().replace(/\s+/g, ' ').slice(0, 80),
        tag: el.tagName.toLowerCase(),
        box: abs(r),
        fontSize: parseFloat(cs.fontSize), fontWeight: Number(cs.fontWeight) || 400,
        fontFamily: cs.fontFamily.split(',')[0].replace(/["']/g, ''),
        lineHeight: cs.lineHeight, color: parseRGBA(cs.color), opacity: effOpacity(el),
        bg: bgInfo(el), clickable: !!el.closest('a,button,[role=button]'),
        textShadow: cs.textShadow !== 'none',
      });
    }

    const interactive = [...document.querySelectorAll('a[href],button,input,select,textarea,[role=button],summary')]
      .filter(visible).map((el) => {
        const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
        const name = (el.getAttribute('aria-label') || el.innerText || el.getAttribute('title') || el.getAttribute('alt') ||
          (el.querySelector('img[alt]') || {}).alt || el.value || el.placeholder || '').trim().replace(/\s+/g, ' ').slice(0, 60);
        return { tag: el.tagName.toLowerCase(), name, box: abs(r), bg: parseRGBA(cs.backgroundColor), cursor: cs.cursor,
          isButtonLike: (parseRGBA(cs.backgroundColor) || { a: 0 }).a > 0.5 || el.tagName === 'BUTTON' || /btn|button/i.test(el.className) };
      });

    const images = [...document.querySelectorAll('img,video,svg')].filter(visible).map((el) => {
      const r = el.getBoundingClientRect();
      return { tag: el.tagName.toLowerCase(), alt: el.getAttribute('alt'), box: abs(r),
        src: (el.currentSrc || el.src || '').split('?')[0].slice(-60), loading: el.getAttribute('loading'),
        natural: el.naturalWidth ? [el.naturalWidth, el.naturalHeight] : null };
    }).filter((i) => i.box.w * i.box.h > 400);

    const headings = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(visible)
      .map((h) => ({ level: +h.tagName[1], text: h.innerText.trim().replace(/\s+/g, ' ').slice(0, 80), y: Math.round(h.getBoundingClientRect().top + sy) }));

    const sections = [...document.querySelectorAll('main > *, main section, .shopify-section')].filter(visible)
      .map((s) => ({ id: s.id, cls: String(s.className).slice(0, 80), box: abs(s.getBoundingClientRect()) }))
      .filter((s) => s.box.h > 40);

    const meta = {
      title: document.title, lang: document.documentElement.lang, dir: document.documentElement.dir || 'ltr',
      viewportMeta: (document.querySelector('meta[name=viewport]') || {}).content || null,
      docH: document.documentElement.scrollHeight, vw, vh,
      skipLink: !!document.querySelector('a[href="#MainContent"],a.skip-to-content-link,a[href^="#main"]'),
      h1Count: document.querySelectorAll('h1').length,
      autoplayVideos: document.querySelectorAll('video[autoplay]').length,
      carousels: document.querySelectorAll('[class*=slider],[class*=carousel],[class*=swiper],slideshow-component').length,
      reducedMotionCSS: [...document.styleSheets].some((ss) => { try { return [...ss.cssRules].some((r) => r.media && /prefers-reduced-motion/.test(r.media.mediaText)); } catch (e) { return false; } }),
    };
    return { meta, texts, interactive, images, headings, sections };
  });
}

if (require.main === module) (async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  for (const p of profiles) {
    const ctx = await browser.newContext(p.ctx);
    const page = await ctx.newPage();
    const failed = new Set();
    page.on('requestfailed', (r) => failed.add(new URL(r.url()).host));
    const t0 = Date.now();
    await page.goto(PAGE_URL, { waitUntil: 'domcontentloaded', timeout: 60000 });
    try { await page.waitForLoadState('load', { timeout: 30000 }); } catch (e) {}
    const loadMs = Date.now() - t0;
    await page.waitForTimeout(2500);
    // first viewport, as a visitor first sees it (before dismissing anything)
    await page.screenshot({ path: path.join(OUT, `${p.name}-fold-raw.png`) });
    // dismiss popups / cookie banners if present
    for (const sel of ['button[aria-label*="Close" i]', '.klaviyo-close-form', 'button:has-text("Accept")', '[class*=popup] [class*=close]']) {
      const el = await page.$(sel); if (el && await el.isVisible().catch(() => false)) { await el.click({ timeout: 2000 }).catch(() => {}); }
    }
    // scroll to trigger lazy loading
    const h = await page.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < h; y += 500) { await page.evaluate((yy) => window.scrollTo(0, yy), y); await page.waitForTimeout(250); }
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(2000);
    await page.screenshot({ path: path.join(OUT, `${p.name}-fold.png`) });
    await page.screenshot({ path: path.join(OUT, `${p.name}-full.png`), fullPage: true });
    const data = await collect(page);
    data.meta.loadMs = loadMs;
    data.meta.failedHosts = [...failed];
    fs.writeFileSync(path.join(OUT, `${p.name}.json`), JSON.stringify(data, null, 1));
    console.log(p.name, 'docH', data.meta.docH, 'texts', data.texts.length, 'interactive', data.interactive.length,
      'images', data.images.length, 'load', loadMs, 'failed', [...failed].join(','));
    await ctx.close();
  }
  await browser.close();
})();

module.exports = { collect };
