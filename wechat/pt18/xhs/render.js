// 用法：node render.js <cards.html> <输出目录>
// 每张卡自动调节图片高度(--fh)与字号(--fs)，让内容刚好铺满版面、不溢出
const { chromium } = require('playwright');
(async () => {
  const [html, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: 1 });
  await p.goto('file://' + html); await p.waitForTimeout(1500);
  const report = await p.evaluate(() => {
    const res = [];
    document.querySelectorAll('section.card').forEach((c, i) => {
      if (c.classList.contains('cover')) { res.push(`card${i + 1}: cover`); return; }
      const m = c.querySelector('main');
      // 内容自然高度（main 内各子元素之和）是否放得下
      const need = () => { let s = 0; const kids = [...m.children]; kids.forEach(k => s += k.getBoundingClientRect().height); return s + 16 * (kids.length - 1) + 40; };
      const fits = () => need() <= m.clientHeight;
      const set = (k, v) => c.style.setProperty(k, v);
      let lo = 120, hi = 1400;
      for (let t = 0; t < 18; t++) { const mid = (lo + hi) / 2; set('--fh', mid + 'px'); if (fits()) lo = mid; else hi = mid; }
      set('--fh', lo + 'px');
      let flo = 0.86, fhi = 1.22; set('--fs', 1);
      if (!fits()) { fhi = 1; } else { flo = 1; }
      for (let t = 0; t < 14; t++) { const mid = (flo + fhi) / 2; set('--fs', mid); if (fits()) flo = mid; else fhi = mid; }
      set('--fs', flo);
      res.push(`card${i + 1}: fh=${Math.round(lo)} fs=${flo.toFixed(2)} spare=${Math.round(m.clientHeight - need())}${fits() ? '' : ' ⚠溢出'}`);
    });
    return res;
  });
  console.log(report.join('\n'));
  const cards = await p.$$('section.card');
  for (let i = 0; i < cards.length; i++)
    await cards[i].screenshot({ path: `${out}/card${String(i + 1).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 93 });
  console.log('ok', cards.length); await b.close();
})();
