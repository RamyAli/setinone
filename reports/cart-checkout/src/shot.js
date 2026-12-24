const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1200);
  const els = await p.$$('.screen'); const info = [];
  for (let i = 0; i < els.length; i++) {
    await els[i].screenshot({ path: `s${String(i + 1).padStart(2, '0')}.png` });
    info.push(await els[i].evaluate(e => { const r = e.getBoundingClientRect(); const over = [...e.querySelectorAll('*')].filter(c => { const q = c.getBoundingClientRect(); return q.width > 0 && (q.right > r.right + 1 || (e.style.height && q.bottom > r.bottom + 1)); }).length; return `${e.dataset.name} ${Math.round(r.width)}x${Math.round(r.height)} overflow:${over} scrollH:${e.scrollHeight}`; }));
  }
  console.log(info.join('\n')); await b.close();
})();
