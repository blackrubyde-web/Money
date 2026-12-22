import cadquery as cq
from knospe import *
C=lambda h:cq.Color(*[int(h[i:i+2],16)/255 for i in(1,3,5)]); B=lambda n:cq.Shape.importBrep(f'brep/{n}.brep'); V=cq.Vector; X=lambda x,a,z:cq.Location(V(0,0,z),V(0,0,1),a)*cq.Location(V(x,0,0))
a=cq.Assembly(name='Knospe'); w,g=C('#f6ead7'),C('#8d8f98'); F=[C('#a3264f'),C('#e2574c'),C('#f7a072')]
a.add(B('sockel'),name='Sockel',color=w); a.add(B('achse'),name='Achse',color=g); a.add(B('deckel'),name='Deckel',color=w)
for k in range(NL):
    z=ZP0+k*P; a.add(B('etage' if k<NL-1 else 'etage_oben'),name=f'Etage_{k+1}',color=w,loc=X(0,STAG*k,z)); a.add(B(f'rotor_{k+1}'),name=f'Rotor_{k+1}',color=g,loc=X(0,STAG*k,z-GD-TD))
    for j in range(4):
        a.add(B('schublade_'+'AB'[j%2]),name=f'Lade_{k+1}{"abcd"[j]}',color=F[k],loc=X(0,STAG*k+90*j,z+TP)); a.add(B('gleiter_'+'AB'[j%2]),name=f'Gleiter_{k+1}{"abcd"[j]}',color=g,loc=X(0,STAG*k+90*j,z+TP))
a.export('step/KNOSPE_komplett.step')
