{
const $ = id => document.getElementById(id);
const pick = a => a[Math.random() * a.length | 0];
const rand = (a, b) => a + Math.random() * (b - a);
const fmt = n => Math.round(n).toLocaleString('de-DE');
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const FIELDS = { name: '', topic: '', min: '2000', max: '3000', speed: '1', source: 'user', own: '' };
const COLORS = ['#d6f24a', '#ff9d7a', '#8fe3d0', '#ffd66b', '#f3b6e0', '#a9cbff'];
const cam = $('cam'), still = $('still'), live = $('live');

let stream = null, facing = 'user', fileUrl = null, lock = null, run = null;

/* Einstellungen merken */
let saved = {};
try { saved = JSON.parse(localStorage.getItem('glimm') || '{}'); } catch {}
for (const k in FIELDS) $(k).value = saved[k] ?? FIELDS[k];
const save = () => {
  try { localStorage.setItem('glimm', JSON.stringify(Object.fromEntries(Object.keys(FIELDS).map(k => [k, $(k).value])))); } catch {}
};
$('form').addEventListener('input', save);
const syncSource = () => { $('file').hidden = $('source').value !== 'file'; };
$('source').addEventListener('change', syncSource);
syncSource();

const show = view => {
  document.body.dataset.view = view;
  for (const v of ['setup', 'live', 'done']) $(v).hidden = v !== view;
  scrollTo(0, 0);
};

/* Bildquelle */
const stopCam = () => { stream?.getTracks().forEach(t => t.stop()); stream = null; cam.srcObject = null; };
async function openCam(mode) {
  if (!navigator.mediaDevices?.getUserMedia) throw new Error('Die Kamera geht nur über https. Öffne die App über ihre https-Adresse oder wähle ein eigenes Video.');
  stopCam();
  try {
    stream = await navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: mode, width: { ideal: 1920 }, height: { ideal: 1080 } } });
  } catch (e) {
    throw new Error(e.name === 'NotAllowedError'
      ? 'Die Kamera ist nicht freigegeben. Erlaube sie in den Browser-Einstellungen oder wähle ein eigenes Video.'
      : 'Es wurde keine freie Kamera gefunden. Schließe andere Kamera-Apps oder wähle ein eigenes Video.');
  }
  facing = mode;
  cam.hidden = false; still.hidden = true;
  cam.srcObject = stream;
  $('stage').classList.toggle('mirror', mode === 'user');
  await cam.play().catch(() => {});
}
async function openFile() {
  const f = $('file').files[0];
  if (!f) throw new Error('Wähle zuerst ein Video oder Foto aus.');
  stopCam();
  if (fileUrl) URL.revokeObjectURL(fileUrl);
  fileUrl = URL.createObjectURL(f);
  $('stage').classList.remove('mirror');
  const video = f.type.startsWith('video');
  cam.hidden = !video; still.hidden = video;
  if (video) { cam.src = fileUrl; cam.loop = true; await cam.play().catch(() => {}); } else still.src = fileUrl;
}
const stayAwake = async () => { try { lock = await navigator.wakeLock?.request('screen'); } catch {} };

/* Chat */
const person = () => pick(CROWD.first) + pick(CROWD.tail);
function post(name, text, cls = '') {
  const li = document.createElement('li'), b = document.createElement('b');
  li.className = cls;
  b.textContent = name;
  b.style.setProperty('--c', pick(COLORS));
  li.append(b, text);
  $('chat').append(li);
  while ($('chat').children.length > 30) $('chat').firstChild.remove();
}
let recent = [];
function freshLine() {
  const pool = run.own.length && Math.random() < .35 ? run.own : CROWD.chat;
  let t = pick(pool);
  for (let i = 0; i < 6 && recent.includes(t); i++) t = pick(pool);
  recent = [...recent, t].slice(-14);
  return t;
}
const crowdSay = t => { run.comments++; post(person(), t); };
const later = (fn, ms) => { const r = run; setTimeout(() => { if (run === r && r) fn(); }, ms); };
function chatLoop() {
  if (Math.random() < .16) post(person(), 'ist dabei', 'sys'); else crowdSay(freshLine());
  later(chatLoop, rand(350, 1900) / run.speed);
}

