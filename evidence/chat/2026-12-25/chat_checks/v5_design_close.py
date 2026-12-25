"""Audit planning estimate (floats, no guarantee). Can a k=0 parent crossed by A=0 be closed under the v5 rules within depth 24?
Optimistic: rules 1 and 2 use the exact ranges of H and E (no enclosure loss); rule 3 uses the width of I4/6 fitted to the v3 ledger at q14/q16."""
import sys,json,glob,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
import numpy as np
from collections import Counter
import v5_design_quad as Q
V3,V4=sys.argv[1:3]; f=lambda x:float(F(x))
def rows(p):
    cur=[]
    for l in open(p):
        x=json.loads(l)
        if x['type']=='node': yield x,cur;cur=[]
        elif x['type'] not in('begin','end'): cur.append(x)
def fit(n):
    A=[];y=[]
    for x,cur in rows(f'{V3}/{n}_parent.jsonl'):
        b=[f(v) for v in x['box']]
        for s in cur:
            if s['type']=='stage' and s['n']>=14 and len(x['path'])>=9 and 'center_e4' in s['raw']['_integrals']:
                A.append([b[1]-b[0],b[3]-b[2],b[5]]);y.append(f(s['raw']['_integrals']['center_e4']['widths']['nodes'][1])/6);break
    c,*_=np.linalg.lstsq(np.array(A),np.array(y),rcond=None);r=np.array(A)@c;return c,len(y),float(np.max(abs(r-y)/y))
def tree(n,c,scale=(1,1,1),maxd=24):
    ax,j,l,k=map(int,n.split('_'));P=[1+.55*j,1+.55*(j+1),1+.625*l,1+.625*(l+1),0.,.0625];w=[.55,.625,.0625]
    N=17;S=np.linspace(P[0],P[1],N);T=np.linspace(P[2],P[3],N);r0=.03
    A=np.zeros((N,N));B=np.zeros((N,N))
    for a,s in enumerate(S):
        for d,t in enumerate(T):
            g,e=Q.val(ax,s,t,r0);H=g/r0;B[a,d]=(e-H)/(2*r0*r0);A[a,d]=H-B[a,d]*r0*r0
    def ip(M,s,t):
        x=(s-P[0])/(P[1]-P[0])*(N-1);y=(t-P[2])/(P[3]-P[2])*(N-1);i=min(int(x),N-2);k=min(int(y),N-2);u=x-i;v=y-k
        return (1-u)*(1-v)*M[i,k]+u*(1-v)*M[i+1,k]+(1-u)*v*M[i,k+1]+u*v*M[i+1,k+1]
    st=[(P,0)];cnt=Counter();rad=[];n_=0;how=Counter()
    while st:
        b,d=st.pop();n_+=1
        q=[(ip(A,s,t),ip(B,s,t)) for s in b[:2] for t in b[2:4]]
        H=[a+m*r*r for a,m in q for r in b[4:]];E=[a+3*m*r*r for a,m in q for r in b[4:]];U=max(m for _,m in q)
        W=c[0]*scale[0]*(b[1]-b[0])+c[1]*scale[1]*(b[3]-b[2])+c[2]*scale[2]*b[5]
        o='1' if min(H)>0 or max(H)<0 else '2' if max(E)<0 else '3' if U+W/2<0 else None
        if o: how[o]+=1
        elif d==maxd: cnt['open']+=1;rad.append((b[4],b[5]))
        else:
            i=max(range(3),key=lambda i:((b[2*i+1]-b[2*i])/w[i],-i));m=(b[2*i]+b[2*i+1])/2;L=list(b);R=list(b);L[2*i+1]=m;R[2*i]=m;st+=[(R,d+1),(L,d+1)]
        if n_>400000: return 'too many',n_
    return dict(boxes=n_,closed=dict(how),open=cnt['open'],open_r=(round(min(x[0] for x in rad),4),round(max(x[1] for x in rad),4)) if rad else None,A=(round(A.min(),4),round(A.max(),4)),B=(round(B.min(),3),round(B.max(),3)))
for n in('1_0_4_0','2_1_7_0'):
    c,m,e=fit(n);print(n,'fit',np.round(c,1),'rows',m,'max rel err %.2f'%e)
    for sc in((1,1,1),(1,1,.25),(.25,.25,.25),(.1,.1,.1),(.05,.05,.05)): print('  I4 width x',sc,tree(n,c,sc))
