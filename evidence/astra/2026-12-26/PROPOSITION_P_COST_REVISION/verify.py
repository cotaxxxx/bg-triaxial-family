import json,numpy as np
from other import points
from cover import design
def ref(r,b):
    # Energy gradient in fixed physical axes, integrated over shells of chord distance.
    q=r*np.array([np.cos(b),np.sin(b),0])
    L=np.array([1,3.2,16.])
    phi=np.pi*np.arange(1024)/512
    z,w=np.polynomial.legendre.leggauss(32)
    E=np.zeros(3)
    edges=sorted(set([0,2]+[2.**(-i) for i in range(13)]+list(np.linspace(.25,2,33))))
    for a,d in zip(edges,edges[1:]):
        # integrate in chi to remove the antipodal square root
        lo,hi=2*np.arcsin(np.array([a,d])/2)
        angle=((lo+hi)/2+(hi-lo)*z/2)[:,None]
        x=np.cos(angle);y=np.sin(angle)*np.cos(phi)
        xi=np.stack([np.cos(b)*x-np.sin(b)*y,np.sin(b)*x+np.cos(b)*y,np.sin(angle)*np.sin(phi)],axis=-1)
        v=(xi-q)*L
        u=v/np.linalg.norm(v,axis=-1,keepdims=True)
        S=np.linalg.norm(xi/L,axis=-1)
        g=(u*(xi/L)).sum(axis=-1)/S
        t=np.arccos(np.clip(g,0,1))
        G=2*g/np.sinc(t/np.pi)
        grad=xi*(G-t*t)[...,None]-L*u*(S*g*G)[...,None]
        E+=np.einsum('ij,ijk->k',w[:,None]*np.sin(angle)*((hi-lo)/4096),grad)
    return (E[1]/q[1]-E[0]/q[0])/(3.2-1/3.2)
data=json.load(open('cover.json'))
assert data['rows']==json.loads(json.dumps(sorted(design(),key=lambda x:x['j'])))
new=list(map(json.loads,open('real.jsonl')))
old=list(map(json.loads,open('other.jsonl')))
assert len(new)==5 and len(old)==6
for i,j in [(new[0],old[0]),(new[2],new[3])]:
    assert max(i['lo'],j['lo'])<min(i['hi'],j['hi'])
for row,(r,b) in zip(new+old,[(r,np.pi/4) for r in [.75,31/32,127/128,127/128,255/256]]+[(float(r),float(b)) for _,r,b,_ in points()],strict=True):
    y=ref(r,b)
    print(r,b,y,row['lo']<y<row['hi'],row['width']<=2**-16,flush=True)
    assert row['lo']<y<row['hi'] and row['width']<=2**-16
cost=0
for item,group in zip(data['rows'],[old[2:4],old[4:],new[:3],old[1:2],new[4:5]],strict=True):
    assert item['peak']<=(40 if item['j']>=3 else 100)
    t=max(row['cpu'] for row in group)
    subtotal=t*item['N']/3600
    print(item['j'],item['N'],item['peak'],t,subtotal)
    cost+=subtotal
print('hours',cost,1.15*cost+data['cpu']/3600)
for filename in ('real.jsonl','other.jsonl'):
    for a,b in zip(map(json.loads,open(filename)),map(json.loads,open('../PROPOSITION_P_MEASUREMENT_PREFLIGHT/'+filename)),strict=True):
        assert a['r']==b['r'] and a.get('beta')==b.get('beta')
        assert max(a['lo'],b['lo'])<min(a['hi'],b['hi'])
        assert 0<a['quad']<a['cpu']
        print(filename,a.get('ix',a.get('j')),a['panels'],a['quad'],a['cpu']-a['quad'],a['cpu'],a['width'],'overlap')
