// Prüft livestream/ im Browser: node tools/test-livestream.js [Screenshot-Ordner]
const http = require('http'), fs = require('fs'), path = require('path'), { chromium, devices } = require('playwright');
const root = path.join(__dirname, '../livestream'), out = process.argv[2];
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webmanifest': 'application/manifest+json' };
const ok = (c, m) => { console.log(c ? 'ok  ' : 'FAIL', m); if (!c) process.exitCode = 1; };
(async () => {
  const srv = http.createServer((q, r) => {
    const f = path.join(root, q.url.split('?')[0].replace(/\/$/, '/index.html'));
    fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': types[path.extname(f)] || 'text/plain' }); r.end(d); });
  }).listen(0);
  const url = `http://localhost:${srv.address().port}/`;
  const b = await chromium.launch({ args: ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'] });
  await Promise.all(['iPhone SE', 'iPhone 14', 'Pixel 7'].map(async name => {
    const ctx = await b.newContext({ ...devices[name], permissions: ['camera'] }), p = await ctx.newPage(), errs = [];
    p.setDefaultTimeout(8000);
    p.on('pageerror', e => errs.push(e.message)); p.on('response', r => r.status() >= 400 && errs.push(r.url()));
    const shot = n => out && p.screenshot({ path: path.join(out, `${name.replace(/ /g, '')}-${n}.png`) });
    await p.goto(url); await shot('start');
    await p.fill('#name', 'Mika'); await p.fill('#topic', 'Fragerunde am Abend'); await p.tap('summary'); await p.fill('#own', 'Testkommentar');
    await p.tap('#start'); await p.waitForSelector('#live:not([hidden])');
    ok(await p.waitForFunction(() => document.querySelector('#cam').videoWidth > 0).then(() => 1), name + ': Kamerabild läuft');
    const seen = [];
    for (let i = 0; i < 20; i++) { seen.push(+(await p.textContent('#count')).replace(/\D/g, '')); await p.waitForTimeout(400); }
    ok(seen.every(n => n >= 2000 && n <= 3000) && new Set(seen).size > 3, `${name}: Zuschauer ${Math.min(...seen)}–${Math.max(...seen)}`);
    await p.fill('#msg', 'Hallo <b>alle</b>'); await p.tap('#say button'); await p.tap('#ask'); await p.tap('#hype'); await p.waitForTimeout(1500);
    ok((await p.textContent('#chat')).includes('Hallo <b>alle</b>'), name + ': eigene Nachricht im Chat');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth && [...document.querySelectorAll('#live button')].every(e => { const r = e.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight && e.scrollWidth <= e.clientWidth; }) && document.querySelector('#note').getBoundingClientRect().bottom <= document.querySelector('#chat').getBoundingClientRect().top + 1), name + ': Knöpfe sichtbar, nichts überdeckt');
    await shot('live');
    await p.tap('#flip'); await p.waitForTimeout(500);
    ok(await p.evaluate(() => !document.querySelector('#stage').classList.contains('mirror')), name + ': Kamera gedreht');
    await p.tap('#hide'); ok(!await p.isVisible('#end'), name + ': ausgeblendet'); await p.touchscreen.tap(200, 400);
    await p.tap('#end'); await shot('ende'); ok(await p.isVisible('#done'), name + ': Zusammenfassung');
    await p.evaluate(() => navigator.serviceWorker.ready); await p.waitForTimeout(300); await ctx.setOffline(true); await p.reload();
    ok(await p.inputValue('#name') === 'Mika', name + ': offline geladen, Eingaben gemerkt');
    ok(!errs.length, name + ': keine Fehler ' + errs.join(' '));
    await ctx.close();
  }));
  await b.close(); srv.close();
})().catch(e => { console.error(e.message); process.exit(1); });
