const { chromium, devices } = require('playwright');
const out = process.argv[2];
async function run(ctxOpts, tag, b) {
  const ctx = await b.newContext(ctxOpts);
  const p = await ctx.newPage();
  await p.route(/cdn\.shopify\.com\/s\/files\/.+?\/files\//, r => { const u = r.request().url().replace(/https:\/\/cdn\.shopify\.com\/s\/files\/[^/]+\/[^/]+\/[^/]+\/[^/]+\/files\//, 'https://setinone.ae/cdn/shop/files/'); r.continue({ url: u }).catch(() => r.continue()); });
  const go = async (u) => { for (let i = 0; i < 3; i++) { try { await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 }); return; } catch (e) { await p.waitForTimeout(2000); } } };
  await go('https://setinone.ae/cart'); await p.waitForTimeout(3500);
  await p.screenshot({ path: `${out}/${tag}-empty.png`, fullPage: true });
  const prods = await p.evaluate(async () => { const r = await fetch('/products.json?limit=30'); const j = await r.json(); return j.products.map(x => ({ h: x.handle, t: x.title, v: x.variants[0].id, price: x.variants[0].price, avail: x.variants[0].available, vendor: x.vendor })); });
  const pick = prods.filter(x => x.avail !== false).slice(0, 2);
  for (const x of pick) await p.evaluate(async (id) => { await fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ items: [{ id, quantity: 1 }] }) }); }, x.v);
  await go('https://setinone.ae/cart'); await p.waitForTimeout(4000);
  for (let y = 0; y < 6000; y += 600) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(250); }
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(800);
  await p.screenshot({ path: `${out}/${tag}-cart.png`, fullPage: true });
  await p.screenshot({ path: `${out}/${tag}-cart-fold.png` });
  const info = await p.evaluate(() => ({ h: document.documentElement.scrollHeight, title: document.title, text: document.querySelector('main')?.innerText.slice(0, 1500), btns: [...document.querySelectorAll('main button, main a.button, main input[type=submit]')].map(e => (e.innerText || e.value || e.getAttribute('aria-label') || '').trim()).filter(Boolean).slice(0, 30) }));
  await ctx.close();
  return { pick, info };
}
(async () => {
  const b = await chromium.launch();
  const d = await run({ viewport: { width: 1440, height: 900 } }, 'desktop', b);
  const m = await run({ ...devices['iPhone 13'] }, 'mobile', b);
  console.log(JSON.stringify({ d, m }, null, 1)); await b.close();
})();
