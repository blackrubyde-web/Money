"use strict";
{
const $=i=>document.getElementById(i),FAR=['#8e1f3f','#c8325a','#f0642c','#ffb81c','#fff1c9'],farbe=h=>FAR[Math.min(4,Math.round(h/10))];
const TEILE=[['Sockel','Anthrazit',127,'4:40'],['Kassette','Anthrazit',118,'5:39'],['Platte YALLA','Rot',219,'8:38'],['Kurbelrad','Creme',24,'1:34'],['49 Stifte','4 Farben',156,'7:23'],['Extra: Platte ARCADE','Rot',209,'8:21'],['Extra: Platte OZEAN','Rot',221,'9:36']];
$('dt').innerHTML=TEILE.map(t=>`<tr><td>${t[0]}</td><td>${t[1]}</td><td class="n">${t[2]}</td><td class="n">${t[3]} h</td></tr>`).join('')+'<tr><th>Gerät mit einer Platte</th><td></td><th class="n">644</th><th class="n">27:54 h</th></tr>';
$('st').innerHTML=[['#d8372a','Rot oder Pink','ab 7,2 mm, Schicht 37',76],['#f0642c','Orange','ab 4,2 mm, Schicht 22',44],['#ffb81c','Gelb','ab 1,2 mm, Schicht 7',44],['#fff1c9','Creme','Start auf dem Bett',26]].map(z=>`<div style="background:${z[0]};flex:${z[3]}"><span>${z[1]}</span><span>${z[2]}</span></div>`).join('');
const ruhig=matchMedia('(prefers-reduced-motion:reduce)').matches;
let G,K,L,Z={platte:'YALLA',film:null,bild:0,h:40},undo=[],pr,mpr,phi=0,ziel=0,vel=0,laeuft=!ruhig,halt=0,letzt=0,zieh=null,ton=null,auf=0,aufZ=0,dreh=true,sz;
const kopie=f=>f.map(b=>b.slice()),gut=f=>Array.isArray(f)&&f.length===8&&f.every(b=>Array.isArray(b)&&b.length===49&&b.every(x=>Number.isFinite(x)&&x>=0&&x<=40));
const sichern=()=>{try{localStorage.setItem('reliefon',JSON.stringify(Z))}catch(e){}};
async function start(alt){
  let s=alt&&alt.Z;if(!s)try{s=JSON.parse(localStorage.getItem('reliefon'))}catch(e){}
  const r=await fetch('geraet.json');if(!r.ok)throw Error('geraet.json '+r.status);
  let n=0;const t=[],rd=r.body.getReader();for(;;){const{done,value}=await rd.read();if(done)break;t.push(value);n+=value.length;$('lade').textContent=`Gerät wird geladen … ${Math.round(n/1024)} KB`}
  G=JSON.parse(await new Blob(t).text());L=G.lay;K=Kern.make(L);
  if(s&&gut(s.film))Object.assign(Z,{platte:['YALLA','ARCADE','OZEAN','EIGEN'].includes(s.platte)?s.platte:'YALLA',film:s.film,bild:s.bild&7,h:[0,10,20,30,40].includes(s.h)?s.h:40});
  else Z.film=[...'SERVUS!♥'].map(c=>Kern.glyph(c));
  editor();szene();spielen(laeuft);auflegen(Z.platte);malen();$('lade').remove();requestAnimationFrame(lauf)}
/* ---------- 3D ---------- */
function szene(){
  const T=THREE,cv=$('c'),r=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true});r.setPixelRatio(Math.min(devicePixelRatio,2));r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.outputEncoding=T.sRGBEncoding;
  const s=new T.Scene(),k=new T.PerspectiveCamera(28,1,10,3000);k.up.set(0,0,1);
  s.add(new T.HemisphereLight(0xffffff,0xb08040,.62));const l=new T.DirectionalLight(0xffffff,.75);l.position.set(-230,150,330);l.target.position.set(0,20,20);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-190,right:190,top:190,bottom:-190,near:50,far:800});l.shadow.bias=-.0008;l.shadow.normalBias=.35;l.shadow.radius=2;s.add(l,l.target);
  const geo=a=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(a,3));g.computeVertexNormals();return g},m=(g,f,o)=>{const x=new T.Mesh(g,new T.MeshStandardMaterial(Object.assign({color:new T.Color(f).convertSRGBToLinear(),roughness:.62,metalness:0},o)));x.castShadow=x.receiveShadow=true;return x};
  const sockel=m(geo(Kern.mesh(G.geo.sockel)),'#33353d'),kass=m(geo(Kern.mesh(G.geo.kassette)),'#33353d'),ka=Kern.mesh(G.geo.kurbel);
  for(let i=0;i<ka.length;i+=3){ka[i]-=L.CX;ka[i+1]-=L.CY}
  const kur=m(geo(ka),'#fff1c9');kur.position.set(L.CX,L.CY,0);kur.name='kurbel';
  const platte=new T.Group();platte.position.z=L.Z_DISC;const ut=m(geo(Kern.mesh(G.geo.unterteil)),'#d8372a'),re=m(new T.BufferGeometry(),'#d8372a');platte.add(ut,re);
  const lagen=[[0,3.2,'#c2243f'],[3.2,3,'#f0642c'],[6.2,3,'#ffb81c'],[9.2,1.2,'#fff1c9']].map(([z,h,f])=>{const g=new T.BoxGeometry(L.HEAD,L.HEAD,h);g.translate(0,0,z+h/2);const x=new T.InstancedMesh(g,new T.MeshStandardMaterial({color:new T.Color(f).convertSRGBToLinear(),roughness:.6}),49);x.castShadow=x.receiveShadow=true;x.frustumCulled=false;s.add(x);return x});
  {const l=L.Z_H-L.Z0,g=new T.CylinderGeometry(L.STEM/2,L.STEM/2,l,14);g.rotateX(Math.PI/2);g.translate(0,0,-l/2);const x=new T.InstancedMesh(g,lagen[0].material,49);x.castShadow=x.receiveShadow=true;x.frustumCulled=false;s.add(x);lagen.push(x)}
  const boden=new T.Mesh(new T.PlaneGeometry(1600,1600),new T.ShadowMaterial({opacity:.22}));boden.receiveShadow=true;s.add(boden,sockel,kass,kur,platte);
  const o={az:-1.8,el:.84,d:535},ziel3=new T.Vector3(8,2,24),mat=new T.Matrix4(),ray=new T.Raycaster(),eb=new T.Plane(new T.Vector3(0,0,1),-20);
  const strahl=e=>{const b=cv.getBoundingClientRect();ray.setFromCamera({x:(e.clientX-b.left)/b.width*2-1,y:1-(e.clientY-b.top)/b.height*2},k);return ray.ray};
  const gr=()=>{const w=cv.clientWidth,h=cv.clientHeight;r.setSize(w,h,false);k.aspect=w/h;k.updateProjectionMatrix();dreh=true};new ResizeObserver(gr).observe(cv.parentElement);gr();
  const punkt=(e,x,y)=>{const p=new T.Vector3();return strahl(e).intersectPlane(eb,p)?Math.atan2(p.y-y,p.x-x):null};
  const finger=new Map();
  cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);finger.set(e.pointerId,[e.clientX,e.clientY]);cv.classList.add('zieh');
    if(finger.size===2){zieh={t:'zoom'};return}
    strahl(e);const p=new T.Vector3();let t='umrunden';const kp=ray.intersectObjects([kass,kur],false)[0],ok=!kp||kp.object===kur;
    if(kp&&kp.object===kur)t='kurbel';else if(ok&&ray.ray.intersectPlane(eb,p)&&Math.hypot(p.x,p.y)<125)t='platte';
    zieh={t,x:e.clientX,y:e.clientY,a:t==='platte'?punkt(e,0,0):t==='kurbel'?punkt(e,L.CX,L.CY):0};if(t!=='umrunden'){spielen(false);vel=0;zieh.zeit=performance.now()}});
  cv.addEventListener('pointermove',e=>{if(!zieh||!finger.has(e.pointerId))return;
    if(zieh.t==='zoom'){const v=[...finger.values()],d0=Math.hypot(v[0][0]-v[1][0],v[0][1]-v[1][1]);finger.set(e.pointerId,[e.clientX,e.clientY]);const w=[...finger.values()],d1=Math.hypot(w[0][0]-w[1][0],w[0][1]-w[1][1]);o.d=Math.min(1000,Math.max(260,o.d*d0/Math.max(d1,1)));dreh=true;return}
    if(zieh.t==='umrunden'){o.az-=(e.clientX-zieh.x)*.008;o.el=Math.min(1.5,Math.max(.12,o.el+(e.clientY-zieh.y)*.006));zieh.x=e.clientX;zieh.y=e.clientY;dreh=true;return}
    const a=zieh.t==='platte'?punkt(e,0,0):punkt(e,L.CX,L.CY);if(a===null)return;let d=(a-zieh.a)*180/Math.PI;d=((d+540)%360)-180;zieh.a=a;const dp=zieh.t==='platte'?-d:d/8,n=performance.now();phi+=dp;vel=.6*vel+.4*dp/Math.max(.004,(n-zieh.zeit)/1000);zieh.zeit=n;dreh=true});
  const los=e=>{finger.delete(e.pointerId);if(zieh&&zieh.t!=='umrunden'&&zieh.t!=='zoom'){if(performance.now()-zieh.zeit>90)vel=0;ziel=null}zieh=null;cv.classList.remove('zieh')};cv.addEventListener('pointerup',los);cv.addEventListener('pointercancel',los);
  cv.addEventListener('wheel',e=>{if(!e.ctrlKey&&document.activeElement!==cv)return;e.preventDefault();o.d=Math.min(1000,Math.max(260,o.d*Math.exp(e.deltaY*.001)));dreh=true},{passive:false});
  cv.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();weiter(e.key==='ArrowRight'?1:-1)}});
  sz={relief(p){re.geometry.dispose();re.geometry=geo(K.relief(p,360));dreh=true},
    zeichne(){const h=K.hoehen(mpr,phi),x=auf;platte.rotation.z=-phi*Math.PI/180;kur.rotation.z=phi*8*Math.PI/180;platte.position.z=L.Z_DISC+x*28;kur.position.z=x*28;kass.position.z=x*75;
      for(let i=0;i<49;i++){const c=L.cen[i],r2=((i/7|0)+i%7)/12;mat.makeTranslation(c[0],c[1],L.Z_H+h[i]*(1-x)+x*(100+r2*26));for(const g of lagen)g.setMatrixAt(i,mat)}for(const g of lagen)g.instanceMatrix.needsUpdate=true;
      const q=k.aspect<1.25?1.25/k.aspect:1,d=o.d*q*(1+x*.28);k.position.set(ziel3.x+d*Math.cos(o.el)*Math.cos(o.az),ziel3.y+d*Math.cos(o.el)*Math.sin(o.az),ziel3.z+x*42+d*Math.sin(o.el));k.lookAt(ziel3.x,ziel3.y,ziel3.z+x*42);r.render(s,k)}}}
