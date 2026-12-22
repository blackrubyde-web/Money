"""KNOSPE - Drehturm mit 12 Schubladen. Masse in mm, Z=0 Tisch. Deckel gegen den Uhrzeigersinn (+): Satz A auf, im Uhrzeigersinn (-): Satz B auf."""
import cadquery as cq, math, numpy as np, sys
R=80.; NL=3; STAG=60.                      # Radius, Etagen, Versatz je Etage
RI={'A':22.,'B':19.}; WIN=120.; DEL=3.; PRE=4.   # Zapfenradius zu/auf, Drehfenster, Verzoegerung je Etage, Ruhewinkel
TOTAL=2*PRE+WIN+DEL*(NL-1); TRAVEL=41.
TP=3.2; HB=26.; GC=.5; TD=7.4; GD=.4; P=TP+HB+GC+TD+GD
ZR0=8.5; ZP0=ZR0+TD+GD                     # Rotor 0 unten, erste Platte unten
RD=70.4
SPUR={'A':(7.1,2.8,6.6),'B':(6.6,2.8,6.0)}   # Nutbreite, Nuttiefe, Zapfen
SQ=17.; SQS=17.4; DJ=22.; DB=22.6; BO=12.6; LSQ=4.0; DSQ=4.3
SLW=6.6; SLO=7.0; T0,T1=14.3,31.5          # Gleiter
NF=48; FD=1.2                              # Riffel
GAP=.35                                    # halbe Fuge zwischen Schubladen
PR0,PR1,PW=71.4,76.2,7.0                   # Pfosten
cosd=lambda a:math.cos(math.radians(a)); sind=lambda a:math.sin(math.radians(a))
def pol(r,a): return (r*cosd(a),r*sind(a))
def rad(k,phi,n='A'):
    u=np.clip((phi-PRE-DEL*k)/WIN,0,1); return RI[n]*((RI[n]+TRAVEL)/RI[n])**u
def cyl(r,h,z=0): return cq.Workplane('XY',origin=(0,0,z)).circle(r).extrude(h)
def rot(w,a): return w.rotate((0,0,0),(0,0,1),a)
def riffel(z,h,a0=0,a1=360):
    p=360/NF; s=None; r=(p/2*math.pi/180*R)*.86; d=math.sqrt(max(0,0))+R-FD+r
    pts=[pol(d,(i+.5)*p) for i in range(NF) if a0-1<((i+.5)*p+180)%360-180<a1+1 or a1-a0>=360]
    return cq.Workplane('XY',origin=(0,0,z)).pushPoints(pts).circle(r).extrude(h)
def quad(w,h,z):
    # Mitnehmer: Rundzapfen mit zwei Flachseiten, passt nur um 180 Grad gedreht
    return cyl(DJ/2-.1,h,z).intersect(cq.Workplane('XY',origin=(0,0,z)).rect(60,w).extrude(h))
def nut(k,z,n):
    """Kurvenpaar fuer Etage k. A: oben in der Scheibe unter der Etage, oeffnet bei +phi.
    B: unten in der Scheibe ueber der Etage, oeffnet bei -phi. Keine Kreuzungen."""
    b=nut2d(k,n); w,t,_=SPUR[n]; a0=0 if n=='A' else 90; s=None
    q=cq.Workplane('XY',origin=(0,0,z-t if n=='A' else z-1)).polyline([tuple(x) for x in b.exterior.coords[:-1]]).close().extrude(t+1)
    for h in(0,180): v=rot(q,a0+h); s=v if s is None else s.union(v)
    return s
def nut2d(k,n):
    import shapely.geometry as g
    sg=1 if n=='A' else -1; f=np.arange(-TOTAL-1,TOTAL+1.01,.5); rf=rad(k,f,n); a=np.radians(-sg*f)
    return g.LineString(np.stack([rf*np.cos(a),rf*np.sin(a)],1)).buffer(SPUR[n][0]/2,quad_segs=16).simplify(.012)
