import cadquery as cq,sys,trimesh,math
from params import *
w=sys.argv[1]
def out(s,name,up=None,tol=.02,ang=.15):
    s.exportStep(f'step/{name}.step') if hasattr(s,'exportStep') else None
    s.exportStl(f'stl/asm_{name}.stl',tol,ang)
    m=trimesh.load(f'stl/asm_{name}.stl'); wt=m.is_watertight
    if up: m.apply_transform(trimesh.transformations.rotation_matrix(math.pi,[1,0,0]))
    b=m.bounds; m.apply_translation([-(b[0][0]+b[1][0])/2,-(b[0][1]+b[1][1])/2,-b[0][2]]); m.export(f'stl/druck_{name}.stl')
    q=cq.importers.importStep(f'step/{name}.step'); 
    print(name,'wasserdicht',wt,'tris',len(m.faces),'STEP-Reimport gueltig',q.val().isValid(),q.val().ShapeType(),'dV %.4f%%'%(100*abs(m.volume-s.Volume())/s.Volume()),'groesse',[round(float(x),1) for x in m.extents])
if w=='stifte':
    for k in range(int(sys.argv[2]),49,3): out(cq.Shape.importBrep(f'p_stift_{k:02d}.brep'),f'stift_{"ABCDEFG"[k//7]}{k%7+1}',True)
else: out(cq.Shape.importBrep(f'p_{w}.brep'),w,w=='kurbel')
