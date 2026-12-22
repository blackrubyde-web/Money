"""Filme: 8 Bilder, 7x7, Zeichen 0-9 = Hoehe (9 -> 8 mm). Zeile 0 = hinten."""
import numpy as np, math
from params import *
def B(s): return np.array([[int(c) for c in l] for l in s.split()],float)/9*LIFT
Y=B("9900099 9900099 0990990 0099900 0009000 0009000 0009000")
A=B("0099900 0990990 9900099 9900099 9999999 9900099 9900099")
L1=B("9900000 9900000 9900000 9900000 9900000 9999999 9999999")
L2=B("0000033 0000033 0000033 0000033 0000033 9999999 9999999")
L2=B("6600000 6600000 6600000 6600000 6600000 9999999 9999999")
HEART=B("0660660 6886886 6899986 6899986 0689860 0068600 0006000")
SMILE=B("0444440 4444444 4994994 4444444 4944494 4499944 0444440")
BANG=B("0009000 0009000 0009000 0009000 0009000 0000000 0009000")
PYR=np.array([[LIFT*(1-max(abs(i-3),abs(j-3))/3) for j in range(7)] for i in range(7)])
GHOST=B("0077700 0777770 7097097 7077077 7777777 7777777 7070707")
DIAM=B("0000000 0567650 5679765 0567650 0056500 0005000 0000000")
CROWN=B("0000000 9009009 9009009 9909099 9999999 6666666 9999999")
BOLT=B("0000990 0009900 0099000 0999990 0009900 0099000 0990000")
SPIR=B("9876543 0000002 5432101 6000100 7001200 8000000 9999999")
SPIR=B("1234567 0000008 7654008 8003008 9002108 9000009 9999999")
ROCKET=B("0009000 0098900 0098900 0098900 0998990 9998999 0903090")
DOME=np.array([[LIFT*math.sqrt(max(0,1-((i-3)**2+(j-3)**2)/13)) for j in range(7)] for i in range(7)])
RING=B("0077700 0799970 7900097 7900097 7900097 0799970 0077700")
FILMS={'YALLA':[Y,A,L1,L2,A,BANG,HEART,SMILE],'ARCADE':[GHOST,ROCKET,BOLT,CROWN,DIAM,SPIR,RING,DOME]}
# Eigener Film aus dem Plattenstudio (JSON, 8 x 49 Stufen zu 0,2 mm)
import os,json as _j
if os.path.exists('film.json'): FILMS['EIGEN']=[np.array(b,float).reshape(7,7)*.2 for b in _j.load(open('film.json'))['bilder']]
# --- Bewegungsprofil: Trapezgeschwindigkeit, C1 ---
BLEND=.12
def s_tr(u):
    """0..1 -> 0..1, max. Steigung 1/(1-BLEND)"""
    u=np.clip(u,0,1); b=BLEND; v=1/(1-b)
    return np.where(u<b,v*u*u/(2*b),np.where(u>1-b,1-v*(1-u)**2/(2*b),v*(u-b/2)))
class Frames:
    """Profil H(theta_deg) einer Rille; Bild i sitzt bei a0+45i."""
    def __init__(s,H,a0,r):
        s.H=np.array(H,float); s.a0=a0; s.r=r
        s.H=s.limit(np.round(s.H/.2)*.2)
        s.w=[]
        for i in range(NF):
            d=abs(s.H[(i+1)%NF]-s.H[i]); need=math.degrees(d/(1-BLEND)/SLOPE/r)
            s.w.append(min(STEP-.5,max(36.0,need)) if d>1e-9 else 0)
    def limit(s,H):
        # innerste Rillen: zu grosse Spruenge symmetrisch stauchen, bis die Rampe <= SLOPE bleibt
        dm=SLOPE*s.r*math.radians(STEP-.5)*(1-BLEND)
        for _ in range(200):
            c=False
            for i in range(NF):
                j=(i+1)%NF; d=H[j]-H[i]
                if abs(d)>dm+1e-6: e=(abs(d)-dm)/2*np.sign(d); H[i]+=e; H[j]-=e; c=True
            if not c: break
        return H
    def brk(s):
        o=[]
        for i,w in enumerate(s.w):
            c=s.a0+STEP*(i+.5)
            if w: o+=[c-w/2,c-w/2+BLEND*w,c+w/2-BLEND*w,c+w/2]
            else: o.append(c)
        return sorted(x%360 for x in o)
    def __call__(s,t):
        t=np.asarray(t,float); u=(t-s.a0)%360/STEP; i=np.floor(u).astype(int)%NF; f=(u-np.floor(u)-.5)*STEP
        w=np.array(s.w)[i]; a=s.H[i]; b=s.H[(i+1)%NF]
        return a+(b-a)*np.where(w>0,s_tr(f/np.where(w>0,w,1)+.5),0)
    def const(s,t0,t1):
        m=(t0+t1)/2; return abs(float(s(m))-float(s(t0+1e-7)))<1e-9 and abs(float(s(m))-float(s(t1-1e-7)))<1e-9
class Const:
    def __init__(s,h): s.h=h
    def brk(s): return [0.,120.,240.]
    def __call__(s,t): return np.full(np.shape(t),s.h,float)
    def const(s,*a): return True
class Wave:
    """OZEAN: stehende + laufende Welle; f(theta) harmonisch mit Steigungsgrenze"""
    def __init__(s,harm,r): s.harm=harm; s.r=r     # Liste (n,amp,phase_deg)
    def brk(s): return [i*15. for i in range(24)]
    def __call__(s,t):
        t=np.radians(np.asarray(t,float)); v=LIFT/2
        for n,a,p in s.harm: v=v+a*np.cos(n*t-p)
        return v
    def const(s,*a): return False
def profiles(name):
    pr=[Const(0.) for _ in range(N)]
    for k in range(49):
        r=RT[TRK[k]]; al=math.degrees(math.atan2(POS[k][1],POS[k][0])); i,j=divmod(k,7)
        if name=='OZEAN':
            # Kreiswelle aus der Bildmitte, 3 Perioden/Umdrehung; h=4+3.9cos(3*phi - kd)
            d=math.hypot(i-3,j-3); amp=min(3.9,SLOPE*r/3)
            pr[TRK[k]]=Wave([(3,amp,3*math.radians(al)+d*1.25)],r)
        else:
            pr[TRK[k]]=Frames([F[i,j] for F in FILMS[name]],al,r)
    return pr
def frame_heights(name,phi):
    """Hoehen 7x7 wenn Platte um -phi gedreht ist (phi=45i -> Bild i)"""
    pr=profiles(name); o=np.zeros(49)
    for k in range(49):
        al=math.degrees(math.atan2(POS[k][1],POS[k][0])); o[k]=pr[TRK[k]](al+phi)
    return o.reshape(7,7)
if __name__=='__main__':
    for n in ('YALLA','ARCADE','OZEAN'):
        mx=0
        for t,p in enumerate(profiles(n)):
            th=np.linspace(0,360,7201); h=p(th); mx=max(mx,(np.abs(np.diff(h))/(np.radians(.05)*RT[t])).max())
        print(n,'max Steigung',round(mx,3),'Winkel',round(math.degrees(math.atan(mx)),1))
        if n!='OZEAN':
            e=max(abs(frame_heights(n,45*i)-np.round(F/.2)*.2).max() for i,F in enumerate(FILMS[n])); print('  Bildfehler max',e)
