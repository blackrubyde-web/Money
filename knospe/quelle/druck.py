import trimesh,numpy as np,sys,math
T=trimesh.transformations.rotation_matrix
L={'sockel':None,'rotor_1':(math.pi,[1,0,0]),'rotor_2':(math.pi,[1,0,0]),'rotor_3':(math.pi,[1,0,0]),'etage':None,'etage_oben':None,'schublade_A':None,'schublade_B':None,'gleiter_A':(math.pi/2,[1,0,0]),'gleiter_B':(math.pi/2,[1,0,0]),'deckel':(math.pi,[1,0,0]),'achse':(math.pi/2,[1,0,0])}
def hol(n):
    m=trimesh.load(f'stl/_{n}.stl')
    if L[n]: m.apply_transform(T(*L[n]))
    if n=='achse': m.apply_transform(T(math.pi/4,[0,0,1]))
    b=m.bounds; m.apply_translation([-(b[0][0]+b[1][0])/2,-(b[0][1]+b[1][1])/2,-b[0][2]]); return m
for n in L: hol(n).export(f'stl/druck_{n}.stl')
# Druckplatte: vier Schubladen einer Farbe
q=[]
for i in range(4):
    m=hol('schublade_A' if i<2 else 'schublade_B'); m.apply_transform(T(math.pi/2,[0,0,1])); m.apply_translation([(i%2-.5)*118,(i//2-.5)*78,0]); q.append(m)
trimesh.util.concatenate(q).export('stl/druck_4_schubladen.stl')
q=[]
for i in range(12): m=hol('gleiter_A' if i<6 else 'gleiter_B'); m.apply_translation([(i%4-1.5)*24,(i//4-1)*18,0]); q.append(m)
trimesh.util.concatenate(q).export('stl/druck_12_gleiter.stl')
