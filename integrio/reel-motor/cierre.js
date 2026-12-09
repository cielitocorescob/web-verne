// Graba la tarjeta de cierre cuadro a cuadro: los elementos con clase .a entran
// uno tras otro (fundido y subida suave). Uso: node cierre.js cierre.html CARPETA_SALIDA SEGUNDOS
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [html, out, seg] = [path.resolve(process.argv[2]), path.resolve(process.argv[3]), parseFloat(process.argv[4] || '3.5')];
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 720, height: 1280 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.evaluate(() => {
    document.querySelectorAll('.a').forEach((el, i) => el.animate(
      [{ opacity: 0, transform: 'translateY(22px)' }, { opacity: 1, transform: 'translateY(0)' }],
      { duration: 900, delay: 150 + i * 160, fill: 'both', easing: 'cubic-bezier(.22,.61,.36,1)' }));
    document.getAnimations().forEach(a => a.pause());
  });
  const n = Math.round(seg * 30);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => a.currentTime = t), i * 1000 / 30);
    await p.screenshot({ path: path.join(out, `c${String(i).padStart(4, '0')}.png`) });
  }
  await b.close(); console.log('cierre ok', n);
})();
