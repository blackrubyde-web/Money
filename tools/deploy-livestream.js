// Lädt livestream/ zum Cloudflare-Pages-Projekt "glimm-live" hoch: node tools/deploy-livestream.js
// Die Dateien stecken in einem _worker.js, weil der separate Asset-Upload von Pages einen eigenen
// Kurzzeit-Token im Authorization-Header braucht, den ein auth-injizierender Proxy überschreibt.
// Auth: CF_API_TOKEN oder ein solcher Proxy.
const fs = require('fs'), os = require('os'), path = require('path'), { execFileSync } = require('child_process');
const account = process.env.CF_ACCOUNT_ID || 'cb9e816b97cf31744aa916faaf2f7614';
const dir = path.join(__dirname, '../livestream');
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.webmanifest': 'application/manifest+json' };
const files = {};
for (const f of fs.readdirSync(dir)) files[f === 'index.html' ? '/' : '/' + f] = [types[path.extname(f)] || 'application/octet-stream', fs.readFileSync(path.join(dir, f), 'base64')];
const worker = `const files = ${JSON.stringify(files)};
export default {
  fetch(req) {
    const { pathname, origin } = new URL(req.url);
    if (pathname === '/index.html') return Response.redirect(origin + '/', 301);
    const f = Object.hasOwn(files, pathname) && files[pathname];
    if (!f) return new Response('Nicht gefunden', { status: 404 });
    return new Response(Uint8Array.from(atob(f[1]), c => c.charCodeAt(0)), { headers: { 'content-type': f[0], 'cache-control': 'no-cache', 'x-content-type-options': 'nosniff' } });
  }
};`;
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'glimm-'));
fs.writeFileSync(path.join(tmp, '_worker.js'), worker);
const auth = process.env.CF_API_TOKEN ? ['-H', 'Authorization: Bearer ' + process.env.CF_API_TOKEN] : [];
const res = JSON.parse(execFileSync('curl', ['-sS', '-m', '60', ...auth, '-X', 'POST',
  `https://api.cloudflare.com/client/v4/accounts/${account}/pages/projects/glimm-live/deployments`,
  '--form-string', 'manifest={}', '--form-string', 'branch=main', '-F', `_worker.js=@${tmp}/_worker.js;type=application/javascript+module`]));
fs.rmSync(tmp, { recursive: true });
if (!res.success) { console.error(res.errors); process.exit(1); }
console.log(res.result.url, '→ https://glimm-live.pages.dev');
