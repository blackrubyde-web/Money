import cadquery as cq, math, numpy as np, sys
from params import *
import films
def W(z=0): return cq.Workplane('XY').workplane(offset=z)
def cyl(r,z0,z1,x=0,y=0): return W(z0).center(x,y).circle(r).extrude(z1-z0)
def ringz(ro,ri,z0,z1): return W(z0).circle(ro).circle(ri).extrude(z1-z0)
def hull2(x1,y1,r1,x2,y2,r2,z0,z1):
    d=math.hypot(x2-x1,y2-y1); a=math.atan2(y2-y1,x2-x1); b=math.acos((r1-r2)/d)
    p=lambda x,y,r,t:(x+r*math.cos(t),y+r*math.sin(t))
    return (W(z0).moveTo(*p(x1,y1,r1,a+b)).threePointArc(p(x1,y1,r1,a+math.pi),p(x1,y1,r1,a-b))
        .lineTo(*p(x2,y2,r2,a-b)).threePointArc(p(x2,y2,r2,a),p(x2,y2,r2,a+b)).close().extrude(z1-z0))
def gear2d(z,m,turn=0,tip=None,bc=BACK):
    """Zahnkranz-Kontur als Arbeitsebenen-Wire (Evolvente, je Flanke Spline)"""
    rp=m*z/2; rb=rp*math.cos(math.radians(PA)); ra=rp+m if tip is None else tip; rf=rp-1.25*m
    inv=lambda r: math.tan(math.acos(rb/r))-math.acos(rb/r)
    half=math.pi/2/z-bc/2/rp/1.0; ip=inv(rp)
    r0=max(rb,rf)*1.0000001; fl=[(r,half+ip-inv(r)) for r in np.linspace(r0,ra,6)]
    P=lambda r,a:(r*math.cos(a),r*math.sin(a)); w=cq.Workplane('XY'); first=True
    for i in range(z):
        c=turn+2*math.pi*i/z; L_=[P(r,c-a) for r,a in fl]; R_=[P(r,c+a) for r,a in fl][::-1]
        st=P(rf,c-fl[0][1])
        if first: w=w.moveTo(*st); first=False
        else: 
            pc=c-math.pi/z; w=w.threePointArc(P(rf,pc),st)
        if rf<r0-1e-3: w=w.lineTo(*L_[0])
        w=w.spline(L_[1:],includeCurrent=True).threePointArc(P(ra,c),R_[0]).spline(R_[1:],includeCurrent=True)
        if rf<r0-1e-3: w=w.lineTo(*P(rf,c+fl[0][1]))
    return w.threePointArc(P(rf,turn-math.pi/z),P(rf,turn-fl[0][1])).close()
def text(s,size,z,h,x=0,y=0,rot=0,mirror=False,bold=True):
    t=cq.Workplane('XY').text(s,size,h,combine=False,kind='bold' if bold else 'regular',font='DejaVu Sans')
    if mirror: t=t.mirror('YZ')
    return t.rotate((0,0,0),(0,0,1),rot).translate((x,y,z))
def arctext(s,size,r,z,h,a0,mirror=False):
    o=None; da=math.degrees(size*.82/r)
    for i,ch in enumerate(s):
        if ch==' ': continue
        a=a0+(i-(len(s)-1)/2)*da*(1 if mirror else -1)
        t=text(ch,size,z,h,mirror=mirror).translate((0,r,0)).rotate((0,0,0),(0,0,1),a-90)
        o=t if o is None else o.add(t)
    return o