/* Zuschauerzahl: Zufallslauf, der die eingestellten Grenzen nie verlässt */
function countLoop() {
  const { min, max } = run, span = max - min;
  if (Math.random() < .08) run.goal = rand(min, max);
  run.now += (run.goal - run.now) * .06 + rand(-1, 1) * span * .008;
  run.now = Math.min(max, Math.max(min, run.now));
  run.peak = Math.max(run.peak, Math.round(run.now));
  run.hist = [...run.hist, run.now].slice(-40);
  $('count').textContent = fmt(run.now);
  const step = 100 / 39, off = 40 - run.hist.length;
  $('wave').firstElementChild.setAttribute('d', run.hist.map((v, i) =>
    `${i ? 'L' : 'M'}${((i + off) * step).toFixed(1)} ${(22 - (span ? (v - min) / span : .5) * 20).toFixed(1)}`).join(''));
  later(countLoop, rand(700, 1500));
}
const clock = () => {
  const s = (Date.now() - run.t0) / 1000 | 0, p = n => String(n).padStart(2, '0');
  return (s >= 3600 ? (s / 3600 | 0) + ':' : '') + p((s / 60 | 0) % 60) + ':' + p(s % 60);
};
function clockLoop() { $('clock').textContent = clock(); later(clockLoop, 500); }

/* Funken: vierzackige Sterne, die von der rechten Kante aufsteigen */
const fx = $('fx'), g = fx.getContext('2d');
let sparks = [], raf = 0, last = 0;
function sizeFx() {
  const d = Math.min(devicePixelRatio || 1, 2);
  fx.width = innerWidth * d; fx.height = innerHeight * d;
  g.setTransform(d, 0, 0, d, 0, 0);
}
addEventListener('resize', sizeFx);
function burst(n) {
  if (!run) return;
  run.sparks += n;
  if (calm) return;
  for (let i = 0; i < n && sparks.length < 160; i++) sparks.push({
    x: innerWidth - rand(24, 90), y: innerHeight * rand(.66, .8), vx: rand(-26, 14), vy: rand(-250, -130),
    r: rand(7, 17), a: rand(0, 3), s: rand(-3, 3), life: 0, max: rand(1.6, 3), c: pick(COLORS)
  });
  if (!raf) { last = performance.now(); raf = requestAnimationFrame(draw); }
}
function draw(t) {
  const dt = Math.min(.05, (t - last) / 1000); last = t;
  g.clearRect(0, 0, innerWidth, innerHeight);
  sparks = sparks.filter(p => (p.life += dt) < p.max);
  for (const p of sparks) {
    p.x += p.vx * dt; p.y += p.vy * dt; p.a += p.s * dt;
    g.save();
    g.translate(p.x, p.y); g.rotate(p.a);
    g.globalAlpha = Math.min(1, (p.max - p.life) * 1.6);
    g.fillStyle = p.c;
    g.beginPath();
    for (let i = 0; i < 8; i++) {
      const r = i % 2 ? p.r * .34 : p.r, a = i * Math.PI / 4;
      g.lineTo(Math.cos(a) * r, Math.sin(a) * r);
    }
    g.fill(); g.restore();
  }
  raf = sparks.length ? requestAnimationFrame(draw) : 0;
}
function sparkLoop() { burst(1 + (Math.random() * 3 | 0)); later(sparkLoop, rand(250, 1400) / run.speed); }

