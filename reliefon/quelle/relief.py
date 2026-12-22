"""Exakter B-Rep des Rillenreliefs: planare Dwell-Flaechen, Regelflaechen-Rampen, Zylinderwaende."""
import numpy as np, math
from OCP.gp import *
from OCP.Geom import Geom_CylindricalSurface, Geom_Plane
from OCP.GeomAPI import GeomAPI_Interpolate
from OCP.TColgp import TColgp_HArray1OfPnt
from OCP.TColStd import TColStd_HArray1OfReal
from OCP.GeomFill import GeomFill
from OCP.GC import GC_MakeArcOfCircle, GC_MakeSegment
from OCP.BRepBuilderAPI import *
from OCP.TopoDS import TopoDS, TopoDS_Vertex
from OCP.ShapeFix import ShapeFix_Shape, ShapeFix_Solid
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.TopAbs import *
from OCP.TopExp import TopExp_Explorer
from scipy.optimize import brentq
D=math.radians
def pt(R,t,z): return gp_Pnt(R*math.cos(D(t)),R*math.sin(D(t)),z)
def arc3(R,t0,t1,f,z0,const):
    if const:
        z=z0+float(f((t0+t1)/2)); return GC_MakeArcOfCircle(pt(R,t0,z),pt(R,(t0+t1)/2,z),pt(R,t1,z)).Value()
    n=max(5,int((t1-t0)/1.2)+2); th=np.linspace(t0,t1,n); h=f(th)
    P=TColgp_HArray1OfPnt(1,n); U=TColStd_HArray1OfReal(1,n)
    for i in range(n): P.SetValue(i+1,pt(R,th[i],z0+float(h[i]))); U.SetValue(i+1,float(th[i]))
    I=GeomAPI_Interpolate(P,U,False,1e-9)
    e=1e-4
    def dv(t,s):
        g=(float(f(t+s*e))-float(f(t)))/(s*e); return gp_Vec(-R*math.sin(D(t))*D(1),R*math.cos(D(t))*D(1),g)
    I.Load(dv(t0,1),dv(t1,-1),False); I.Perform(); return I.Curve()
def uniq(v,eps=1e-6):
    v=sorted(v); o=[]
    for x in v:
        if not o or x-o[-1]>eps: o.append(x)
    return o
