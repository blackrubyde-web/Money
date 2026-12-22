"use strict";
/* RELIEFON-Kern: gleiche Mathematik wie im STEP-Generator (films.py / relief.py). Laeuft im Browser und in Node. */
const Kern=(()=>{
  const rad=d=>d*Math.PI/180, mod=(a,n)=>((a%n)+n)%n;
  function make(L){
    const STEP=360/L.NF, n=49;
    const al=L.pos.map(p=>Math.atan2(p[1],p[0])*180/Math.PI), rt=L.trk.map(t=>L.R0+L.TP*(t+.5));
    const v=1/(1-L.BLEND), b=L.BLEND;
    const sm=u=>u<=0?0:u>=1?1:u<b?v*u*u/(2*b):u>1-b?1-v*(1-u)*(1-u)/(2*b):v*(u-b/2);
    // Ein Film: 8 Bilder x 49 Hoehen in 0,2-mm-Stufen (0..40)
    function profil(film,k){
      const H=film.map(f=>f[k]*.2), dm=L.SLOPE*rt[k]*rad(STEP-.5)*(1-b);
      for(let q=0;q<200;q++){let c=false;
        for(let i=0;i<L.NF;i++){const j=(i+1)%L.NF,d=H[j]-H[i];if(Math.abs(d)>dm+1e-6){const e=(Math.abs(d)-dm)/2*Math.sign(d);H[i]+=e;H[j]-=e;c=true}}
        if(!c)break}
      const w=H.map((h,i)=>{const d=Math.abs(H[(i+1)%L.NF]-h);return d>1e-9?Math.min(STEP-.5,Math.max(L.WMIN,d/(1-b)/L.SLOPE/rt[k]*180/Math.PI)):0});
      return t=>{const u=mod(t-al[k],360)/STEP,i=Math.floor(u)%L.NF,f=(u-Math.floor(u)-.5)*STEP;return w[i]?H[i]+(H[(i+1)%L.NF]-H[i])*sm(f/w[i]+.5):H[i]}
    }
    function welle(k){const i=Math.floor(k/7),j=k%7,d=Math.hypot(i-3,j-3),a=Math.min(3.9,L.SLOPE*rt[k]/3);
      return t=>L.LIFT/2+a*Math.cos(3*rad(t)-(3*rad(al[k])+d*1.25))}
    const profile=film=>Array.from({length:n},(_,k)=>film==='OZEAN'?welle(k):profil(film,k));
    const hoehen=(pr,phi)=>pr.map((f,k)=>f(al[k]+phi));
    // Reliefkoerper als geschlossenes Dreiecksnetz (ueberlappt 0,2 mm mit dem Unterteil)
    function relief(pr,steps,zb=2){
      const R=[L.BORE],rings=[()=>L.HUB_H];for(let i=0;i<=L.N;i++)R.push(L.R0+L.TP*i);R.push(L.R_RIM);
      for(let i=0;i<L.N;i++){const k=L.trk.indexOf(i);rings.push(k<0?()=>0:pr[k])}rings.push(()=>L.RIM_H);
      const m=rings.length,h=rings.map(f=>{const a=new Float64Array(steps);for(let i=0;i<steps;i++)a[i]=L.FLOOR+f(i*360/steps);return a});
      const c=new Float64Array(steps),s=new Float64Array(steps);for(let i=0;i<steps;i++){c[i]=Math.cos(rad(i*360/steps));s[i]=Math.sin(rad(i*360/steps))}
      const out=new Float32Array((m*2+(m+1)*2+2)*steps*9);let o=0;
      const P=(r,i,z)=>{out[o++]=r*c[i];out[o++]=r*s[i];out[o++]=z};
      const eq=(x,y)=>Math.abs(x-y)<1e-9;
      const quad=(r1,i1,z1,r2,i2,z2,r3,i3,z3,r4,i4,z4)=>{P(r1,i1,z1);P(r2,i2,z2);P(r3,i3,z3);P(r1,i1,z1);P(r3,i3,z3);P(r4,i4,z4)};
      for(let i=0;i<steps;i++){const j=(i+1)%steps;
        for(let q=0;q<m;q++)quad(R[q],i,h[q][i],R[q+1],i,h[q][i],R[q+1],j,h[q][j],R[q],j,h[q][j]);
        for(let q=0;q<=m;q++){const ai=q?h[q-1][i]:zb,aj=q?h[q-1][j]:zb,bi=q<m?h[q][i]:zb,bj=q<m?h[q][j]:zb,r=R[q];
          if(eq(ai,bi)&&eq(aj,bj))continue;
          if(eq(ai,bi)){P(r,i,ai);P(r,j,bj);P(r,j,aj)}
          else if(eq(aj,bj)){P(r,i,bi);P(r,j,aj);P(r,i,ai)}
          else quad(r,i,bi,r,j,bj,r,j,aj,r,i,ai)}
        quad(R[0],j,zb,R[m],j,zb,R[m],i,zb,R[0],i,zb)}
      return out.slice(0,o)}
    function stl(parts){let n=0;for(const p of parts)n+=p.length/9;const B=new ArrayBuffer(84+50*n),D=new DataView(B);D.setUint32(80,n,true);let o=84;
      for(const p of parts)for(let i=0;i<p.length;i+=9){
        const ux=p[i+3]-p[i],uy=p[i+4]-p[i+1],uz=p[i+5]-p[i+2],vx=p[i+6]-p[i],vy=p[i+7]-p[i+1],vz=p[i+8]-p[i+2];
        let x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx,l=Math.hypot(x,y,z)||1;
        D.setFloat32(o,x/l,true);D.setFloat32(o+4,y/l,true);D.setFloat32(o+8,z/l,true);for(let q=0;q<9;q++)D.setFloat32(o+12+4*q,p[i+q],true);o+=50}
      return B}
    return{al,rt,profile,hoehen,relief,stl,STEP}}
  function b64(s){const a=typeof atob==='function'?atob(s):Buffer.from(s,'base64').toString('binary'),u=new Uint8Array(a.length);for(let i=0;i<a.length;i++)u[i]=a.charCodeAt(i);return u.buffer}
  function mesh(g){const v=new Uint16Array(b64(g.v)),f=g.w===4?new Uint32Array(b64(g.f)):new Uint16Array(b64(g.f)),o=new Float32Array(f.length*3);
    for(let i=0;i<f.length;i++)for(let q=0;q<3;q++)o[3*i+q]=g.o[q]+g.s*v[3*f[i]+q];return o}
  const F={' ':'0000000000','!':'00005F0000','"':'0007000700','#':'147F147F14','&':'3649562050',"'":'0008070300','(':'001C224100',')':'0041221C00','*':'2A1C7F1C2A','+':'08083E0808',',':'0080703000','-':'0808080808','.':'0000606000','/':'2010080402','0':'3E5149453E','1':'00427F4000','2':'7249494946','3':'2141494D33','4':'1814127F10','5':'2745454539','6':'3C4A494931','7':'4121110907','8':'3649494936','9':'464949291E',':':'0000140000','=':'1414141414','?':'0201590906','@':'3E415D594E','A':'7C1211127C','B':'7F49494936','C':'3E41414122','D':'7F4141413E','E':'7F49494941','F':'7F09090901','G':'3E41415173','H':'7F0808087F','I':'00417F4100','J':'2040413F01','K':'7F08142241','L':'7F40404040','M':'7F021C027F','N':'7F0408107F','O':'3E4141413E','P':'7F09090906','Q':'3E4151215E','R':'7F09192946','S':'2649494932','T':'03017F0103','U':'3F4040403F','V':'1F2040201F','W':'3F4038403F','X':'6314081463','Y':'0304780403','Z':'6159494D43','Ä':'7D1212127D','Ö':'3D4242423D','Ü':'3D4040403D','ß':'7E01494936','♥':'0E1F3E1F0E'};
  function glyph(ch,h=40){const s=F[ch]||F['?'],o=new Array(49).fill(0);for(let c=0;c<5;c++){const v=parseInt(s.slice(2*c,2*c+2),16);for(let r=0;r<7;r++)if(v>>r&1)o[r*7+c+1]=h}return o}
  return{make,mesh,glyph,zeichen:Object.keys(F)}})();
if(typeof module!=='undefined')module.exports=Kern;
