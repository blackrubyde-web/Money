"""Rillen-Zuordnung: jedem der 49 Pixel eine eigene Spur (Radius) geben."""
import numpy as np, json
from scipy.optimize import linear_sum_assignment as lsa
from multiprocessing import Pool
R_IN=17.0; R_OUT=120.9; STEM=4.4; HOLE=4.9
def solve(P,yc,p,xc=0.0,rounds=0):
    n=int((R_OUT-R_IN)/p); t=R_IN+p/2+p*np.arange(n)
    X,Y=np.meshgrid((np.arange(7)-3)*P+xc,(3-np.arange(7))*P+yc)   # row 0 = hinten/oben
    c=np.c_[X.ravel(),Y.ravel()]; r=np.hypot(*c.T)
    D=t[None]-r[:,None]; C=np.abs(D)**4; i,j=lsa(C); d=D[i,j]
    pos=c*(t[j]/r)[:,None]
    off=pos-c
    box=np.abs(off).max()
    dd=np.hypot(*(pos[:,None]-pos[None]).transpose(2,0,1)); np.fill_diagonal(dd,99)
    return dict(P=P,yc=yc,p=p,n=n,t=t,trk=j,pos=pos,c=c,off=off,box=box,web=dd.min()-HOLE,maxd=np.abs(d).max())
def f(a):
    s=solve(*a); lim=a[0]/2-.25-STEM/2-.4
    return (min(lim-s['box'],s['web']-1.2),)+a+(s['box'],lim,s['web'])
if __name__=='__main__':
    A=[(P,yc,p,xc) for p in(1.8,1.85,1.9,1.95,2.0) for P in np.arange(13,15.1,.25) for yc in np.arange(54,72,.25) for xc in (0,)]
    with Pool(4) as q: o=q.map(f,A,50)
    for p in (1.8,1.85,1.9,1.95,2.0):
        for b in sorted([b for b in o if b[3]==p],reverse=True)[:2]: print([round(float(v),2) for v in b])
