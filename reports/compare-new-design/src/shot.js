const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2000, height: 1200 } });
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
  const els = await p.$$('.slide'); const over = [];
  for (let i = 0; i < els.length; i++) {
    await els[i].screenshot({ path: `c${String(i + 1).padStart(2, '0')}.png` });
    over.push(await els[i].evaluate(s => { const f = s.querySelector('.foot').getBoundingClientRect(); let m = 0; for (const c of s.children) { if (c.classList.contains('foot')) continue; m = Math.max(m, c.getBoundingClientRect().bottom); } return Math.round(m - f.top); }));
  }
  console.log('slides', els.length, 'overlap', over.join(','), errs); await b.close();
})();