/* ---------- Lauf ---------- */
function spielen(a){laeuft=a;$('spiel').textContent=a?'Pause':'Abspielen';halt=0;if(a)ziel=null}
function weiter(n){spielen(false);vel=0;ziel=((ziel??Math.round(phi/45)*45))+45*n}
function klick(){if(!ton)return;const t=ton.currentTime,o=ton.createOscillator(),g=ton.createGain();o.type='triangle';o.frequency.setValueAtTime(1500,t);o.frequency.exponentialRampToValueAtTime(260,t+.03);g.gain.setValueAtTime(.25,t);g.gain.exponentialRampToValueAtTime(.001,t+.05);o.connect(g).connect(ton.destination);o.start(t);o.stop(t+.06)}
let von=0,tt=0,bildAlt=-1;
function lauf(n){const dt=Math.min(.05,(n-letzt)/1000);letzt=n;const p0=phi;
  if(laeuft){if(Z.platte==='OZEAN')phi+=dt*26;else{if(ziel===null){ziel=Math.round(phi/45)*45+45;von=phi;tt=0;halt=.75}if(halt>0)halt-=dt;else{tt+=dt/.9;const u=Math.min(1,tt);phi=von+(ziel-von)*u*u*(3-2*u);if(u===1)ziel=null}}}
  else if(!zieh){if(Math.abs(vel)>25){phi+=vel*dt;vel*=Math.exp(-2.2*dt);ziel=null}else{vel=0;if(ziel===null)ziel=Math.round(phi/45)*45;const d=ziel-phi;phi=Math.abs(d)<.02?ziel:phi+d*(1-Math.exp(-9*dt))}}
  if(Math.abs(auf-aufZ)>.001){auf+=(aufZ-auf)*(ruhig?1:1-Math.exp(-5*dt));dreh=true}else auf=aufZ;
  const b=Math.round(phi/45);if(b!==bildAlt){if(bildAlt!==-1&&ton)klick();bildAlt=b;const q=((b%8)+8)%8;$('stand').textContent=Z.platte==='OZEAN'?'Endlose Welle.':`Bild ${q+1} von 8.`}
  if(phi!==p0||dreh){dreh=false;sz.zeichne()}
  requestAnimationFrame(lauf)}