# ---------------------------------------------------------------- Platte (lokal: Unterseite z=0)
def unterteil(name):
    ra=M*ZD/2+M; T=FLOOR+RIM_H
    b=gear2d(ZD,M,0).extrude(T)
    # Fase an der Druckbettseite gegen Elefantenfuss
    b=b.cut(W(-.01).circle(ra+3).extrude(.71).cut(W(-.01).circle(ra-.6).workplane(offset=.71).circle(ra+.11).loft()))
    b=b.cut(cyl(R_RIM-.6,2.2,20)).cut(cyl(BORE,-1,20))
    nut=ringz(R_WALL,R_GIN,-1,1.6); kr=R_WALL+NOTCH-2.6
    for i in range(NF):
        a=math.radians(-90+45*i); nut=nut.union(cyl(2.6,-1,1.6,kr*math.cos(a),kr*math.sin(a)))
    b=b.cut(nut)
    b=b.cut(W(0).circle(R_WALL+.6).workplane(offset=.6).circle(R_WALL).loft().cut(cyl(R_WALL-1,-1,2)))
    b=b.cut(W(0).circle(BORE+.6).workplane(offset=.6).circle(BORE).loft())
    nr={'YALLA':'01','ARCADE':'02','OZEAN':'03'}.get(name,'')
    for t in arctext(f'RELIEFON {nr} {name}',9,72,-.2,.8,90,True).vals()+arctext('UNTERSEITE',6,40,-.2,.8,90,True).vals(): b=b.cut(cq.Workplane(obj=t))
    return b
def platte(name):
    rel=cq.Workplane(obj=cq.Shape.importBrep(f'relief_{name}.brep'))
    u=unterteil(name); print('unterteil',u.solids().size(),u.val().isValid(),u.val().BoundingBox().xlen)
    return u.union(rel)
# ---------------------------------------------------------------- Sockel
def sockel():
    s=cyl(107,0,Z_SLAB)
    s=s.union(hull2(0,0,70,CX,CY,22,0,Z_SLAB))
    for sx in(-1,1): s=s.union(hull2(0,0,70,sx*PIL[0],PIL[1],13,0,Z_SLAB))
    s=s.faces('>Z').edges().chamfer(1.2).faces('<Z').edges().chamfer(.6)
    # Fenster
    def win(ri,ro,a0,a1,rc=5):
        p=lambda r,a:(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)))
        w=W(-1).moveTo(*p(ri,a0)).threePointArc(p(ri,(a0+a1)/2),p(ri,a1)).lineTo(*p(ro,a1)).threePointArc(p(ro,(a0+a1)/2),p(ro,a0)).close().extrude(20)
        return w.edges('|Z').fillet(rc)
    for i in range(8):
        a=45*i; g=5.5
        s=s.cut(win(58,85,a-22.5+math.degrees(g/71),a+22.5-math.degrees(g/71)))
        if i%2==0: s=s.cut(win(23,44,a+4,a+90-4,5))
    s=s.union(ringz(51.5,48.5,Z_SLAB-.5,Z_DISC-.15)).union(ringz(105.3,102.3,Z_SLAB-.5,Z_DISC))
    # Spindel
    s=s.union(cyl(SPIN,Z_SLAB-.5,Z_CAS).faces('>Z').edges().chamfer(1)).union(cyl(6,Z_CAS-1,35).faces('>Z').edges().chamfer(1.2))
    # Kurbelachse + Anlaufring
    s=s.union(cyl(8,Z_SLAB-.5,12.5,CX,CY)).union(cyl(5,Z_SLAB,27.8,CX,CY).faces('>Z').edges().chamfer(.8))
    # Saeulen
    for sx in(-1,1):
        s=s.union(W(Z_SLAB-.5).center(sx*PIL[0],PIL[1]).circle(10).workplane(offset=4).circle(8).loft())
        s=s.union(cyl(8,Z_SLAB,Z_CAS,sx*PIL[0],PIL[1])).union(cyl(4,Z_CAS-.5,33,sx*PIL[0],PIL[1]).faces('>Z').edges().chamfer(.8))
    # Federarm der Bildraste (Bogenbalken, schwingt in der Plattenebene)
    p=lambda r,a:(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)))
    t=3.5; r=R_POST; a0,a1=-90-math.degrees(3.2/r),-90+math.degrees(47/r)
    def sl(ri,ro,b0,b1): return W(-1).moveTo(*p(ri,b0)).threePointArc(p(ri,(b0+b1)/2),p(ri,b1)).lineTo(*p(ro,b1)).threePointArc(p(ro,(b0+b1)/2),p(ro,b0)).close().extrude(20)
    s=s.cut(sl(r-t/2-1.8,r-t/2,a0-1.1,a1)).cut(sl(r+t/2,r+t/2+1.4,a0-1.1,a1)).cut(sl(r-t/2-1.8,r+t/2+1.4,a0-1.1,a0))
    s=s.union(cyl(D_POST/2,Z_SLAB-1,Z_DISC+1.3,0,-r).faces('>Z').edges().chamfer(.9))
    # Klebefuesse 12 mm
    for x,y in((CX,CY),(PIL[0],PIL[1]),(-PIL[0],PIL[1]),(-68,-68)): s=s.cut(cyl(6.25,-.1,1.0,x,y))
    return s
