// node in.js <html> <pdf> [so trang can chup, cach nhau dau phay]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, pdf, chup] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const loi = [];
  p.on('pageerror', e => loi.push(String(e)));
  p.on('requestfailed', r => loi.push('FAIL ' + r.url()));
  await p.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  // kiểm tra tràn: phần tử nào vượt khỏi slide
  const tran = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('section').forEach((s, i) => {
      const r = s.getBoundingClientRect();
      s.querySelectorAll('p,h1,h2,h3,li,td,th,div,table').forEach(e => {
        if (e.closest('svg')) return;
        const q = e.getBoundingClientRect();
        if (q.width === 0) return;
        if (q.bottom > r.bottom - 60 + 0.5 && !e.closest('.chan') && !e.classList.contains('vt') && !e.closest('.vt') && !e.classList.contains('man')) out.push((i + 1) + ' ' + s.id + ' day ' + Math.round(q.bottom - r.top) + ' ' + e.tagName + '.' + e.className + ' ' + (e.textContent || '').slice(0, 30));
        if (q.right > r.right + 0.5) out.push((i + 1) + ' ' + s.id + ' phai ' + Math.round(q.right - r.left) + ' ' + e.tagName + ' ' + (e.textContent || '').slice(0, 30));
      });
    });
    return out;
  });
  console.log('LOI', loi.length, loi.slice(0, 5).join(' | '));
  console.log('TRAN', tran.length); tran.slice(0, 40).forEach(t => console.log('  ' + t));
  await p.pdf({ path: pdf, width: '1920px', height: '1080px', printBackground: true });
  if (chup) for (const n of chup.split(',')) {
    const s = p.locator('section').nth(+n - 1);
    await s.screenshot({ path: pdf.replace(/\.pdf$/, '') + '-' + n + '.png' });
  }
  await b.close();
})();
