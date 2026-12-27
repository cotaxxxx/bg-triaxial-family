import sys,json,random,time
from fractions import Fraction as F
import flint; from flint import arb,acb,fmpq,ctx
ctx.prec=160
# --- independent rigorous enclosure from the request's own formula (acb.integral), theta form away from the ends handled by S,R derived here
def SR(t):   # t=tau, acb/arb; own closed forms via atan with series near 0
    if abs(t).upper()<arb("0.02"):
        s=acb(0);r=acb(0);p=acb(1);N=40
        for k in range(N): s+=p/(2*k+1); r+=p/(2*k+3); p*=-t
        e=(abs(p)/(1-abs(t))).upper(); er=arb(0,e); b=acb(er,er); return s+b,r+b
    q=t.sqrt(); s=q.atan()/q; return s,(1-s)/t
def f(mu,lam,case,ana):
    X=mu*mu if case=='ax' else (1-mu*mu)/2; L=lam*lam; l=L if case=='ax' else 1
    a=1-mu*mu+L*mu*mu; t=(lam-1/lam)**2*mu*mu*(1-mu*mu)
    S,R=SR(t); q=l/a
    p2=X*(q-1)**2; m=-X-q+2*l*l*X/(a*a); x=X*(q-1)
    return 2*R*p2-2*S*(p2+m)+4*S*x
def forig(mu,lam,case):  # literal formula of the request
    X=mu*mu if case=='ax' else (1-mu*mu)/2; L=lam*lam; l=L if case=='ax' else 1
    a=1-mu*mu+L*mu*mu; th=(abs(lam-1/lam)*mu*(1-mu*mu).sqrt()).atan(); g=th.cos(); s=th.sin()
    P=2*th/s; Q=2*(1-th*g/s)/s**2; p2=X*(l/a-1)**2; m=-X-l/a+2*l*l*X/a**2; x=X*(l/a-1)
    return Q*g*g*p2-P*g*(p2+m)+2*P*g*x
random.seed(5); worst=0
for _ in range(400):
    c=random.choice(['ax','eq']); lam=arb(random.uniform(.3125,.99) if c=='ax' else random.uniform(1.01,6)); mu=arb(random.uniform(.05,.95))
    worst=max(worst,float(abs(forig(mu,lam,c)-f(acb(mu),acb(lam),c,0).real).upper()))
print('request formula vs S/R form, max diff',worst)
def A(lam,c): # Gauss-free: acb.integral, rigorous
    lam=acb(lam)
    return acb.integral(lambda z,_:f(z,lam,c,_),0,1,rel_tol=arb(2)**-90,abs_tol=arb(2)**-90).real
for c in('ax','eq'):
    J=json.load(open(f'/tmp/gt_audit_ge/result_{c}.json'))['roots'][0]['exact']; lo,hi=[arb(fmpq(int(v.split('/')[0]),int(v.split('/')[1]))) for v in J]
    a,b=A(lo,c),A(hi,c); print(c,'A(lo)',a.str(6),'A(hi)',b.str(6),'strict opposite signs:',bool((a>0 and b<0)or(a<0 and b>0)))
    # uniqueness of the zero elsewhere: signs of A on fine points only (non-rigorous scan)
    L=[(.3125+.6875*k/60) if c=='ax' else 1+5*k/60 for k in range(61)]; s=[1 if A(arb(x),c)>0 else -1 for x in L]; print('sign changes on 61 points',sum(s[i]!=s[i+1] for i in range(60)))
print('A(1)',A(arb(1),'ax').str(12),A(arb(1),'eq').str(12))
