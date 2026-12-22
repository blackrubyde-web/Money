import cadquery as cq,json,numpy as np
from params import *; import films
C=lambda h:cq.Color(*[int(h[i:i+2],16)/255 for i in(1,3,5)])
B=cq.Shape.importBrep; a=cq.Assembly(name='Reliefon')
a.add(B('p_sockel.brep'),name='Sockel',color=C('#33353d')); a.add(B('p_platte_YALLA.brep'),name='Platte_YALLA',color=C('#d8372a'),loc=cq.Location(cq.Vector(0,0,Z_DISC)))
a.add(B('p_kurbel.brep'),name='Kurbelrad',color=C('#fff1c9')); a.add(B('p_kassette.brep'),name='Kassette',color=C('#33353d'))
H=films.frame_heights('YALLA',0).ravel()
for k in range(49): a.add(B(f'p_stift_{k:02d}.brep'),name=f'Stift_{"ABCDEFG"[k//7]}{k%7+1}',color=C('#fff1c9'),loc=cq.Location(cq.Vector(0,0,float(H[k]))))
a.export('step/RELIEFON_komplett.step')
T={}
ph=np.arange(0,361,3.0)
V=np.array([films.frame_heights('YALLA',float(p)%360).ravel()-H for p in ph])
for k in range(49): T[f'h{"abcdefg"[k//7]}{k%7+1}']={'axes':[[0,360]],'values':np.round(V[:,k],3).tolist()}
json.dump(T,open('tab.json','w'))
