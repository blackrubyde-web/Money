import cadquery as cq,sys,time
from OCP.BRepCheck import *
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import *
from OCP.ShapeFix import ShapeFix_Shape
from collections import Counter
f=sys.argv[1]; s=cq.Shape.importBrep(f)
def bad(s):
    an=BRepCheck_Analyzer(s.wrapped); c=Counter()
    for T,n in((TopAbs_FACE,'F'),(TopAbs_WIRE,'W'),(TopAbs_EDGE,'E'),(TopAbs_VERTEX,'V'),(TopAbs_SHELL,'S'),(TopAbs_SOLID,'SO')):
        e=TopExp_Explorer(s.wrapped,T)
        while e.More():
            x=e.Current()
            if not an.IsValid(x):
                r=an.Result(x); l=[str(q).split('BRepCheck_')[-1] for q in r.Status()]
                c[(n,)+tuple(l)]+=1
                if n=='F' and c['shown']<4:
                    c['shown']+=1; b=cq.Shape.cast(x).BoundingBox(); print('  bad face',cq.Shape.cast(x).geomType(),[round(v,2) for v in(b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)])
            e.Next()
    return an.IsValid(),dict(c)
print(f,bad(s)); fx=ShapeFix_Shape(s.wrapped); fx.SetPrecision(1e-6); fx.SetMaxTolerance(1e-3); fx.Perform(); q=cq.Shape.cast(fx.Shape()); print('nach Fix',bad(q),q.ShapeType(),q.Volume()/1000)
if q.isValid(): q.exportBrep(f); print('gespeichert')
