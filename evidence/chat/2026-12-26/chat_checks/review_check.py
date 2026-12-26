"""Audit check of Astra's independent review of ed5c3ad: the error-budget ratios Q, and the constants of its own Lemma 3 route."""
import numpy as np, mpmath as mp
from math import log,pi,log2
Lb=lambda n:1+2*log(n)/pi
E=lambda m,rho,n:4*2**m/(rho**(n-1)*(rho-1))
nt=dict(A=(20.3,3.27,19),B=(16.4,3.27,17),G=(13.3,3.27,15),F=(12.4,3.27,15));ns=dict(A=(19.6,4.70,15),B=(17.4,4.70,14),G=(14.3,4.70,13),F=(13.4,4.70,12))
eta={('A',1):(7.1,4.67,10),('A',2.1):(11.0,2.74,18),('A',3.2):(13.9,2.34,24),('B',1):(12.6,2.76,19),('B',2.1):(13.7,2.24,25),('B',3.2):(14.7,1.89,33),('G',1):(7.9,1.60,35),('G',2.1):(10.8,1.30,72),('G',3.2):(12.4,1.20,109)}
z={('A',1):(11.4,8.33,9),('A',2.1):(14.7,5.25,13),('A',3.2):(15.1,3.38,18),('B',1):(6.7,52.4,4),('B',2.1):(11.7,2.45,22),('B',3.2):(12.3,1.75,37),('G',1):(3.5,97.5,3),('G',2.1):(8.1,2.41,20),('G',3.2):(9.8,1.78,33),('F',1):(2.7,54.5,3),('F',2.1):(7.0,2.36,18),('F',3.2):(8.3,1.75,30)}
out=[]
for a in 'ABGF':
    out.append((a,'t','-',768*E(*nt[a])));o=Lb(nt[a][2]);out.append((a,'s','-',768*o*E(*ns[a])));o*=Lb(ns[a][2])
    for s in(1,2.1,3.2):
        q=o
        if a!='F': out.append((a,'eta',s,768*q*E(*eta[a,s])));q*=Lb(eta[a,s][2])
        out.append((a,'z',s,768*q*E(*z[a,s])));q*=Lb(z[a,s][2]);
        if q>100: print('Lebesgue product over 100',a,s,q)
print('cells with Q>1:',[(a,d,s,round(q,3)) for a,d,s,q in out if q>1],'of',len(out))
mp.mp.dps=30
P=lambda g:2*mp.acos(g)/mp.sqrt(1-g*g);G=lambda g:g*P(g);Q=lambda g:g*mp.diff(G,g);gs=[mp.mpf(i)/50 for i in range(50)]
print('sup |G|,|G1|,|Q|,|Q1| <= pi, |G2| <= 2?, |Q2| <= 8:',[mp.nstr(max(abs(v) for v in map(f,gs)),6) for f in(G,lambda g:mp.diff(G,g),Q,lambda g:mp.diff(Q,g),lambda g:mp.diff(G,g,2),lambda g:mp.diff(Q,g,2))])
r=1-2.**-10;print('curvature total',float(56.6*3.2**2+159.2*3.2**3*(.5+(1-r*r)*np.arctanh(r)/(2*r))),'C_rr',pi/2*(3215/r**2+1284/r**3+181.2/r**4),'sum/s',12+33*pi+9*pi)
