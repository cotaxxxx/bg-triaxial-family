# R and S_ij on the whole sphere |q|=1 (float)
from own_rim import *
import itertools
from concurrent.futures import ProcessPoolExecutor
def sph(q,L,nm=60,nf=300):
    q=np.array(q,float); L=np.array(L,float); A=L**2; M=1/A
    e2=np.cross(q,[0,0,1.]) if abs(q[2])<.9 else np.cross(q,[1.,0,0]); e2/=np.linalg.norm(e2); e3=np.cross(q,e2)
    mu,w,ph=grid(nm,nf); rt=np.sqrt(1-mu*mu)
    ws=[-mu*q[i]+rt*np.cos(ph)*e2[i]+rt*np.sin(ph)*e3[i] for i in range(3)]; xi=[q[i]+2*mu*ws[i] for i in range(3)]
    P=sum(A[i]*ws[i]**2 for i in range(3)); N2=sum(M[i]*xi[i]**2 for i in range(3))
    g=mu/np.sqrt(P*N2); f,G,Gd=fG(g); W=w*mu; Mq=sum(M[i]*xi[i]*q[i] for i in range(3))
    R=(W*((G-f)*Mq+mu*mu/P*G)).sum(); S={}
    for i,j in ((0,1),(0,2),(1,2)):
        AA=A[i]*A[j]; om=AA*ws[i]*ws[j]/P-xi[i]*xi[j]/N2
        D=(W*((Gd+G)*Mq*om+(mu*mu/P)*(2*G+Gd)*AA*ws[i]*ws[j]/P-g*g*Gd*xi[i]*xi[j]+(G-f)*(xi[i]*q[j]+xi[j]*q[i]))).sum()
        S[i,j]=D/(2*q[i]*q[j])
    return R,S
def one(a):
    y,z=a; out=[]
    for th in (.05,.3,.6,.9,1.2,1.5):
        for b in (.05,.4,.8,1.2,1.52):
            q=[np.sin(th)*np.cos(b),np.sin(th)*np.sin(b),np.cos(th)]
            R,S=sph(q,(1,y,z),60,int(max(160,24*z/y))); out.append((y,z,th,b,R,S[0,1],S[0,2],S[1,2]))
    return out
if __name__=="__main__":
    print("check",parts(.7,.6,2.)[2:],parts(.7,.6,2.)[3]/np.sin(1.4),sph([np.cos(.7),np.sin(.7),1e-9],(1,.6,2.))) 
    ys=[.3125,.4,.5,.65,.8,.95]; zs=[1.05,1.5,2.1,2.5,3.2,4.2,5,6]
    with ProcessPoolExecutor(4) as ex: r=[v for o in ex.map(one,itertools.product(ys,zs)) for v in o]
    r=np.array(r)
    for k,n in ((5,"Sxy"),(6,"Sxz"),(7,"Syz")): print(n,r[:,k].min(),r[:,k].max(),"at",r[r[:,k].argmax()][:4])
    print("R near z-tip min",r[r[:,2]==.05][:,4].min())
