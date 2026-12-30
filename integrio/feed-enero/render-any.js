// Exporta cada pieza del feed de enero por su id. Uso: node render.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 2000 } });
  await p.goto('file://' + path.resolve(process.argv[2] || 'feed.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
  if (!(await p.evaluate(() => document.fonts.check('900 50px "Andes Rounded"')))) throw new Error('Andes no cargó');
  for (const s of await p.$$('section')) {
    const id = await s.getAttribute('id');
    await s.scrollIntoViewIfNeeded();
    await s.screenshot({ path: 'out/' + id + '.png' });
  }
  await b.close(); console.log('ok');
})();
