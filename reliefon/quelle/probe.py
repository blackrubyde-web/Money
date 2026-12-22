import cadquery as cq,trimesh
from params import *
K=cq.Shape.importBrep('p_kassette.brep'); x,y=CEN[24]; print('Zelle D4',x,y)
b=cq.Workplane().box(17.5,17.5,80).translate((float(x),float(y),40)).val()
s=K.intersect(b); s=max(s.Solids(),key=lambda q:q.Volume()); bb=s.BoundingBox(); print(s.isValid(),round(s.Volume()/1000,2),'cm3',[round(v,1) for v in(bb.xlen,bb.ylen,bb.zlen)])
s=s.translate(cq.Vector(-float(x),-float(y),-bb.zmin)); s.exportStep('step/laufprobe_D4.step'); s.exportStl('stl/druck_laufprobe_D4.stl',.02,.15)
m=trimesh.load('stl/druck_laufprobe_D4.stl');print('wasserdicht',m.is_watertight)
