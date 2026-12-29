// Exporta cada lámina del carrusel a 1080x1350. Uso: node carrusel.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  fs.mkdirSync('out/carrusel', { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 720, height: 900 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.resolve('carrusel.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  if (!(await p.evaluate(() => document.fonts.check('54px "Andes Rounded"')))) throw new Error('Andes no cargó');
  const s = await p.$$('.slide');
  for (let i = 0; i < s.length; i++) await s[i].screenshot({ path: `out/carrusel/integrio-cierre-2026-${i + 1}.png` });
  await b.close(); console.log('láminas', s.length);
})();