function auflegen(p){Z.platte=p;const f=p==='OZEAN'?'OZEAN':p==='EIGEN'?Z.film:L.films[p];mpr=pr=K.profile(f);sz.relief(pr);for(const b of $('pl').children)b.setAttribute('aria-pressed',b.dataset.p===p);bildAlt=-1;dreh=true;sichern()}
/* ---------- Editor ---------- */
let spaet=0;
function neu(){sichern();Z.platte='EIGEN';clearTimeout(spaet);spaet=setTimeout(()=>auflegen('EIGEN'),60);malen()}
function zeige(){spielen(false);vel=0;let z=Math.round(phi/360)*360+Z.bild*45;if(z-phi>180)z-=360;if(z-phi<-180)z+=360;ziel=z}
function merke(){undo.push(kopie(Z.film));if(undo.length>60)undo.shift()}
function malen(){const e=K.hoehen(K.profile(Z.film),Z.bild*45);let n=0;[...$('g').children].forEach((c,i)=>{const h=Z.film[Z.bild][i];c.style.background=farbe(h);const x=Math.abs(e[i]-h*.2)>.6;n+=x;c.className=x?'x':'';c.ariaLabel=`Stift ${'ABCDEFG'[i/7|0]}${i%7+1}: ${(h*.2).toFixed(0)} mm`});
  [...$('b').children].forEach((c,i)=>{c.setAttribute('aria-pressed',i===Z.bild);[...c.firstChild.children].forEach((d,q)=>d.style.background=farbe(Z.film[i][q]))});
  $('hin').textContent=n?`${n===1?'Ein Stift mit Punkt erreicht':n+' Stifte mit Punkt erreichen'} hier mechanisch nicht ganz die gemalte Höhe.`:'Alle Stifte erreichen in diesem Bild ihre gemalte Höhe.';$('un').disabled=!undo.length;[...$('h').children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.h===Z.h))}