# ---------------------------------------------------------------- Kassette
IN=7*P/2+.35; OUT=IN+3.2
def kassette(ids=True):
    s=W(Z_CAS).center(0,YC).rect(2*OUT,2*OUT).extrude(Z_TOP-Z_CAS).edges('|Z').fillet(7)
    s=s.union(hull2(0,0,11,0,20,20,Z_CAS,38))
    for sx in(-1,1): s=s.union(hull2(sx*38,YC+30,18,sx*PIL[0],PIL[1],10,Z_CAS,35))
    s=s.faces('>Z').edges().chamfer(1.2)
    # Zierrillen (45-Grad-V, stuetzfrei)
    for z in (Z_TOP-7.4,Z_TOP-4.7):
        v=W(z-.9).center(0,YC).rect(2*OUT+9,2*OUT+9).extrude(1.8)
        core=(W(z-.9).center(0,YC).rect(2*OUT,2*OUT).workplane(offset=.9).rect(2*OUT-1.8,2*OUT-1.8).workplane(offset=.9).rect(2*OUT,2*OUT).loft(ruled=True)).edges('not(#Z)').fillet(6.2) if False else None
        # einfacher: Ring minus zwei Kegelstuempfe
        a=W(z-.9).center(0,YC).sketch().rect(2*OUT,2*OUT).vertices().fillet(7).finalize().extrude(.9,taper=45)
        b=W(z+.9).center(0,YC).sketch().rect(2*OUT,2*OUT).vertices().fillet(7).finalize().extrude(-.9,taper=45)
        s=s.cut(v.cut(a).cut(b))
    s=s.cut(W(Z_G).center(0,YC).rect(2*IN,2*IN).extrude(50).edges('|Z').fillet(1.2))
    h=cq.Workplane('XY')
    pts=[tuple(q) for q in POS]
    holes=W(Z_CAS-1).pushPoints(pts).circle(HOLE/2).extrude(GUIDE+2)
    s=s.cut(holes)
    ch=W(Z_G-.5).pushPoints(pts).circle(HOLE/2).extrude(.6,taper=-45); s=s.cut(ch)
    ch=W(Z_CAS+.4).pushPoints(pts).circle(HOLE/2).extrude(-.5,taper=-45); s=s.cut(ch)
    s=s.cut(cyl(6.15,Z_CAS-1,36.2)).cut(W(Z_CAS).circle(6.8).workplane(offset=.65).circle(6.15).loft())
    for sx in(-1,1): s=s.cut(cyl(4.35,Z_CAS-1,33.8,sx*PIL[0],PIL[1]))
    t=cq.Workplane('XZ').workplane(offset=-(YC-OUT)-.0).text('RELIEFON',9,-.7,combine=False,kind='bold',font='DejaVu Sans').translate((0,0,46.5))
    s=s.cut(t)
    if ids:
        for k in range(49):
            i,j=divmod(k,7); c=CEN[k]; o=c-POS[k]; u=o/(np.hypot(*o)+1e-9); q=POS[k]+u*5.3 if np.hypot(*o)>.5 else POS[k]+np.array([0,-5.3])
            q=np.clip(q,c-5.2,c+5.2)
            if np.hypot(*(q-POS[k]))<4.6: q=POS[k]+(q-POS[k])/np.hypot(*(q-POS[k]))*4.8
            s=s.cut(text(f'{"ABCDEFG"[i]}{j+1}',2.9,Z_G-.5,1,*q))
    return s
