import json,hashlib
from fractions import Fraction as Q
from pathlib import Path
import cover
from angular import A,pi
base=json.loads(Path('cover.json').read_text())
S=['2','5/2','16/5']
T=['3','5','6']
def shape(i):
 s,t=Q(S[i//3]),Q(T[i%3])
 if i==8:s=Q(53,20)-Q(1,65536)
 return str(s),str(t)
def safe(s,t):
 s,t=Q(s),Q(t)
 assert 1<s<=Q(16,5) and 1<=t<=6
 assert not(s<=Q(31,20) and (t<=Q(9,4) or Q(33,8)<=t<=Q(19,4)))
 assert not(s>=Q(53,20) and t>=Q(43,8))
def bins(n,edges):
 for k in range(n):
  x=((1+(pi*(2*k+1)/(2*n)).cos())*A(edges[-1]).log()/2).exp()
  assert all(x<A(v) or x>A(v) for v in edges)
  yield next(i for i,v in enumerate(edges) if x<A(v))
def registry():
 cells=[dict(shape=list(shape(i)),N=[],deg=[]) for i in range(9)]
 for d in base['rows']:
  j=d['j']
  assert d['peak']<=(40 if j>=3 else 100)
  for c in cells:
   safe(*c['shape'])
   c['N'].append(0);c['deg'].append(None)
  for i,(_,ne,_,nz,_) in zip(bins(d['ns'],S),d['rows'],strict=True):
   for k in bins(d['nt'],T):
    c=cells[3*i+k];c['N'][j]+=(ne if j else ne//2)*nz
    if not c['deg'][j]:c['deg'][j]=[ne,nz]
  assert sum(c['N'][j] for c in cells)==d['N']
 return cells
def verify():
 assert json.loads(json.dumps(sorted(cover.design(),key=lambda x:x['j'])))==base['rows']
 cells=registry()
 assert cells==json.loads(Path('registry.json').read_text())
 return cells
def positions(c):
 safe(*c['shape'])
 for j,(ne,nz) in enumerate(c['deg']):
  if j<2:
   l,h=cover.eta(j)
   n=ne if j else ne//2
   rs=[((l+h)/2+(h-l)/2*(pi*(2*i+1)/(2*ne)).cos()).tanh() for i in [n-1,(n-1)//2,n-1]]
  else:rs=[A(127)/128,A(1),A(255)/256][j-2: j-1]*3
  for k,r in enumerate(rs):
   yield j,str(k),r,[pi/(4*nz),pi/4,pi/2-pi/(4*nz)][k]
  if j==2:
   for tag,r in [('base',A(3)/4),('near',A(31)/32),('old',A(3)/4),('cut',A(127)/128)]:yield j,tag,r,pi/4
def schedule(cells):
 p=[list(positions(c)) for c in cells]
 for rep in range(3):
  for k in range(19):
   for h in range(9):
    i=(4*h+k+rep)%9
    yield rep,i,*p[i][(k+7*rep)%19]
if __name__=='__main__':verify()
