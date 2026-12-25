import numpy as np, subprocess, itertools, re
src=open('sim6.py').read().split('out=[]')[0].replace("half=int(sys.argv[1]); ",""); exec(src)
from numpy.polynomial import chebyshev as C
rng=np.random.default_rng(3); up=[]; worst=0
def f4(q): return np.array(subprocess.run(['./f4'],input='\n'.join('%.17g %.17g %.17g'%z for z in q),capture_output=True,text=True).stdout.split(),float)
gv,gw=np.polynomial.legendre.leggauss(12); gv=(gv+1)/2; gw=gw/2
for p in itertools.product((1,2),range(4),range(8),range(4)):
    i,j,l,k=p; rs,ns=S[j]; rt,nt=T[l]; rr,nr=rad(i,j,k); a,b=k/16,(k+1)/16
    if j<3 and rng.random()>.25: continue
    s=1+11*(j+.5)/20+11/40*nodes(ns); t=1+5*(l+.5)/8+5/16*nodes(nt); x=b*nodes(nr)[:nr//2]
    q=[(ss,ss*tt,xx) if i==1 else (tt,1/ss,xx) for ss in s for tt in t for xx in x]
    V=f4(q).reshape(ns,nt,nr//2); V=np.concatenate([V,V[:,:,::-1]],2)
    A=np.einsum('ai,bj,ck,ijk->abc',dct(ns),dct(nt),radial(nr,a,b)@dct(nr),V)
    e=3/64+lam**3*3.5e-4; u=A[0,0,0]+e/6+np.abs(A).sum()-abs(A[0,0,0]); up.append((u,A[0,0,0],p))
    # direct U at a random point and at the four outer shape corners
    for y in [rng.uniform(-1,1,3),(1,1,rng.uniform(-1,1)),(1,-1,1.)]:
        ss=1+11*(j+.5)/20+11/40*y[0]; tt=1+5*(l+.5)/8+5/16*y[1]; r=(a+b)/2+(b-a)/2*y[2]
        d=.25*np.sum(gw*(1-gv**2)*f4([((ss,ss*tt) if i==1 else (tt,1/ss))+(r*v,) for v in gv]))
        worst=max(worst,abs(d-C.chebval3d(*y,A)))
up.sort(reverse=True); print(len(up),'interpolated U vs direct U, largest gap %.1e'%worst); print('upper ends nearest zero'); [print(p,'upper %.4f const %.4f'%(u,c)) for u,c,p in up[:12]]
