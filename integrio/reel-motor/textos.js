// Capas de texto para los reels a 1080x1920: un PNG transparente por texto (solo letras)
// y un degradado inferior aparte, para animarlos por separado.
// Uso: node textos.js CARPETA_REEL   (lee CARPETA/textos/*.txt, escribe CARPETA/out/capas/)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const dir = path.resolve(process.argv[2]); const out = path.join(dir, 'out/capas');
fs.mkdirSync(out, { recursive: true });
const font = path.resolve(__dirname, '../fonts-marca/AndesRounded-Black.otf');
const pagina = (cuerpo) => `<html><head><style>
  @font-face{font-family:A;src:url(file://${font})}
  html,body{margin:0;width:720px;height:1280px;background:transparent}
  .g{position:absolute;left:0;right:0;bottom:0;height:620px;background:linear-gradient(180deg,rgba(40,28,20,0) 0%,rgba(40,28,20,.16) 45%,rgba(40,28,20,.42) 100%)}
  .t{position:absolute;left:40px;right:40px;bottom:250px;text-align:center;font-family:A;color:#fff;font-size:54px;line-height:1.12;
     text-shadow:0 2px 16px rgba(0,0,0,.32),0 1px 3px rgba(0,0,0,.25)}
</style></head><body>${cuerpo}</body></html>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 720, height: 1280 }, deviceScaleFactor: 1.5 });
  const tmp = path.join(out, '_t.html');
  const shot = async (html, file) => {
    fs.writeFileSync(tmp, html); await p.goto('file://' + tmp);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    if (html.includes('class="t"') && !(await p.evaluate(() => document.fonts.check('54px A')))) throw new Error('Andes Rounded no cargó');
    await p.screenshot({ path: path.join(out, file), omitBackground: true });
  };
  await shot(pagina('<div class="g"></div>'), 'degradado.png');
  for (const f of fs.readdirSync(path.join(dir, 'textos')).sort()) {
    const t = fs.readFileSync(path.join(dir, 'textos', f), 'utf8').trim().replace(/\n/g, '<br>');
    if (t) await shot(pagina(`<div class="t">${t}</div>`), f.replace('.txt', '.png'));
  }
  fs.unlinkSync(tmp); await b.close(); console.log('textos ok');
})();