def rotor(k):
    """Kurvenscheibe unter Etage k (treibt Etage k), Nabe durch Etage k-1. Lokal: z=0 = Scheibenunterseite."""
    s=cyl(RD,TD); s=s.faces('>Z').edges().chamfer(.4)
    if k>0:
        L=P-TD  # Nabe bis Oberseite der Scheibe darunter
        s=s.union(cyl(DJ/2,L+.5,-L)).union(quad(SQ,LSQ+.5,-L-LSQ).faces('<Z').edges().chamfer(.4))
        s=s.cut(cyl(BO/2,L+LSQ+TD+2,-L-LSQ-1))
    else: s=s.cut(cyl(BO/2,TD+2,-1))
    v=rot(cyl(DB/2,DSQ+1,TD-DSQ).intersect(cq.Workplane('XY',origin=(0,0,TD-DSQ)).rect(60,SQS).extrude(DSQ+1)),STAG)
    s=s.cut(v).cut(nut(k,TD,'A'))
    return s.cut(rot(nut(k-1,0,'B'),-STAG)) if k>0 else s
def pfosten(z,h,c=0.):
    w=None
    for j in range(4):
        b=cq.Workplane('XY').box(PR1-PR0+2*c,PW+2*c,h,centered=(True,True,False)).translate(((PR0+PR1)/2,0,z))
        b=rot(b,45+90*j); w=b if w is None else w.union(b)
    return w
def zapfen(a0,z,h,d):
    return cq.Workplane('XY',origin=(0,0,z)).pushPoints([pol((PR0+PR1)/2,a0+45+90*j) for j in range(4)]).circle(d/2).extrude(h)
def etage(k):
    """Platte mit vier Radialschlitzen und vier Pfosten. Lokal z=0 = Plattenunterseite."""
    s=cyl(R+.4,TP).edges().chamfer(.5)
    s=s.cut(cyl(DB/2,TP+2,-1))
    for j in range(4):
        l0,l1=T0-.5,T1+TRAVEL+.5
        b=cq.Workplane('XY').box(l1-l0,SLO,TP+2,centered=(True,True,False)).translate(((l0+l1)/2,0,-1)); s=s.cut(rot(b,90*j))
    s=s.cut(zapfen(-STAG,-1,TP+2,4.3))
    if k<NL-1: s=s.union(pfosten(TP-.2,P-TP+.2)).union(zapfen(0,P-.5,TP-.6+.5,4.0).faces('>Z').edges().chamfer(.5))
    return s