def build(profs,R,zbot,z0):
    """profs: je Rille f(theta); R: Grenzradien (len+1). Liefert Solid."""
    K=len(profs); nodes=[]; segs=[]
    cuts=[uniq([b%360 for b in p.brk()]) for p in profs]
    V={}
    def vert(b,t,z):
        k=(b,round(t%360,7)%360,round(z,6))
        if k not in V: V[k]=BRepBuilderAPI_MakeVertex(pt(R[b],t,z)).Vertex()
        return V[k]
    E={}  # (boundary, side, i) -> edge
    faces=[]
    zero=lambda t: np.zeros(np.shape(t))
    def mk(face_mk):
        assert face_mk.IsDone(), face_mk.Error(); faces.append(face_mk.Face())
    def line(b,t,za,zb):
        k=('L',b,round(t%360,7)%360,round(min(za,zb),6),round(max(za,zb),6))
        if k not in E: E[k]=BRepBuilderAPI_MakeEdge(vert(b,t,min(za,zb)),vert(b,t,max(za,zb))).Edge()
        return E[k]
    def wire(es):
        w=BRepBuilderAPI_MakeWire()
        from OCP.TopTools import TopTools_ListOfShape
        l=TopTools_ListOfShape()
        for e in es: l.Append(e)
        w.Add(l); assert w.IsDone(), w.Error(); return w.Wire()
    bn=[]; 
    for b in range(K+1):
        a=profs[b-1] if b>0 else None; c=profs[b] if b<K else None
        nn=uniq((cuts[b-1] if b>0 else [])+(cuts[b] if b<K else []))
        if a is not None and c is not None:
            f=lambda t:float(a(t))-float(c(t)); ex=[]
            for i in range(len(nn)):
                t0=nn[i]; t1=nn[i+1] if i+1<len(nn) else nn[0]+360
                th=np.linspace(t0,t1,42)[1:-1]; v=a(th)-c(th)
                if np.abs(v).max()<1e-9: continue
                sg=np.where(np.abs(v)<1e-9,0,np.sign(v))
                for q in range(len(th)-1):
                    if sg[q]*sg[q+1]<0: ex.append(brentq(f,th[q],th[q+1],xtol=1e-10)%360)
            nn=uniq(nn+ex)
        bn.append(nn)
        ed=[]
        for i in range(len(nn)):
            t0=nn[i]; t1=nn[i+1] if i+1<len(nn) else nn[0]+360; e={}
            tm=np.linspace(t0,t1,9)[1:-1]
            def mke(p):
                za,zb=z0+float(p(t0)),z0+float(p(t1))
                return BRepBuilderAPI_MakeEdge(arc3(R[b],t0,t1,p,z0,p.const(t0,t1)),vert(b,t0,za),vert(b,t1,zb)).Edge()
            if a is not None: e['o']=mke(a)      # Aussenkante von Rille b-1
            if c is not None:
                if a is not None and np.abs(a(tm)-c(tm)).max()<1e-8: e['i']=e['o']
                else: e['i']=mke(c)
            e['t']=(t0,t1); ed.append(e)
            # Wand
            if a is None or c is None:
                p=c if a is None else a; s='i' if a is None else 'o'
                fb=lambda t:np.full(np.shape(t),zbot-z0,float)
                eb=BRepBuilderAPI_MakeEdge(arc3(R[b],t0,t1,fb,z0,True),vert(b,t0,zbot),vert(b,t1,zbot)).Edge(); e['b']=eb
                es=[e[s],line(b,t0,zbot,z0+float(p(t0))),line(b,t1,zbot,z0+float(p(t1))),eb]
            elif e['i'] is e['o']: es=None
            else:
                es=[e['o'],e['i']]
                for t in (t0,t1):
                    za,zb=z0+float(a(t)),z0+float(c(t))
                    if abs(za-zb)>1e-6: es.append(line(b,t,za,zb))
            if es:
                tm_=D((t0+t1)/2+180)
                cyl=Geom_CylindricalSurface(gp_Ax3(gp_Pnt(0,0,0),gp_Dir(0,0,1),gp_Dir(math.cos(tm_),math.sin(tm_),0)),R[b])
                mk(BRepBuilderAPI_MakeFace(cyl,wire(es),True))
        segs.append(ed)
    def chain(b,s,t0,t1):
        o=[]
        for e in segs[b]:
            a0,a1=e['t']; m=(a0+a1)/2
            if (m-t0)%360<(t1-t0): o.append(e[s])
        return o
    RE={}
    def radial(k,t,z):
        kk=(k,round(t%360,7)%360)
        if kk not in RE: RE[kk]=BRepBuilderAPI_MakeEdge(vert(k,t,z),vert(k+1,t,z)).Edge()
        return RE[kk]
    for k,p in enumerate(profs):
        c=cuts[k]
        for i in range(len(c)):
            t0=c[i]; t1=c[i+1] if i+1<len(c) else c[0]+360
            es=chain(k,'i',t0,t1)+chain(k+1,'o',t0,t1)+[radial(k,t0,z0+float(p(t0))),radial(k,t1,z0+float(p(t1)))]
            if p.const(t0,t1): sf=Geom_Plane(gp_Pnt(0,0,z0+float(p((t0+t1)/2))),gp_Dir(0,0,1))
            else: sf=GeomFill.Surface_s(arc3(R[k],t0,t1,p,z0,False),arc3(R[k+1],t0,t1,p,z0,False))
            mk(BRepBuilderAPI_MakeFace(sf,wire(es),True) if p.const(t0,t1) else BRepBuilderAPI_MakeFace(sf,wire(es),True))
    # Boden
    wo=wire([e['b'] for e in segs[K]]); wi=wire([e['b'] for e in segs[0]])
    m=BRepBuilderAPI_MakeFace(Geom_Plane(gp_Pnt(0,0,zbot),gp_Dir(0,0,1)),wo,True); m.Add(TopoDS.Wire_s(wi.Reversed())); mk(m)
    sew=BRepBuilderAPI_Sewing(2e-4)
    for f in faces:
        fx=ShapeFix_Shape(f); fx.Perform(); sew.Add(fx.Shape())
    sew.Perform(); sh=sew.SewedShape()
    print('Flaechen',len(faces),'freie Kanten',sew.NbFreeEdges(),'mehrfach',sew.NbMultipleEdges(),'typ',sh.ShapeType())
    ex=TopExp_Explorer(sh,TopAbs_SHELL); s=ShapeFix_Solid().SolidFromShell(TopoDS.Shell_s(ex.Current()))
    return s
if __name__=='__main__':
    import sys,time,cadquery as cq
    from params import *; import films
    t=time.time(); n=sys.argv[1]
    pr=[films.Const(HUB_H)]+films.profiles(n)+[films.Const(RIM_H)]
    R=[BORE]+[R0+TP*i for i in range(N+1)]+[R_RIM]
    s=cq.Shape.cast(build(pr,R,2.0,3.0)); print(n,'valid',s.isValid(),'vol',s.Volume(),'t',time.time()-t)
    s.exportBrep(f'relief_{n}.brep')
