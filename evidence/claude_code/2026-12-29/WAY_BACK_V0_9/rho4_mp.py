"""d>=4, two or more short axes r, C_i=0: sign of the net reciprocal part N at small r (30 digits), against the expansion
 N = c r^2 ln(1/r^2) + O(r^2), c = 2/(R(R+1)W_i) for d=4, c = 1/(R W_i) for d>=5, R -> d^2-1, W_i -> 2(2+R)/(3(1+R)^2)."""
import sys, mpmath as mp
mp.mp.dps=30
d=int(sys.argv[1]); k=d-2
def I(num,l2,mult,extra=0):
    # int_0^inf  e^x  prod (1+q y)^(-m/2) * (num y/(1+num y))^extra (1+y)^(-3/2) dy, y=e^x
    f=lambda x:(lambda y:y*(1+y)**mp.mpf(-1.5)*mp.fprod((1+q*y)**(-mp.mpf(m)/2) for q,m in zip(l2,mult))*((num*y/(1+num*y)) if extra else 1))(mp.e**x)
    return mp.quad(f,[-90,-60,-40]+list(range(-30,46,5))+[60,90])
def shares(r,R):   # (short,i,long) shares, multiplicity (k,1,1)
    sh=lambda x,L,m:I(1,[(z/x)**2 for z in L],m)/2
    L=[r,mp.mpf(1),R]
    return [sh(r,L,(k-1,1,1)),sh(1,L,(k,0,1)),sh(R,L,(k,1,0))]
def run(r):
    r=mp.mpf(r); R=mp.findroot(lambda R:shares(r,R)[1]-mp.mpf(1)/d**2,(d*d-1,d*d-1-mp.mpf('.1')),tol=1e-36)
    p=shares(r,R); q=shares(1/r,1/R); l2,m=[r*r,1,R*R],(k,0,1)
    W=[I(n,l2,m,1) for n in (r*r,mp.mpf(1),R*R)]; w=[z/W[1] for z in W]
    G=k*w[0]*(p[0]-p[1])+w[2]*(p[2]-p[1]); N=k*w[0]*(q[0]-q[1])+w[2]*(q[2]-q[1])
    return R,G,N,r*r*mp.log(1/r**2)
R0=mp.mpf(d*d-1); Wi=2*(2+R0)/(3*(1+R0)**2); c=(2/(R0*(R0+1)*Wi) if d==4 else 1/(R0*Wi)); print(f'd={d} predicted c =',mp.nstr(c,8)); prev=None
for r in sys.argv[2:]:
    R,G,N,u=run(r); cur=(N/mp.mpf(r)**2,mp.log(1/mp.mpf(r)**2)); sl=(cur[0]-prev[0])/(cur[1]-prev[1]) if prev else mp.nan; prev=cur
    print(f' r={r} R={mp.nstr(R,8)} gain={mp.nstr(G,8)} N={mp.nstr(N,8)} threshold rho={mp.nstr(G/N,8)} slope of N/r^2 in ln(1/r^2)={mp.nstr(sl,8)}',flush=True)