function editor(){
  $('pl').innerHTML=[['YALLA','YALLA'],['ARCADE','ARCADE'],['OZEAN','OZEAN'],['EIGEN','Deine Platte']].map(p=>`<button data-p="${p[0]}">${p[1]}</button>`).join('');$('pl').onclick=e=>{const p=e.target.dataset.p;if(p){auflegen(p);if(!ruhig)spielen(true)}};
  $('b').innerHTML=Z.film.map((_,i)=>`<button aria-label="Bild ${i+1}"><i>${'<i></i>'.repeat(49)}</i></button>`).join('');[...$('b').children].forEach((b,i)=>b.onclick=()=>{Z.bild=i;if(Z.platte!=='EIGEN')auflegen('EIGEN');zeige();malen();sichern()});
  $('h').innerHTML=[0,10,20,30,40].map(h=>`<button data-h="${h}"><i style="background:${farbe(h)}"></i>${h/5} mm</button>`).join('');$('h').onclick=e=>{const b=e.target.closest('button');if(b){Z.h=+b.dataset.h;malen();sichern()}};
  $('g').innerHTML='<button></button>'.repeat(49);let mal=false,wert=0;const setz=c=>{const i=[...$('g').children].indexOf(c);if(i>=0&&Z.film[Z.bild][i]!==wert){Z.film[Z.bild][i]=wert;neu()}};
  $('g').onpointerdown=e=>{const i=[...$('g').children].indexOf(e.target);if(i<0)return;e.preventDefault();merke();mal=true;wert=Z.film[Z.bild][i]===Z.h?0:Z.h;zeige();setz(e.target)};
  $('g').onpointermove=e=>{if(mal){const c=document.elementFromPoint(e.clientX,e.clientY);if(c&&c.parentElement===$('g'))setz(c)}};addEventListener('pointerup',()=>mal=false);addEventListener('pointercancel',()=>mal=false);
  $('g').onkeydown=e=>{const a=[...$('g').children],i=a.indexOf(e.target),d={ArrowRight:1,ArrowLeft:-1,ArrowDown:7,ArrowUp:-7}[e.key];if(d&&a[i+d]){e.preventDefault();a[i+d].focus()}else if(e.key===' '||e.key==='Enter'){e.preventDefault();merke();wert=Z.film[Z.bild][i]===Z.h?0:Z.h;zeige();setz(e.target)}};
  const tu=(i,f)=>$(i).onclick=()=>{merke();f();zeige();neu()};
  tu('kop',()=>Z.film[Z.bild]=Z.film[(Z.bild+7)%8].slice());tu('inv',()=>Z.film[Z.bild]=Z.film[Z.bild].map(h=>40-h));tu('leer',()=>Z.film[Z.bild].fill(0));tu('vy',()=>Z.film=kopie(L.films.YALLA));tu('va',()=>Z.film=kopie(L.films.ARCADE));
  $('un').onclick=()=>{if(undo.length){Z.film=undo.pop();neu()}};
  const wort=()=>{const w=[...$('wort').value.toUpperCase()].slice(0,8);if(!w.length)return;const un=w.filter(c=>!Kern.zeichen.includes(c));merke();Z.film=Array.from({length:8},(_,i)=>Kern.glyph(w[i]||' '));Z.bild=0;phi=Math.round(phi/360)*360;neu();if(ruhig)zeige();else spielen(true);$('mel').textContent=un.length?`Kein Muster für: ${[...new Set(un)].join(' ')}. Dort steht jetzt ein Fragezeichen.`:''};
  $('wgo').onclick=wort;$('wort').onkeydown=e=>{if(e.key==='Enter')wort()};
  $('spiel').onclick=()=>spielen(!laeuft);$('vor').onclick=()=>weiter(1);$('zur').onclick=()=>weiter(-1);
  $('ton').onclick=()=>{if(ton){ton.close();ton=null}else{ton=new(window.AudioContext||webkitAudioContext)();klick()}$('ton').setAttribute('aria-pressed',!!ton)};
  $('expl').onclick=()=>{aufZ=aufZ?0:1;$('expl').setAttribute('aria-pressed',!!aufZ)};
  const text=()=>JSON.stringify({format:'reliefon-film-1',bilder:Z.film});
  $('cp').onclick=async()=>{try{await navigator.clipboard.writeText(text());$('mel').textContent='Film ist in der Zwischenablage.'}catch(e){$('mel').textContent='Kopieren wurde vom Browser abgelehnt.'}};
  $('auf').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;try{const d=JSON.parse(await f.text());if(!gut(d.bilder))throw 0;merke();Z.film=kopie(d.bilder);neu();$('mel').textContent='Film geöffnet.'}catch(x){$('mel').textContent='Das ist keine Reliefon-Filmdatei.'}};
  (async()=>{const d=await window.claude?.use?.('downloads');if(!d)return;$('stl').hidden=$('js').hidden=false;
    const gib=async(filename,data)=>{try{await d.save({filename,data});$('mel').textContent=filename+' ist gespeichert.'}catch(e){$('mel').textContent='Nicht gespeichert: '+(e&&e.code||'abgelehnt')}};
    $('stl').onclick=()=>{$('mel').textContent='Platte wird berechnet …';setTimeout(()=>gib('reliefon-platte.stl',new Blob([plattenStl()],{type:'model/stl'})),30)};$('js').onclick=()=>gib('reliefon-film.json',text())})();
  window.claude?.hot?.snapshot?.(()=>({Z}))}
function plattenStl(){return K.stl([Kern.mesh(G.geo.unterteil),K.relief(K.profile(Z.film),720)])}
window.plattenStl=plattenStl;
const fehler=e=>{console.error(e);$('lade').textContent='Das 3D-Modell konnte nicht geladen werden. Bitte die Seite neu laden.'};
const los=d=>start(d||{}).catch(fehler);
window.claude?.hot?.ready?window.claude.hot.ready(los):los(window.claude?.hot?.data);
}
