"""Ein Stift in seiner Fuehrung ueber einer 35-Grad-Rampe (8 mm Hub), Variation Reibung/Spiel/Offset."""
import mujoco,numpy as np,math,sys
from multiprocessing import Pool
DBG=0
def sim(a):
    mu,cl,off,ang,vtip,dens=a
    ht=8.; run=ht/math.tan(math.radians(ang)); fl=10.
    # Rampenprofil: flach, hoch, flach, runter, flach  (x in mm -> m)
    k=1.0
    def box(n,cx,cz,hx,hz,cy=0,hy=5,rot=0): return f'<geom name="{n}" type="box" size="{hx*k} {hy*k} {hz*k}" pos="{cx*k} {cy*k} {cz*k}" euler="0 {rot} 0"/>'
    L=math.hypot(ht,run); 
    def ramp(n,x0,z0,x1,z1):
        a=math.atan2(z1-z0,x1-x0); l=math.hypot(x1-x0,z1-z0); th=3
        cx=(x0+x1)/2+math.sin(a)*th; cz=(z0+z1)/2-math.cos(a)*th
        return box(n,cx,cz,l/2+.02,th,rot=-math.degrees(a))
    b=run*.12; q=b*math.tan(math.radians(ang))/2; run2=run+b; X=[-60,5,5+b,5+run2-b,5+run2,5+run2+fl,5+run2+fl+b,5+2*run2+fl-b,5+2*run2+fl,95]; Zs=[0,0,q,ht-q,ht,ht,ht-q,q,0,0]
    g=''.join(ramp(f'r{i}',X[i],Zs[i],X[i+1],Zs[i+1]) for i in range(9))
    r=2.2; R=r+cl; wall=''
    for i in range(12):
        t=2*math.pi*i/12; c,s=math.cos(t),math.sin(t); d=R+2
        wall+=f'<geom type="box" contype="3" conaffinity="3" size="{2*k} {1.0*k} {13.5*k}" pos="{d*c*k} {d*s*k} {22.5*k}" euler="0 0 {math.degrees(t)}"/>'
    m_=dens
    xml=f'''<mujoco><option gravity="0 0 -9810" timestep="0.0001" integrator="implicitfast" cone="elliptic" impratio="10"/>
    <default><geom friction="{mu} 0.0001 0.0001" condim="3" solref="0.001 1" solimp="0.98 0.999 0.01"/></default>
    <worldbody>{wall}
    <body name="disc"><joint name="d" type="slide" axis="1 0 0"/>{g.replace('<geom','<geom mass="2000"')}</body>
    <body name="pin" pos="0 0 0"><freejoint/>
      <geom type="cylinder" size="{2.2*k} {13.3*k}" pos="0 0 {23.4*k}" density="{dens}"/>
      <geom type="sphere" size="{.6*k}" pos="0 0 {.6*k}" density="{dens}"/>
      <geom type="box" size="{2.12*k} {.5*k} {3.6*k}" pos="0 0 {6.2*k}" density="{dens}" contype="2" conaffinity="2"/>
      <geom type="box" size="{7*k} {7*k} {5.2*k}" pos="{off[0]*k} {off[1]*k} {41.8*k}" density="{dens}" contype="0" conaffinity="0"/>
    </body></worldbody>
    <actuator><velocity joint="d" kv="1e7"/></actuator></mujoco>'''
    M=mujoco.MjModel.from_xml_string(xml); D=mujoco.MjData(M)
    D.qpos[0]=0.0; dist=2*run2+fl+12; T=dist/vtip; n=int(T/M.opt.timestep); err=0;late=0;F=0; pk=0
    for _ in range(400): mujoco.mj_step(M,D)
    if DBG: print('settle',D.qpos,[ (M.geom(c.geom1).id,M.geom(c.geom2).id,round(c.dist,3),c.pos.round(2)) for c in D.contact[:8]])
    x0=-D.qpos[0]
    nose=[];tgt=[]
    for q in range(n):
        D.ctrl[0]=-(-1)*vtip*k*-1; mujoco.mj_step(M,D)
        if DBG and q%1500==0: print(q,D.qpos.round(3),[(int(c.geom1),int(c.geom2),round(float(c.dist),3),c.pos.round(1).tolist()) for c in D.contact[:6]])
        if q%20==0:
            xr=-D.qpos[0]/k+D.qpos[1]/k; h=np.interp(xr,X,Zs) if True else 0
            nose.append((xr,D.qpos[3]/k)); tgt.append(np.interp(xr,X,Zs)); F=max(F,abs(D.actuator_force[0]))
    nose=np.array(nose); tgt=np.array(tgt); e=nose[:,1]-tgt
    return a,round(float(nose[:,1].max()),2),round(float(e.max()),2),round(float(e[-1]),2),round(float(np.abs(D.qpos[4:6]).max()),3),round(F/1000,1),round(float(nose[-1,0]),1)
if __name__=='__main__':
    A=[(mu,cl,off,24.2,60.,1.24e-3) for mu in(.3,.4,.5) for cl in(.12,.25,.35) for off in((0,0),(3.2,0),(-3.2,0),(0,3.2))]
    A+=[(.6,.25,(3.2,0),24.2,60.,1.24e-3)]
    with Pool(4) as p:
        for a,h,emax,eend,tilt,F,x in p.imap(sim,A):
            print(f'mu={a[0]} Spiel={a[1]} Offset={a[2]} Rampe={a[3]}  Hub={h}  max.Nachhinken={emax}  Endfehler={eend}  Kraft={F} mN  xEnd={x}',flush=True)
