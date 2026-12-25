"""Referee of the v6 design edebd9b: tables, constants, sample, cost. Own code."""
import math,json,glob,hashlib,statistics as st
from fractions import Fraction as F
V=13;A,B,C,D4=4+2*V,8*V+8*V*V,48*V**2+48*V**3,384*V**3+408*V**4
print('J4 bound',math.pi*(1.5*(6*A**4+12*A*A*B+3*B*B+4*A*C+D4)+4*(2*A**3+3*A*B+C)),'2^28',2**28)
S={0:('7',14),1:('10',12),2:('13',11),3:('16',10)};T={0:('6',16),1:('9',13),2:('12',12),3:('15',11),4:('18',10),5:('21',10),6:('24',9),7:('27',9)}
Rr={'2':[('10.6',12),('5.4',16),('3.7',20),('2.9',24)],'2.1':[('10',12),('5.2',16),('3.6',20),('2.8',26)],'2.65':[('8',14),('4.2',18),('2.9',24),('2.4',30)],'3.2':[('6.7',14),('3.5',22),('2.5',28),('2.1',36)]}
E=lambda n,r:4*F(2)**28/(r**(n-1)*(r-1));lam=F(7,2);bad=[];mx=[0,0,0]
for tab,st0,h in((S,lambda j:1+F(11*j,20),F(11,40)),(T,lambda l:1+F(5*l,8),F(5,16))):
    for j,(r,n) in tab.items():
        r=F(r);m=st0(j)+h
        if not h*(r+1/r)/2<=F(4,5)*m: bad.append(('ellipse',j,r))
        e=E(n,r)*(lam if tab is S else lam**2);k=1 if tab is S else 2;mx[k]=max(mx[k],float(e))
for L,row in Rr.items():
    for k,(r,n) in enumerate(row):
        r=F(r);b=F(k+1,16)
        if not b*(r-1/r)/2<=F(66,100)/F(L): bad.append(('radius',L,k,float(b*(r-1/r)/2*F(L))))
        mx[0]=max(mx[0],float(E(n,r)));assert n%2==0
print('violations',bad,'errors',mx,'<=1/64',1/64,'lebesgue n=36',1+2/math.pi*math.log(36))
def N(i,j,l,k):
    L='2' if i==1 else {0:'2',1:'2.1',2:'2.65',3:'3.2'}[j];return S[j][1]*T[l][1]*Rr[L][k][1]//2
print([N(2,3,7,k) for k in range(4)],N(1,0,0,3),N(2,3,0,3),[N(1,3,7,k) for k in range(4)],'max',max(N(i,j,l,k) for i in(1,2) for j in range(4) for l in range(8) for k in range(4)))
c=[]
for f in glob.glob('/home/claude/v5res/out/result/*.jsonl'):
    for l in open(f):
        if '"stage"' in l:
            x=json.loads(l)
            if x['type']=='stage' and x['task']['method']=='Q' and x['task']['n']==16: q=x['raw'][0]['_integrals']['center_e4'];c.append((q['integral_cpu_s'],q['nodes'],float(F(q['widths']['angular'][1]))/2))
t=sorted(x[0] for x in c);print('Q16 tickets',len(t),t[0],st.median(t),t[-1],'nodes',st.median(x[1] for x in c),max(x[1] for x in c),'angular half width max',max(x[2] for x in c))
tau=st.median(t)
base='/home/claude/v5b/evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V5/inputs/';ex=set()
for f in('v3.json','v4.json','pilot.json'): ex|={tuple(d['root']) for d in json.load(open(base+f))}
ex|={(i,3,7,k) for i in(1,2) for k in range(4)}|{(1,1,2,0),(2,1,2,0),(1,2,4,0),(2,2,5,0),(1,0,2,0),(2,0,5,0),(2,3,7,0),(1,0,2,1)}
new=[]
for i in(1,2):
    for j in range(4):
        row=[]
        for k in range(4):
            g=[(hashlib.sha256(f'A20261208|{i}|{j}|{l}|{k}'.encode()).digest(),l) for l in range(8) if (i,j,l,k) not in ex];row.append(min(g)[1]);new.append((i,j,min(g)[1],k))
        print(i,j,row)
corner=[(i,3,7,k) for i in(1,2) for k in range(4)]
run=json.load(open('/home/claude/v5res/out/result/run.json'))['jobs'];re=[tuple(map(int,k.split('_')[:4])) for k,v in run.items() if not set(v['statuses'])<={'COVERED','INHERITED'}]
re=[r for r in re if r not in corner];print('retest',len(re),sorted(re))
al=corner+re+new;print('sample',len(al),len(set(al)))
print('over 120 s at median cost (no overhead)',sum(N(*r)*tau>120 for r in al),'of',len(al),'with 30 s',sum(N(*r)*tau+30>120 for r in al),'by k',[sum(N(*r)*tau>120 for r in al if r[3]==k) for k in range(4)],'capped total h',sum(min(120,N(*r)*tau+30) for r in al)/3600)
print('all 256 parents h',sum(N(i,j,l,k) for i in(1,2) for j in range(4) for l in range(8) for k in range(4))*tau/3600,'one table [0,1/4] per shape h',sum(N(i,j,l,3) for i in(1,2) for j in range(4) for l in range(8))*tau/3600,'worst shape s',2880*tau,2880*t[-1])
