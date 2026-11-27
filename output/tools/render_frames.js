const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + process.cwd() + '/hesitate-reel.html#render'); await p.waitForTimeout(1000);
  for (let i = 0; i < 1065; i++) { await p.evaluate(t => window.__seek(t), i/30); await p.screenshot({ path: `fr/f${String(i).padStart(4,'0')}.png` }); }
  await b.close();
})();
