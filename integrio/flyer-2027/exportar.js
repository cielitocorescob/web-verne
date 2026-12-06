// Exporta el flyer A5 a PDF (2 caras) y PNG de vista previa por cara.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 700, height: 900 }, deviceScaleFactor: 3 });
  await p.goto('file://' + path.join(__dirname, 'flyer.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(800);
  for (const id of ['cara-1', 'cara-2']) {
    await (await p.$('#' + id)).screenshot({ path: path.join(__dirname, `integrio-flyer-2027-${id}.png`) });
  }
  await p.addStyleTag({ content: 'html,body{background:none!important}.page{margin:0!important}' });
  await p.pdf({ path: path.join(__dirname, 'integrio-flyer-2027-A5.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close();
  console.log('ok');
})();