def lade(n):
    """Schublade, Mittelachse +X, z=0 = Boden. Aussenflaeche geriffelt, Front bis unter die naechste Platte."""
    HF=P-TP-.35
    def sektor(r0,r1,off,z,h):
        # Sektor 90 Grad, Flanken um off nach innen versetzt
        a=[pol(o,s) for o,s in((0,0),)]; d=off*math.sqrt(2)
        w=cq.Workplane('XY',origin=(0,0,z)).polyline([(d,0),(d+200,200),(d+200,-200)]).close().extrude(h)
        return w.intersect(cyl(r1,h,z)).cut(cyl(r0,h+2,z-1))
    s=sektor(13.,R,GAP,0,HB).union(sektor(RD+.8,R,GAP,HB-.5,HF-HB+.5))
    s=s.cut(sektor(14.6,R-2.8,GAP+1.4,1.6,HF).intersect(cyl(200,HF,1.6)))
    # Aussparung fuer Pfosten samt Herausziehweg
    for y in(1,-1):
        a=45*y; e=(cosd(a),sind(a)); q=(-sind(a)*-y,cosd(a)*-y) # q: vom Rand zur Schublade
        c=.9; p0,p1,w=PR0-c,PR1+c,PW/2+c
        pt=lambda l,t:(e[0]*l+q[0]*t,e[1]*l+q[1]*t)
        t=cq.Workplane('XY').polyline([pt(p0-w,-1),pt(p0-w,0),pt(p0,w),pt(p1,w),pt(p1,-1)]).close().extrude(60).translate((0,0,-1))
        wa=cq.Workplane('XY').polyline([pt(p0-w-2,-1),pt(p0-w-2,0),pt(p0-.7,w+1.5),pt(p1+.2,w+1.5),pt(p1+.2,-1)]).close().extrude(HF)
        s=s.union(wa.intersect(sektor(13.,R-1.,GAP,0,HF))).cut(t) if True else s
    s=s.intersect(sektor(13.,R,GAP,0,HF))
    s=s.cut(sektor(5,RD+.8,-5,HB,20))
    # Tasche fuer den Gleiter
    s=s.union(cq.Workplane('XY').box(15.,9.8,4.6,centered=(True,True,False)).translate(((T0+T1)/2+.5,0,0)))
    s=s.cut(riffel(-1,60,-46,46))
    if n=='B': s=s.union(cyl(4.2,HB,0).translate((RI[n],0,0))).union(cyl(SPUR[n][2]/2,HB+GC+SPUR[n][1]-.4,0).faces('>Z').edges().chamfer(.4).translate((RI[n],0,0)))
    s=s.cut(cq.Workplane('XY').box(12.3,SLW+.3,3.2,centered=(True,True,False)).translate(((T0+T1)/2+.5,0,-.001)))
    return s
def gleiter(n):
    """liegend gedruckt; hier Einbaulage, z=0 = Ladenboden"""
    g=cq.Workplane('XY').box(12.,SLW,3.,centered=(True,True,False)).translate(((T0+T1)/2+.5,0,-.2+.0))
    g=g.union(cq.Workplane('XY').box(T1-T0,SLW,TP-.2,centered=(True,True,False)).translate(((T0+T1)/2,0,-TP+.2)))
    if n=='B': return g.clean()
    return g.union(cq.Workplane('XY',origin=(RI[n],0,-TP-GD-SPUR[n][1]+.5)).circle(SPUR[n][2]/2).extrude(SPUR[n][1]+GD+TP-1)).clean()
def sockel():
    s=cyl(R,ZP0).faces('<Z').edges().chamfer(1.)
    s=s.cut(riffel(3.,60)).cut(cyl(RD+.8,60,ZR0-1.)).union(cyl(19,1.,ZR0-1))
    s=s.cut(cyl(13.,1.2,-.001)).cut(cq.Workplane('XY').add(cq.Solid.makeCone(13.,8.3,4.7,cq.Vector(0,0,1.199)))).cut(cyl(8.3,30,-1))
    # Taschen von unten sparen nichts, dafuer drei Mulden fuer Filzgleiter
    s=s.cut(cq.Workplane('XY',origin=(0,0,-.001)).polarArray(62,30,360,4).circle(8.2).extrude(1.))
    # Zapfen fuer Platte 1 (deren Loecher liegen bei 45-STAG)
    return s.union(zapfen(-STAG,ZP0-1,TP-.6+1,4.0).faces('>Z').edges().chamfer(.5))
def gewinde(d,h,p,z,innen=False):
    """rundes Trapezgewinde als Schraubkoerper"""
    t=1.1; ri=d/2-t; 
    hx=cq.Wire.makeHelix(p,h,ri,center=cq.Vector(0,0,z))
    w=.38*p if innen else .30*p; o=.72*p if innen else .62*p
    pr=cq.Workplane('XZ').polyline([(ri-.3,z-o/2-.08),(ri+t,z-w/2),(ri+t,z+w/2),(ri-.3,z+o/2+.08)]).close()
    r=cq.Workplane('XY').newObject([hx]); g=pr.sweep(r,isFrenet=True)
    return cyl(ri,h,z).union(g)
