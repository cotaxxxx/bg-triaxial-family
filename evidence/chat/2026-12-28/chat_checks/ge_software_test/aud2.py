import sys,json,random
from fractions import Fraction as F
from flint import arb,acb,fmpq,ctx
ctx.prec=128
nan=acb('nan')
def bad(t): # ball may meet the cut (-inf,-1]
    return (t.imag.contains(arb(0)) and not (t.real>-1))
def parts(t):
    if abs(t).upper()<arb("0.05"):
        S=R=S1=R1=acb(0);p=acb(1);N=40
        for k in range(N): S+=p/(2*k+1);R+=p/(2*k+3);S1+=(k+1)*p/(2*k+3);R1+=(k+1)*p/(2*k+5);p*=-t
        e=((abs(p))*(N+2)/(1-abs(t))**2).upper(); b=acb(arb(0,e),arb(0,e)); return S+b,R+b,S1+b,R1+b
    q=t.sqrt();S=q.atan()/q;R=(1-S)/t; return S,R,(S-1/(1+t))/(2*t),(3*R-1/(1+t))/(2*t)
def fd(mu,lam,case,ana,der):
    U=mu*mu; X=U if case=='ax' else (1-U)/2; L=lam*lam
    t=(lam-1/lam)**2*U*(1-U)
    if ana and bad(t): return nan
    S,R,S1,R1=parts(t); a=1-U+L*U; l=L if case=='ax' else acb(1); q=l/a
    B=q-X*(3*q*q-4*q+2)
    if not der: return 2*R*X*(q-1)**2+2*S*B
    dt=2*(lam-1/lam)*(1+1/L)*U*(1-U); dq=(2*lam*(1-U)/(a*a)) if case=='ax' else -2*lam*U/(a*a)
    return -2*R1*dt*X*(q-1)**2+4*R*X*(q-1)*dq-2*S1*dt*B+2*S*dq*(1-X*(6*q-4))
def I(lam,c,der=False,tol=60):
    lam=acb(lam); return acb.integral(lambda z,ana:fd(z,lam,c,ana,der),0,1,rel_tol=arb(2)**-tol,abs_tol=arb(2)**-tol,eval_limit=4000).real
def ball(a,b): return arb((a+b)/2,(b-a)/2)
# independent uniqueness: cover range by boxes with A of strict sign, or A' of strict sign
for c,lo,hi in(('ax',.3125,1.),('eq',1.,6.)):
    st=[(lo,hi)];out=[];n=0
    while st:
        a,b=st.pop();x=ball(a,b);n+=1
        v=I(x,c,tol=20)
        if v>0 or v<0: out.append((a,b,'+' if v>0 else '-'));continue
        d=I(x,c,True,tol=20)
        if d>0 or d<0: out.append((a,b,'D'+('+' if d>0 else '-')));continue
        if b-a<1e-5: out.append((a,b,'?'));continue
        m=(a+b)/2;st+=[(m,b),(a,m)]
    out.sort();seq=[];[seq.append(o[2]) for o in out if not seq or seq[-1]!=o[2]]
    D=[o for o in out if o[2][0]=='D'];print(c,'boxes',n,'pattern',seq,'derivative region',D[0][0],D[-1][1],'undecided',sum(o[2]=='?' for o in out))
    J=json.load(open(f'/tmp/gt_audit_ge/result_{c}.json'))['roots'][0]['exact'];w=[arb(fmpq(*map(int,v.split('/')))) for v in J]
    ctx.prec=200;print('  strict signs at window ends:',I(w[0],c,tol=110).str(5),I(w[1],c,tol=110).str(5));ctx.prec=128
# lemma 2,3: constants and true quadrature errors
sys.path[:0]=[sys.argv[1],'/tmp/gt_audit_ge']
import problem
import cmath,math
for c in('ax','eq'):
    cs=problem.CASES[c];r=float(cs['r']);rho=math.sqrt(r);n=cs['n'];E,Ed=problem.remainder(c)
    tail=(2+2/(4*n*n-1))/(r**n*(1-1/r)); M,dM=float(E)/tail,float(Ed)/tail
    mx=mdx=0
    for k in range(121):
        l=float(cs['lo'])+(float(cs['hi'])-float(cs['lo']))*k/120
        for j in range(180):
            z=rho*cmath.exp(2j*math.pi*j/180);mu=(z+1/z)/2
            mx=max(mx,float(abs(fd(acb(mu.real,mu.imag),acb(l),c,False,False)).mid()));mdx=max(mdx,float(abs(fd(acb(mu.real,mu.imag),acb(l),c,False,True)).mid()))
    ctx.prec=200; N=[arb.legendre_p_root(n,k,weight=True) for k in range(n//2)]; ea=ed=arb(0)
    for l in [float(cs['lo']),.41 if c=='ax' else 4.72,.7 if c=='ax' else 2.,float(cs['hi'])]:
        for der in(0,1):
            g=sum((w*fd(acb(x),acb(l),c,False,der).real for x,w in N),arb(0));e=abs(g-I(arb(l),c,bool(der),tol=110)).upper()
            if der: ed=max(ed,e)
            else: ea=max(ea,e)
    ctx.prec=128
    print(c,'M',M,'max|f| on ellipse',mx,'| dM',dM,'max',mdx,'| E',float(E),'true err',float(ea),'| Ed',float(Ed),'true',float(ed))