/* Ablauf */
$('form').addEventListener('submit', async e => {
  e.preventDefault();
  const err = $('error'), btn = $('start');
  err.textContent = '';
  let min = Math.max(1, +$('min').value || 2000), max = Math.max(1, +$('max').value || 3000);
  if (min > max) [min, max] = [max, min];
  btn.disabled = true;
  try {
    const src = $('source').value;
    if (src === 'file') await openFile(); else { cam.removeAttribute('src'); await openCam(src); }
  } catch (x) { err.textContent = x.message; return; } finally { btn.disabled = false; }
  save();
  const now = rand(min, max);
  run = { min, max, now, goal: rand(min, max), peak: 0, hist: [], t0: Date.now(), comments: 0, sparks: 0,
    speed: +$('speed').value, own: $('own').value.split('\n').map(s => s.trim()).filter(Boolean) };
  $('who').textContent = $('name').value.trim() || 'Du';
  $('what').textContent = $('topic').value.trim();
  $('flip').hidden = $('source').value === 'file';
  $('chat').replaceChildren(); sparks = []; recent = [];
  live.classList.remove('bare'); $('note').classList.remove('on');
  show('live'); sizeFx(); stayAwake();
  countLoop(); clockLoop(); chatLoop(); sparkLoop();
});
$('end').addEventListener('click', () => {
  $('peak').textContent = fmt(run.peak); $('dur').textContent = clock();
  $('ncom').textContent = fmt(run.comments); $('nfx').textContent = fmt(run.sparks);
  run = null; stopCam(); cam.pause(); lock?.release().catch(() => {}); lock = null;
  show('done');
});
$('again').addEventListener('click', () => show('setup'));

$('say').addEventListener('submit', e => {
  e.preventDefault();
  const t = $('msg').value.trim();
  if (!t) return;
  $('msg').value = '';
  post($('who').textContent, t, 'me');
  const answers = CROWD.reply.find(([re]) => re.test(t))[1];
  for (let i = 0; i < 4; i++) later(() => crowdSay(pick(answers)), rand(900, 4500));
});
let flipping = false;
$('flip').addEventListener('click', async () => {
  if (flipping) return;
  flipping = true;
  const old = facing;
  try { await openCam(old === 'user' ? 'environment' : 'user'); }
  catch { await openCam(old).catch(x => note(x.message)); }
  if (!run) stopCam();
  flipping = false;
});
$('hype').addEventListener('click', () => {
  run.goal = run.max;
  for (let i = 0; i < 14; i++) later(() => { burst(6); if (i % 2) crowdSay(pick(CROWD.cheer)); }, i * 180);
});
let noteTimer = 0;
function note(t) {
  $('note').textContent = t; $('note').classList.add('on');
  clearTimeout(noteTimer); noteTimer = setTimeout(() => $('note').classList.remove('on'), 9000);
}
$('ask').addEventListener('click', () => note(`${person()} fragt: ${pick(CROWD.ask)}`));
$('hide').addEventListener('click', e => { e.stopPropagation(); live.classList.add('bare'); });
live.addEventListener('click', e => {
  if (live.classList.contains('bare')) live.classList.remove('bare');
  else if (!e.target.closest('button,input,form')) burst(5);
});

/* iOS beendet die Kamera im Hintergrund, deshalb beim Zurückkommen neu öffnen */
document.addEventListener('visibilitychange', () => {
  if (document.hidden || !run) return;
  stayAwake();
  if (stream && stream.getVideoTracks()[0]?.readyState === 'ended') openCam(facing).catch(x => note(x.message));
  else cam.play().catch(() => {});
});
/* Eingabefeld über der iOS-Tastatur halten */
const vv = window.visualViewport;
vv?.addEventListener('resize', () => {
  document.documentElement.style.setProperty('--kb', Math.max(0, innerHeight - vv.height - vv.offsetTop) + 'px');
});

const installed = navigator.standalone || matchMedia('(display-mode:standalone)').matches;
$('install').textContent = installed ? '' : /iP(hone|ad|od)/.test(navigator.userAgent)
  ? 'Als App installieren: in Safari auf Teilen tippen, dann „Zum Home-Bildschirm“.'
  : 'Als App installieren: im Browser-Menü „App installieren“ oder „Zum Startbildschirm hinzufügen“ wählen.';
if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
}
