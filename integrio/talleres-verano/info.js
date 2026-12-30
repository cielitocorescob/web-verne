// Exporta el post 4:5 y la historia 9:16 de los Talleres de verano. Uso: node info.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 3400 } });
  await p.goto('file://' + path.resolve('info.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  if (!(await p.evaluate(() => document.fonts.check('900 50px "Andes Rounded"')))) throw new Error('Andes no cargó');
  const [post, story] = await p.$$('.pieza');
  await post.screenshot({ path: 'png/integrio-talleres-verano-info-post.png' });
  await story.screenshot({ path: 'png/integrio-talleres-verano-info-historia.png' });
  await b.close(); console.log('ok');
})();
