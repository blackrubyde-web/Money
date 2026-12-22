"""RELIEFON - alle Hauptmasse in mm. Z=0 = Tisch, +Y = hinten."""
import math
from layout import solve
P=14.5; YC=63.4; TP=1.9                    # Pixelraster, Feldmitte, Rillenabstand
L=solve(P,YC,TP); N=L['n']; R0=17.0        # Rillen 0..N-1, Innenkante R0
TRK=L['trk']; POS=L['pos']; CEN=L['c']; RT=L['t']
LIFT=8.0; NF=8; STEP=360/NF
# Zahnrad
M=1.54; ZD=160; ZP=20; PA=20; BACK=.30
RP=M*ZD/2; RPP=M*ZP/2; CD=RP+RPP; CA=math.radians(-35); CX,CY=CD*math.cos(CA),CD*math.sin(CA)
# Hoehen
Z_SLAB=10; Z_DISC=13; FLOOR=3; Z0=Z_DISC+FLOOR; Z_CAS=25; GUIDE=27; Z_G=Z_CAS+GUIDE
HEAD_GAP=.6; HEAD_H=10.4; Z_H=Z_G+HEAD_GAP; Z_TOP=Z_H+HEAD_H
RIM_H=5.0; HUB_H=4.0                       # Hoehen ueber Rillengrund
BORE=13.2; SPIN=13.0
R_END=R0+N*TP; R_RIM=121.0
STEM=4.4; HOLE=4.9; HEAD=14.1; BL_T=1.2; BL_L=4.3
SLOPE=.45                                   # max. Rampensteigung (24,2 Grad)
PIL=(76.0,112.0)
# Bildraste
R_POST=96.0; D_POST=4.0; R_WALL=97.2; R_GIN=92.0; NOTCH=.9; PRE=(R_POST+D_POST/2)-R_WALL
