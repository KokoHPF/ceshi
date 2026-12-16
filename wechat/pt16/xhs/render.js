// 用法：node render.js <cards.html> <输出目录>  → card01.jpg …
const { chromium } = require('playwright');
(async () => {
  const [html, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: 1 });
  await p.goto('file://' + html); await p.waitForTimeout(1500);
  const cards = await p.$$('section.card');
  for (let i = 0; i < cards.length; i++) {
    await cards[i].screenshot({ path: `${out}/card${String(i + 1).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 93 });
    const over = await cards[i].evaluate(el => { const f = el.querySelector('footer,.cv-foot'); return f ? Math.round(f.getBoundingClientRect().bottom - el.getBoundingClientRect().bottom) : 0; });
    if (over > 2) console.log(`⚠ card${i + 1} 内容溢出 ${over}px`);
  }
  console.log('ok', cards.length); await b.close();
})();
