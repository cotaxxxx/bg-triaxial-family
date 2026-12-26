"""Actual ragged tree of production position roots and shared interpolation."""
import numpy as np
from geometry import *
from fractions import Fraction as F
import maps
from evaluate import point_cut,point_polar
import poly5 as P

def face_names():return ['A','G','T']+['L%02d'%j for j in range(17)]+['U%02d'%j for j in range(17)]
def table_dims(plan,name):
    if name=='A':return (plan['alpha'],max(r[0] for r in plan['rows']),max(r[1] for r in plan['rows']))
    if name=='G':return (plan['alpha'],max(r[2] for r in plan['rows']),max(r[3] for r in plan['rows']))
    if name=='T':return plan['lam'],plan['eta'],plan['zT']
    if name[0]=='L':return plan['alpha'],max(r[4] for r in plan['rows'])
    return plan['lam'],plan['zU']
def sampled_rows(plan,name):
    if name=='T':return [(plan['eta'],plan['zT'])]* (plan['lam']//2)
    if name[0]=='U':return [(1,plan['zU'])]*(plan['lam']//2)
    if name=='A':return [(x[0]//2,x[1]) for x in plan['rows']]
    if name=='G':return [(x[2],x[3]) for x in plan['rows']]
    return [(1,x[4]) for x in plan['rows']]
def root_shape(plan,name,i):
    return sampled_rows(plan,name)[i]
def coordinates(gi,den,plan,name,i,j,k):
    B=maps.bounds_i(gi,den)
    if name[0] in ('A','G','L'):
        al=maps.nodes(gi,den,'A',plan['alpha'])[i]
        if name=='A':
            n,nz=plan['rows'][i][:2];kap=maps.nodes(gi,den,'K',n)[j].tanh()
        elif name=='G':
            n,nz=plan['rows'][i][2:4];kap=maps.nodes(gi,den,'G',n)[j].tanh()
        else:
            nz=plan['rows'][i][4];kap=1-aa(int(name[1:])*B['w'])
        return al,kap,maps.znodes(nz)[k],name=='L00'
    lam=maps.nodes(gi,den,'L',plan['lam'])[i]
    if name=='T':r=maps.nodes(gi,den,'T',plan['eta'])[j].tanh();nz=plan['zT']
    else:r=1-aa(int(name[1:])*B['v']);nz=plan['zU']
    return lam,r,maps.znodes(nz)[k],name=='U00'
def point(s,t,gi,den,plan,name,i,j,k):
    a,b,z,surf=coordinates(gi,den,plan,name,i,j,k)
    beta=z.acos()/2
    return (point_cut(s,t,a,b,beta,surf,id=[name,i,j,k]) if name[0] in ('A','G','L')
            else point_polar(s,t,b,a,beta,surf,id=[name,i,j,k]))
def position_coeff(plan,name,source,tick,check=False):
    """source(i,j,k) supplies exact integer sample centers, not a polynomial.
    Inner z then radius then height; mirror only exact sampled positive half.
    """
    rows=[]
    for i,(nj,nz) in enumerate(sampled_rows(plan,name)):
        a=np.empty((nj,nz),dtype=np.int64)
        for j in range(nj):
            for k in range(nz):a[j,k]=source(i,j,k)
        a=P.transform(a,1,tick,check)
        if name[0] in ('A','G','T'):
            if name=='A':a=P.mirror(a,0)
            a=P.transform(a,0,tick,check)
            if name=='A':P.even_zero(a,0,3)
        else:a=a[0]
        rows.append(a)
    X=P.mirror(P.padded(rows),0)
    X=P.transform(X,0,tick,check);P.even_zero(X,0,P.roll_error(X.ndim))
    need(X.shape==table_dims(plan,name),'position coefficient dimensions')
    return X
def total_points(plan):
    return sum(nj*nz for name in face_names() for nj,nz in sampled_rows(plan,name))
