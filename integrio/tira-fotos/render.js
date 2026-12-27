// Exporta la tira: PNG con ventanas transparentes (para la cabina de fotos) y una vista de muestra.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [esc, nom] of [[1, 'integrio-tira-clausura-591x1772'], [2, 'integrio-tira-clausura-1182x3544']]) {
    const p = await b.newPage({ viewport: { width: 591, height: 1772 }, deviceScaleFactor: esc });
    await p.goto('file://' + path.join(__dirname, 'tira.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.locator('#tira').screenshot({ path: path.join(__dirname, 'png', nom + '.png'), omitBackground: true });
    if (esc === 1) {
      const fotos = ['grupo-hojas', 'nina-arena', 'bebe-arroz'];
      await p.evaluate(f => document.querySelectorAll('.ventana').forEach((v, i) => v.style.backgroundImage = `url(../talleres-verano/fotos/${f[i]}.jpg)`), fotos);
      await p.waitForTimeout(400);
      await p.locator('#tira').screenshot({ path: path.join(__dirname, 'png', 'muestra-con-fotos.png') });
    }
    await p.close();
  }
  await b.close(); console.log('ok');
})();
