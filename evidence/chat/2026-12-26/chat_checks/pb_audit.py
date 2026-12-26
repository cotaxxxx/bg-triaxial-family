"""Audit of the Proposition P pilot bundle cdc9d1d.  Own code; the bundle is read, never run.
(1) the recorded development intervals of C+R and C-R against C and R.  (2) time of the mixed quotient from the recorded probes.
(3) float estimate of the smallest angular width that the stated panel rule can give at the 12 registered points."""
import json,numpy as np
from fractions import Fraction as F
D='/home/claude/pb/evidence/astra/2026-12-26/PROPOSITION_P_PILOT/dev/'
T=[json.loads(l) for l in open(D+'trials.jsonl')]
m={}
for x in T:
    if x.get('c1'): a,b=[float(F(v)) for v in x['interval']];m[x['label']]=(a+b)/2;print(x['label'],'midpoint %.4f'%m[x['label']],'cpu %.2f'%x['cpu_wall'][0])
print('C+R midpoint minus C midpoint: %.4f ; C minus (C-R): %.4f ; R itself: %.4f'%(m['C+R']-m['C'],m['C']-m['C-R'],m['R']))
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
x,w=np.polynomial.legendre.leggauss(60);th=(x+1)*np.pi/2;ph=(np.arange(64)+.5)*2*np.pi/64
s,t,r,ww=(float(F(v)) for v in('25881/25600','25881/25600','1541/5120','1027/3072'));s=(1.01+s)/2 if s!=1.01 else s
s=t=1.01+1/2048;r=.3+1/2048;ww=1/3+1/2048
def E(r):
    L=np.array([1,s,s*t]);b=np.arctan(ww);q=r*np.array([np.cos(b),np.sin(b),0]);z=np.stack([np.sin(th)[:,None]*np.cos(ph),np.sin(th)[:,None]*np.sin(ph),np.cos(th)[:,None]*np.ones(64)],-1)
    v=z-q;Z=L*v;n=z/L;k=(z*v).sum(-1);g=np.clip(k/np.linalg.norm(Z,axis=-1)/np.linalg.norm(n,axis=-1),0,1);W=(w*np.sin(th)*np.pi/4)[:,None]/64
    return (W*k*np.arccos(g)**2).sum()
print('own values at the box centre: E/r = %.4f, (dE/dr)/r = %.4f'%(E(r)/r,(E(r+1e-4)-E(r-1e-4))/2e-4/r))
P=[json.loads(l) for l in open(D+'probes.jsonl')][:3];c=[p['cpu_wall'][0] for p in P];print('mixed quotient, q=6: one of 16 cells value %.2f s, one auxiliary derivative %.2f s -> 16*(value+2 derivatives) = %.0f s, limit 10 s'%(c[0],c[1],16*(c[0]+2*c[1])))
r0=P[0]['raw'];e=8*(float(F(r0['mx'][1]))+float(F(r0['my'][1])));print('same cell: angular full width q=6 %.2f, q=10 %.4f, q=14 %.6f ; line 0.0156'%tuple(2*e/4**q for q in(6,10,14)))
# (3)
rn=[0,2**-20,.25,.5,.75,15/16,1];wn=[0,1/16,.25,.5,.75,1]
rows=[((3,7),(5,0),'+++-'),((3,7),(5,3),'+++m'),((3,7),(3,2),'++mm'),((0,1),(5,0),'-m+-'),((0,5),(1,0),'-mmm'),((0,0),(3,0),'m-mm')]
def B(L,i,r,z,c,sn,cp,sp,mix=None):
    j=1-i;ca=1/np.sqrt(1+z*z);sa=z*ca;zi=c;zj=sn*cp;z3=sn*sp
    if mix is None:
        v=[0,0,0];xi=[0,0,0];xi[i]=ca*zi-sa*zj;xi[j]=sa*zi+ca*zj;xi[2]=z3;v[i]=ca*(zi-r)-sa*zj;v[j]=sa*(zi-r)+ca*zj;v[2]=z3;k=1-zi*r
    else:
        xi=[0,0,z3];xi[i]=zi;xi[j]=zj;v=[xi[0]-mix[0],xi[1]-mix[1],z3];k=1-xi[0]*mix[0]-xi[1]*mix[1]
    V=[L[q]*v[q] for q in range(3)];U=[xi[q]/L[q] for q in range(3)];D2=V[0]**2+V[1]**2+V[2]**2;S2=U[0]**2+U[1]**2+U[2]**2
    g=k/np.sqrt(D2)/np.sqrt(S2);u=1-g;a=np.arccos(g);P0=np.where(abs(u)<1e-6,2-(2/3)*u*-1,2*a/np.sqrt(1-g*g))
    return k*g*P0*(V[0]*V[1]/D2-U[0]*U[1]/S2),D2,S2,u
