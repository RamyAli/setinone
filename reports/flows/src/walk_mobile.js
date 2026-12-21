// Mobile (iPhone 13) walk of setinone.ae: screenshots + observations per step
const { chromium, devices } = require('playwright');
const OUT = process.argv[2];
const log = (k, v) => console.log(k.padEnd(16), typeof v === 'string' ? v : JSON.stringify(v));

async function go(p, url) {
  for (let i = 0; i < 4; i++) {
    try { await p.goto(url, { waitUntil: 'load', timeout: 60000 }); await p.waitForTimeout(2500); return; }
    catch (e) { log('retry', url + ' ' + String(e).slice(0, 50)); await p.waitForTimeout(4000); }
  }
  throw new Error('failed ' + url);
}
async function newPage(b) {
  const ctx = await b.newContext({ ...devices['iPhone 13'] });
  await ctx.route(/^https:\/\/cdn\.shopify\.com\/s\/files\/.*\/files\/([^?]+)/, r => { const m = r.request().url().match(/\/files\/([^/?]+)(\?|$)/); r.continue({ url: 'https://setinone.ae/cdn/shop/files/' + m[1] }).catch(() => r.abort()); });
  return ctx.newPage();
}
const closeBanner = (p) => p.locator('button[aria-label="Close"]').filter({ visible: true }).first().click({ timeout: 4000 }).catch(() => {});

(async () => {
  const b = await chromium.launch();
  const step = process.argv[3] || 'all';

  if (step === 'all' || step === 'menu') {
    const p = await newPage(b);
    await go(p, 'https://setinone.ae/');
    await p.screenshot({ path: `${OUT}/m-01-home.png` });
    await closeBanner(p); await p.waitForTimeout(600);
    await p.click('button.site-header-menu-toggle', { timeout: 8000 });
    await p.waitForTimeout(1500);
    await p.screenshot({ path: `${OUT}/m-02-menu.png` });
    const l1 = await p.evaluate(() => [...document.querySelectorAll('.navmenu-depth-1 > li')].filter(li => li.getBoundingClientRect().left >= 0 && li.getBoundingClientRect().width > 50).map(li => li.innerText.trim().split('\n')[0]).slice(0, 20));
    log('menu L1', l1);
    // open first department (Furniture)
    const btn = p.locator('.navmenu-depth-1 > li button.navmenu-button').filter({ visible: true }).first();
    await btn.click({ timeout: 5000 }).catch(e => log('L1 open err', String(e).slice(0, 60)));
    await p.waitForTimeout(1200);
    await p.screenshot({ path: `${OUT}/m-03-menu-l2.png` });
    const l2 = await p.evaluate(() => [...document.querySelectorAll('.navmenu-depth-2 > li')].filter(li => { const r = li.getBoundingClientRect(); return r.left >= 0 && r.width > 50 && r.top < innerHeight && getComputedStyle(li).visibility !== 'hidden'; }).map(li => li.innerText.trim().split('\n')[0]).slice(0, 12));
    log('menu L2', l2);
    const btn2 = p.locator('.navmenu-depth-2 > li button.navmenu-button').filter({ visible: true }).first();
    await btn2.click({ timeout: 5000 }).catch(e => log('L2 open err', String(e).slice(0, 60)));
    await p.waitForTimeout(1200);
    await p.screenshot({ path: `${OUT}/m-04-menu-l3.png` });
    await p.context().close();
  }

  if (step === 'all' || step === 'search') {
    const p = await newPage(b);
    await go(p, 'https://setinone.ae/');
    await closeBanner(p); await p.waitForTimeout(600);
    const sf = p.locator('input[type=search], input[name=q]').filter({ visible: true }).first();
    await sf.click({ timeout: 5000 }).catch(e => log('search tap err', String(e).slice(0, 60)));
    await sf.fill('sofa').catch(() => {}); await p.waitForTimeout(2500);
    await p.screenshot({ path: `${OUT}/m-05-search-typing.png` });
    await p.keyboard.press('Enter'); await p.waitForTimeout(4000);
    log('search url', p.url());
    await p.screenshot({ path: `${OUT}/m-06-search-results.png` });
    await p.context().close();
  }

  if (step === 'all' || step === 'buy') {
    const p = await newPage(b);
    await go(p, 'https://setinone.ae/collections/sofas');
    await closeBanner(p); await p.waitForTimeout(600);
    await p.screenshot({ path: `${OUT}/m-07-collection.png` });
    const ctrls = await p.evaluate(() => [...document.querySelectorAll('button, summary, select, label')].filter(e => e.offsetParent && e.getBoundingClientRect().top < innerHeight * 1.5).map(e => (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 30)).filter(Boolean).slice(0, 25));
    log('collection ctrls', ctrls);
    const cols = await p.evaluate(() => { const cards = [...document.querySelectorAll('a[href*="/products/"] img')].filter(i => i.offsetParent).map(i => Math.round(i.getBoundingClientRect().left)); return [...new Set(cards)].slice(0, 6); });
    log('grid lefts', cols);
    const prod = await p.evaluate(() => { const a = [...document.querySelectorAll('a[href*="/products/"]')].find(a => a.offsetParent); return a && a.href; });
    await go(p, prod);
    await p.screenshot({ path: `${OUT}/m-08-product.png` });
    const atc = await p.evaluate(() => { const b = [...document.querySelectorAll('button')].find(b => /add to cart/i.test(b.innerText) && b.offsetParent); if (!b) return null; const r = b.getBoundingClientRect(); return { y: Math.round(r.top + scrollY), h: Math.round(r.height), vh: innerHeight }; });
    log('atc', atc);
    await p.evaluate(() => window.scrollTo(0, 1600)); await p.waitForTimeout(1200);
    await p.screenshot({ path: `${OUT}/m-09-product-scrolled.png` });
    const fixedBottom = await p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const cs = getComputedStyle(e); const r = e.getBoundingClientRect(); return (cs.position === 'fixed' || cs.position === 'sticky') && cs.visibility !== 'hidden' && r.bottom >= innerHeight - 4 && r.height > 30 && r.width > 200; }).map(e => (e.innerText || '').trim().slice(0, 40)));
    log('fixed bottom', fixedBottom);
    await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(600);
    const btn = p.locator('button:has-text("ADD TO CART")').filter({ visible: true }).first();
    await btn.scrollIntoViewIfNeeded().catch(() => {});
    await btn.click({ timeout: 8000 }).catch(e => log('atc err', String(e).slice(0, 60)));
    await p.waitForTimeout(3500);
    await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(500);
    await p.screenshot({ path: `${OUT}/m-10-added.png` });
    log('after add', p.url());
    await go(p, 'https://setinone.ae/cart');
    await p.screenshot({ path: `${OUT}/m-11-cart.png` });
    const coBtn = p.locator('button[name=checkout], input[name=checkout], button:has-text("CHECK OUT")').filter({ visible: true }).first();
    await coBtn.click({ timeout: 8000 }).catch(e => log('co err', String(e).slice(0, 60)));
    await p.waitForTimeout(7000);
    log('checkout url', p.url().split('?')[0]);
    await p.screenshot({ path: `${OUT}/m-12-checkout.png` });
    await p.evaluate(() => window.scrollTo(0, 900)); await p.waitForTimeout(800);
    await p.screenshot({ path: `${OUT}/m-13-checkout-payment.png` });
    await p.context().close();
  }
  await b.close();
})();