ZLID=ZP0+NL*P                              # Unterkante Deckelrand (ohne Spalt)
LIDT=10.; ZT0=ZLID+LIDT-3.-15.             # Gewindebeginn im Deckel
def deckel():
    """Lokal in Einbaulage (global z)."""
    L=ZLID-GD-(ZLID-P-0)  # Nabe vom Scheibenniveau
    zd=ZLID-GD-TD; zu=zd-(P-TD)
    s=cyl(R,LIDT,ZLID+.05).cut(riffel(ZLID-1,LIDT-1.5+1)).union(cyl(RD,TD+GD+1,zd))
    s=s.faces('>Z').edges().chamfer(.8)
    s=s.union(cyl(DJ/2,P-TD+.5,zu)).union(rot(quad(SQ,LSQ+.5,zu-LSQ),STAG*NL).faces('<Z').edges().chamfer(.4))
    s=s.cut(cyl(BO/2,ZT0-(zu-LSQ)+1.01,zu-LSQ-1))
    s=s.cut(gewinde(11.5+.5,18.,3.,ZT0-1.5,True).intersect(cyl(20,15.,ZT0)))
    s=s.cut(rot(nut(NL-1,zd,'B'),STAG*(NL-1)))
    # Rosette oben: 12 Blaetter als 1,1 mm breite Linien, 0,6 tief (druckt auf dem Bett ohne breite Bruecken)
    b=None
    for k in range(NL):
        for j in range(4):
            a=STAG*k+90*j; e=cq.Workplane('XY',origin=(0,0,ZLID+LIDT+.05-.6)).ellipse(24,6.2).ellipse(22.9,5.1).extrude(2).translate((42,0,0)); e=rot(e,a); b=e if b is None else b.union(e)
    return s.cut(b)
def achse():
    """Zugschraube von unten, zwei Flachseiten, liegend gedruckt"""
    zt=ZLID+LIDT-3.-.8; f=9.
    s=cyl(12.4,.5,.4).union(cq.Workplane('XY').add(cq.Solid.makeCone(12.4,8.,4.4,cq.Vector(0,0,.9)))).union(cyl(8.,ZR0-1.,1.)).union(cyl(11.5/2-1.1,zt-8,8))
    s=s.union(cyl(11.5/2-.1,ZT0-1.5-8,8)).union(gewinde(11.5,zt-1.2-(ZT0-1.5),3.,ZT0-1.5).intersect(cyl(20,zt-ZT0,ZT0)))
    return s.intersect(cq.Workplane('XY').box(60,f,400))
def heil(s):
    v=s.val() if isinstance(s,cq.Workplane) else s; so=s.solids().vals(); so=max(so,key=lambda q:q.Volume()) if so else v
    return so if so.isValid() else so.fix()
TEILE={'sockel':sockel,'rotor_1':lambda:rotor(0),'rotor_2':lambda:rotor(1),'rotor_3':lambda:rotor(2),'etage':lambda:etage(0),'etage_oben':lambda:etage(NL-1),'schublade_A':lambda:lade('A'),'schublade_B':lambda:lade('B'),'gleiter_A':lambda:gleiter('A'),'gleiter_B':lambda:gleiter('B'),'deckel':deckel,'achse':achse}
if __name__=='__main__':
    import trimesh
    for n in (sys.argv[1:] or TEILE):
        w=TEILE[n](); ns=[round(q.Volume()) for q in w.solids().vals()]; s=heil(w); s.exportBrep(f'brep/{n}.brep'); s.exportStep(f'step/{n}.step'); s.exportStl(f'stl/_{n}.stl',.02,.15)
        m=trimesh.load(f'stl/_{n}.stl'); b=s.BoundingBox(); print(n,'gueltig',s.isValid(),'dicht',m.is_watertight,'cm3 %.1f'%(s.Volume()/1000),'Koerper',ns,[round(v,1) for v in(b.xlen,b.ylen,b.zlen)],'z',round(b.zmin,2),flush=True)
