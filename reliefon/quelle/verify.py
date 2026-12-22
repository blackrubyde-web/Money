"""Pruefung an den echten Netzen: (1) Stift-Eindringung in Platte ueber volle Umdrehung, (2) Zahneingriff, (3) statische Abstaende."""
import numpy as np,trimesh,math,sys
from params import *; import films, manifold3d as mf
def M3(f):
    m=trimesh.load(f'stl/asm_{f}.stl'); return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
def ov(a,b): return (a^b).volume()
w=sys.argv[1]
if w=='stifte':
    n=sys.argv[2]; P=M3('platte_'+n).translate((0,0,Z_DISC)); pins=[M3(f'stift_{"ABCDEFG"[k//7]}{k%7+1}') for k in range(49)]
    worst=0; bad=[]; hi=0
    for phi in np.arange(0,360,7.5):
        d=P.rotate((0,0,-phi)); H=films.frame_heights(n,phi).ravel()
        for k in range(49):
            # Klinge gegen Platte, 0,12 mm angehoben (Netztoleranz + Kontaktversatz der Nase)
            p=pins[k].translate((0,0,float(H[k])+.12)); v=ov(p,d)
            if v>worst: worst=v; hi=(phi,k)
            if v>.02: bad.append((phi,k,round(v,3)))
    print(n,'max. Schnittvolumen mm3 %.4f'%worst,hi,'Faelle>0.02:',len(bad),bad[:6])
if w=='stat':
    S,K,C=M3('sockel'),M3('kassette'),M3('kurbel'); P=M3('platte_YALLA').translate((0,0,Z_DISC)); pins=[M3(f'stift_{"ABCDEFG"[k//7]}{k%7+1}') for k in range(49)]
    print('Sockel/Kassette',round(ov(S,K),4),'Sockel/Kurbel',round(ov(S,C),4),'Kassette/Kurbel',round(ov(K,C),4),'Kassette/Platte',round(ov(K,P),4))
    # Federpost steckt vorgespannt in der Nut; Platte in Raststellung
    print('Sockel/Platte Raststellung',round(ov(S,P),4),' zwischen den Rasten (Feder gedrueckt, erwartet>0)',round(ov(S,P.rotate((0,0,-22.5))),3))
    print('Abstand Sockel-Platte',round(S.min_gap(P.translate((0,0,.01)),5),3),'Kassette-Platte',round(K.min_gap(P,5),3),'Kurbel-Platte',round(C.min_gap(P,5),3),'Kassette-Kurbel',round(K.min_gap(C,40),2))
    mg=[]; mo=0
    for h in (0,4,8):
        for k in range(49):
            q=pins[k].translate((0,0,h+.01)); mo=max(mo,ov(q,K)); mg.append(q.min_gap(K,3))
    print('Stift/Kassette Schnitt',round(mo,4),'kleinster Spalt',round(min(mg),3))
    g=[pins[a].translate((0,0,ha)).min_gap(pins[b],3) for a in range(49) for b in range(a+1,49) if np.hypot(*(CEN[a]-CEN[b]))<21 for ha in(0,8)]
    print('Stift/Stift kleinster Spalt',round(min(g),3))
    r=[]
    for phi in np.linspace(0,360/ZD,13)[:-1]:
        r.append((round(ov(P.rotate((0,0,-phi)),C.translate((-CX,-CY,0)).rotate((0,0,phi*8)).translate((CX,CY,0))),4),round(P.rotate((0,0,-phi)).min_gap(C.translate((-CX,-CY,0)).rotate((0,0,phi*8)).translate((CX,CY,0)),3),3)))
    print('Zahneingriff (Schnitt, Spalt) je Phase',r)
