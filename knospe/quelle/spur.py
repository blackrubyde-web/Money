"""Wie weit kann der Zapfen in jeder Stellung radial ausweichen? (Weichen-Test an allen Kreuzungen)"""
import shapely.geometry as g,shapely.affinity as af,trimesh
from shapely.ops import unary_union
from knospe import *
for k in range(NL):
    for n,sg in(('A',1),('B',-1)):
        b=nut2d(k,n); frei=unary_union([b,af.rotate(b,180,origin=(0,0))]).buffer(.01); w=0; wo=None
        for ph in np.arange(-TOTAL,TOTAL+.1,1.):
            r=float(rad(k,sg*ph,n))
            for s in(1,-1):
                x=0
                while x<12 and frei.contains(g.Point(*pol(r+s*(x+.05),-ph)).buffer(SPUR[n][2]/2,32)): x+=.05
                if x>w: w=x; wo=(round(float(ph)),s)
        a=math.atan(math.log((RI[n]+TRAVEL)/RI[n])/math.radians(WIN))
        print('Etage',k+1,'Satz',n,'groesstes radiales Spiel mm',round(w,2),'bei',wo,'| Druckwinkel',round(math.degrees(a),1),'klemmt ab Reibwert',next(m/100 for m in range(10,120) if m/100*math.tan(a+math.atan(m/100))>=1))
p=trimesh.load('stl/_schublade_A.stl').projected([0,0,1]).polygons_full[0]
m=[af.rotate(af.translate(p,TRAVEL,0),60*a,origin=(0,0)) for a in range(6)]
print('Ueberdeckung benachbarter offener Schubladen mm2',[round(m[i].intersection(m[(i+1)%6]).area,1) for i in range(6)])
print('frei zugaenglich %',round(100*m[0].difference(g.Point(0,0).buffer(R)).area/p.area))
