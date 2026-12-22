"""Waagrechte Decken ueber Luft: Flaechen nach unten, nicht auf dem Bett; groesste freie Brueckenweite je Hoehe"""
import trimesh,numpy as np,sys
from shapely.ops import unary_union
from shapely.geometry import Polygon
for n in sys.argv[1:]:
    m=trimesh.load(f'stl/druck_{n}.stl'); m.apply_translation([0,0,-m.bounds[0,2]])
    f=(m.face_normals[:,2]<-.8)&(m.triangles_center[:,2]>.3); z=np.round(m.triangles_center[:,2],1)
    for h in np.unique(z[f]):
        i=f&(z==h); a=m.area_faces[i].sum()
        if a<15: continue
        u=unary_union([Polygon(t[:,:2]).buffer(.005) for t in m.triangles[i]]); lo=0;hi=60
        while hi-lo>.1:
            c=(lo+hi)/2
            if u.buffer(-c).is_empty: hi=c
            else: lo=c
        print(n,'z',h,'Flaeche',round(a),'mm2, Brueckenweite',round(2*lo,1),'mm')
