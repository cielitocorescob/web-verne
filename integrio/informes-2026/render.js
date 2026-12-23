// Pasa html/<id>-<formato>.html a PNG por página y a PDF A4. Uso: node render.js renzo-A renzo-B
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const n of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.join(__dirname, 'html', n + '.html'));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    fs.mkdirSync(path.join(__dirname, 'png', n), { recursive: true });
    for (const el of await p.$$('section.pg')) await el.screenshot({ path: path.join(__dirname, 'png', n, (await el.getAttribute('id')) + '.png') });
    await p.emulateMedia({ media: 'print' });
    await p.pdf({ path: path.join(__dirname, 'pdf', `Integrio-informe-${n}.pdf`), preferCSSPageSize: true, printBackground: true });
    await p.close(); console.log('ok', n);
  }
  await b.close();
})();
