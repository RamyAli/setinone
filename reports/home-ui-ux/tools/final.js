// One-session capture: stitched full page (cropping sticky top UI) + DOM metrics in the same layout
const { chromium, devices } = require('playwright');
const fs = require('fs');
const { collect } = require('./capture.js');
const OUT = process.argv[2];

(async () => {
  const b = await chromium.launch();
  for (const [name, ctxo] of [['desktop', { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }], ['mobile', { ...devices['iPhone 13'], deviceScaleFactor: 1 }]]) {
    const ctx = await b.newContext(ctxo);
    // Shopify store files are mirrored on the store domain; route CDN file requests there (CDN host not reachable from this sandbox)
    await ctx.route(/^https:\/\/cdn\.shopify\.com\/s\/files\/.*\/files\/([^?]+)/, async (route) => {
      const m = route.request().url().match(/\/files\/([^/?]+)(\?|$)/);
      try { await route.continue({ url: 'https://setinone.ae/cdn/shop/files/' + m[1] }); } catch (e) { await route.abort(); }
    });
    const p = await ctx.newPage();
    await p.goto('https://setinone.ae/', { waitUntil: 'load', timeout: 60000 }); await p.waitForTimeout(2500);
    await p.screenshot({ path: `${OUT}/${name}-fold.png` }); // first impression, untouched
    let h = await p.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < h; y += 400) { await p.evaluate(yy => window.scrollTo(0, yy), y); await p.waitForTimeout(250); }
    // freeze carousels/animations so layout and imagery stay put across frames
    await p.addStyleTag({ content: '*,*::before,*::after{animation-play-state:paused!important;transition:none!important;scroll-behavior:auto!important}' });
    await p.waitForTimeout(800);
    const toTop = async () => { for (let k = 0; k < 6; k++) { await p.evaluate(() => { window.scrollTo(0, 0); document.documentElement.scrollTop = 0; }); await p.waitForTimeout(500); if (await p.evaluate(() => scrollY) === 0) return; } };
    await toTop();
    h = await p.evaluate(() => document.documentElement.scrollHeight);
    const vh = await p.evaluate(() => innerHeight);
    // DOM metrics first, in this exact layout
    const data = await collect(p);
    // sticky top band height once scrolled (fixed/sticky elements touching the top edge)
    await p.evaluate(() => window.scrollTo(0, 600)); await p.waitForTimeout(800);
    const topBand = await p.evaluate(() => {
      let m = 0;
      for (const el of document.querySelectorAll('body *')) {
        const cs = getComputedStyle(el);
        if ((cs.position === 'fixed' || cs.position === 'sticky') && cs.visibility !== 'hidden' && cs.display !== 'none') {
          const r = el.getBoundingClientRect();
          if (r.top <= 2 && r.bottom > 0 && r.bottom < innerHeight * 0.4 && r.width > innerWidth * 0.5) m = Math.max(m, r.bottom);
        }
      }
      return Math.ceil(m);
    });
    // frames: first frame full; afterwards paste only below the sticky band
    const frames = [];
    await toTop();
    frames.push({ file: `${OUT}/${name}-f0.png`, y: 0, from: 0 });
    await p.screenshot({ path: frames[0].file });
    let covered = vh; let i = 1;
    while (covered < h) {
      const target = Math.min(covered - topBand, h - vh);
      await p.evaluate(v => window.scrollTo(0, v), target); await p.waitForTimeout(700);
      const actual = await p.evaluate(() => scrollY);
      const file = `${OUT}/${name}-f${i}.png`;
      await p.screenshot({ path: file });
      const from = Math.max(topBand, covered - actual); // viewport row to start pasting from
      frames.push({ file, y: actual, from });
      const prevCovered = covered; covered = actual + vh; i++;
      const live = await p.evaluate(() => document.documentElement.scrollHeight);
      if (covered <= prevCovered || actual + vh >= live || i > 40) break;
    }
    const h2 = await p.evaluate(() => document.documentElement.scrollHeight);
    data.meta.topBand = topBand; data.meta.hAtFrames = h; data.meta.hAfter = h2;
    fs.writeFileSync(`${OUT}/${name}.json`, JSON.stringify(data, null, 1));
    fs.writeFileSync(`${OUT}/${name}-frames.json`, JSON.stringify({ h, vh, topBand, frames }));
    console.log(name, 'h', h, 'h2', h2, 'docH(collect)', data.meta.docH, 'band', topBand, 'frames', frames.length);
    await ctx.close();
  }
  await b.close();
})();
