// Exporta el brochure: un PNG por página y el PDF A4 completo.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'brochure.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
  for (const el of await p.$$('section.pagina')) {
    const id = await el.getAttribute('id');
    await el.screenshot({ path: path.join(__dirname, 'png', `integrio-verano-2027-${id}.png`) });
  }
  await p.emulateMedia({ media: 'print' });
  await p.pdf({ path: path.join(__dirname, 'pdf', 'Integrio-Verano-2027.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close(); console.log('ok');
})();