# ---------------------------------------------------------------- Kurbelrad (Einbaulage)
def kurbel():
    tz=math.pi-math.pi/ZP+CA*(1+ZD/ZP)
    g=gear2d(ZP,M,tz).extrude(25.6-12.6).translate((0,0,12.6))
    f=cyl(31,25.5,32.5).faces('>Z').edges().chamfer(.8).faces('<Z').edges().chamfer(1.2)
    for i in range(24):
        a=2*math.pi*i/24; f=f.cut(cyl(2.4,20,40,32.3*math.cos(a),32.3*math.sin(a)))
    s=g.union(f).cut(cyl(5.25,10,28.6)).cut(W(12.6).circle(5.9).workplane(offset=.65).circle(5.25).loft())
    s=s.cut(W(28.5).center(0,-19).circle(6).workplane(offset=4).circle(9.8).loft())
    s=s.cut(text('1 x DREHEN',4.2,32,1,0,7)).cut(text('= 1 BILD',4.2,32,1,0,0))
    return s.translate((CX,CY,0))
# ---------------------------------------------------------------- Pixelstift k in Einbaulage bei Hoehe h=0
def stift(k,ids=True,split=False):
    c=CEN[k]; q=POS[k]; al=math.atan2(q[1],q[0])
    head=W(Z_H).center(*c).rect(HEAD,HEAD).extrude(HEAD_H).edges('|Z').fillet(.9).faces('>Z').edges().chamfer(.5)
    st=cyl(STEM/2,Z_CAS,Z_H+.5,*q).faces('<Z').edges().chamfer(.4)
    # Klinge: Bogenstueck der eigenen Rille, so breit wie der Schaft (fuehrt sich unten in der Bohrung)
    a=BL_L/2; r=.6; q2=r*math.sin(math.pi/4); rr=math.hypot(*q); H=Z_CAS-Z0+.6
    pr=(cq.Workplane('XZ').moveTo(-q2,r-q2).threePointArc((0,0),(q2,r-q2)).lineTo(a+.2,r-q2+a+.2-q2).lineTo(a+.2,H).lineTo(-a-.2,H).lineTo(-a-.2,r-q2+a+.2-q2).close().extrude(3,both=True))
    # Querschnitt radial: Spitze 0,3 mm angefast -> zentriert sich in der Rille
    f=.3; t=BL_T/2
    rad=cq.Workplane('XZ').polyline([(rr-t+f,0),(rr+t-f,0),(rr+t,f*2),(rr+t,H),(rr-t,H),(rr-t,f*2)]).close().revolve(360,(0,0,0),(0,1,0))
    bl=pr.rotate((0,0,0),(0,0,1),90).translate((rr,0,0)).intersect(cyl(a,0,H,rr,0)).intersect(rad).rotate((0,0,0),(0,0,1),math.degrees(al)).translate((0,0,Z0))
    if split: return head,st.union(bl)
    s=head.union(st).union(bl)
    if ids:
        i,j=divmod(k,7); o=c-q; u=o/(np.hypot(*o)+1e-9) if np.hypot(*o)>.5 else np.array([0,-1.]); t=np.clip(q+u*5.3,c-5.0,c+5.0)
        if np.hypot(*(t-q))<4.6: t=q+(t-q)/np.hypot(*(t-q))*4.8
        s=s.cut(text(f'{"ABCDEFG"[i]}{j+1}',2.9,Z_H-.1,.6,*t,mirror=True))
    return s
if __name__=='__main__':
    import time; t=time.time(); w=sys.argv[1]
    if w=='stifte':
        a=int(sys.argv[2]); 
        for k in range(a,49,3): 
            s=stift(k); assert s.val().isValid() and s.solids().size()==1,k; s.val().exportBrep(f'p_stift_{k:02d}.brep')
        print('stifte',a,'ok',s.val().Volume(),time.time()-t)
    else:
        s=platte(w[7:]) if w.startswith('platte_') else globals()[w]()
        v=s.combine() if s.solids().size()>1 else s; bb=s.val().BoundingBox()
        print(w,'solids',s.solids().size(),'valid',all(q.isValid() for q in s.vals()),'vol cm3 %.1f'%(sum(q.Volume() for q in s.solids().vals())/1000),'bbox %.1f %.1f %.1f'%(bb.xlen,bb.ylen,bb.zlen),'t %.0f'%(time.time()-t))
        s.solids().val().exportBrep(f'p_{w}.brep')
