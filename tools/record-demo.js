const { chromium } = require('playwright');
(async () => {
  const [name, secs] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2,
    recordVideo: { dir: 'videos/' + name, size: { width: 1080, height: 1920 } } });
  const p = await ctx.newPage();
  await p.goto(`http://localhost:8080/${name}.html?demo=1`);
  await p.addStyleTag({ content: '.game-ui a{display:none!important}' });
  await p.waitForTimeout(Number(secs) * 1000);
  await ctx.close(); await b.close();
})();
