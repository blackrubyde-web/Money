import numpy as np,trimesh,manifold3d as mf,sys
from knospe import *
def M(n):
    m=trimesh.load(f'stl/_{n}.stl'); return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
def stell(phi):
    o={'sockel':M_['sockel'],'achse':M_['achse'].rotate((0,0,phi)),'deckel':M_['deckel'].rotate((0,0,phi))}
    for k in range(NL):
        z=ZP0+k*P; o[f'etage{k}']=M_['etage' if k<NL-1 else 'etage_oben'].rotate((0,0,STAG*k)).translate((0,0,z)); o[f'rotor{k}']=M_[f'rotor_{k+1}'].rotate((0,0,STAG*k+phi)).translate((0,0,z-GD-TD))
        for j in range(4):
            x=rad(k,phi if j%2==0 else -phi,'AB'[j%2])-RI['AB'[j%2]]; a=STAG*k+90*j
            o[f'lade{k}{j}']=M_['schublade_'+'AB'[j%2]].translate((float(x),0,0)).rotate((0,0,a)).translate((0,0,z+TP+.02)); o[f'gleiter{k}{j}']=M_['gleiter_'+'AB'[j%2]].translate((float(x),0,0)).rotate((0,0,a)).translate((0,0,z+TP+.02))
    return o
if __name__=='__main__':
    M_={n:M(n) for n in TEILE}; W=int(sys.argv[1]); worst={}
    for phi in np.linspace(-TOTAL,TOTAL,33)[W::4]:
        o=stell(float(phi)); n=list(o); bb={k:np.array(o[k].bounding_box()) for k in n}
        for i in range(len(n)):
            for j in range(i+1,len(n)):
                a,b=bb[n[i]],bb[n[j]]
                if (a[:3]<b[3:]).all() and (b[:3]<a[3:]).all():
                    v=(o[n[i]]^o[n[j]]).volume()
                    if v>.02:
                        key=''.join(c for c in n[i])+' / '+n[j]
                        if v>worst.get(key,(0,))[0]: worst[key]=(round(v,2),round(float(phi)))
    print(W,'Ueberschneidungen:',len(worst),sorted(worst.items(),key=lambda t:-t[1][0])[:14])