def major(f,p,off):
    (a0,a1),(b0,b1)=p;tt=np.linspace(0,2*np.pi,16,endpoint=False)
    el=lambda a,b:(a+b)/2+(b-a)/2*(1.25*np.cos(tt)+.75j*np.sin(tt));re=lambda a,b:np.linspace(a,b,5)
    out=[]
    for d in(0,1):
        X=np.meshgrid(el(a0,a1) if d==0 else re(a0,a1),el(b0,b1) if d==1 else re(b0,b1),indexing='ij')
        th=off+(np.pi-off)*X[0];ph=np.pi*X[1];val,D2,S2,u=f(np.cos(th),np.sin(th),np.cos(ph),np.sin(ph))
        ok=(np.real(D2)>0).all() and (np.real(S2)>0).all() and abs(u).max()<=1.5
        out.append(abs(val*np.sin(th)).max() if ok else None)
    return out
for (j,l),(k,mm),pt in rows:
    lo=[1+.55*j,1+.625*l,rn[k],wn[mm]];hi=[1+.55*(j+1),1+.625*(l+1),rn[k+1],wn[mm+1]];s,t,r,ww=[{'-':a,'+':b,'m':(a+b)/2}[c] for a,b,c in zip(lo,hi,pt)]
    L=[1,s,s*t]
    for i in(0,1):
        off=2*np.arcsin(1/128) if k==5 else 0;h=1e-4
        if k==1:
            b=np.arctan(ww);q=[0,0];q[i]=r*np.cos(b)*.5;q[1-i]=r*np.sin(b)*.5;H=1e-3
            def f(c,sn,cp,sp):
                g=lambda a,b:B(L,i,r,0,c,sn,cp,sp,(q[0]+a*H,q[1]+b*H));z=g(0,0);return ((g(1,1)[0]-g(1,-1)[0]-g(-1,1)[0]+g(-1,-1)[0])/(4*H*H),)+z[1:]
        elif mm==0:
            z0=ww*.5
            def f(c,sn,cp,sp):
                z=B(L,i,r,z0,c,sn,cp,sp);return ((1+ww*ww)/r**2*(B(L,i,r,z0+h,c,sn,cp,sp)[0]-B(L,i,r,z0-h,c,sn,cp,sp)[0])/(2*h),)+z[1:]
        else:
            def f(c,sn,cp,sp):
                z=B(L,i,r,ww,c,sn,cp,sp);return ((1+ww*ww)/(r*r*ww)*z[0],)+z[1:]
        st=[((a/8,(a+1)/8),(b/8,(b+1)/8)) for a in range(8) for b in range(8)];n=0;tot=0.
        with np.errstate(all='ignore'):
            while st:
                p=st.pop();a,b=major(f,p,off)
                if a is None or b is None:
                    dA,dB=p[0][1]-p[0][0],p[1][1]-p[1][0];q=0 if a is None and (b is not None or dA>=dB) else 1
                    if min(dA,dB)<2**-9: n+=1;continue
                    u,v=p[q];mi=(u+v)/2
                    for y in((u,mi),(mi,v)): z=list(p);z[q]=y;st.append(tuple(z))
                    continue
                n+=1;tot+=(p[0][1]-p[0][0])*(p[1][1]-p[1][0])*(a+b)
        tot*=(np.pi-off)/2
        print((j,l),(k,mm),'axis',i+1,'panels',n,'full angular width q=6 %.3g  q=10 %.3g  q=14 %.3g  q=16 %.3g'%tuple(16*tot/4.**q for q in(6,10,14,16)),flush=True)
