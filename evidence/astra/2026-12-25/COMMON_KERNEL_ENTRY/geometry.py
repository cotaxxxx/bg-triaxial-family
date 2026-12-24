import json
from fractions import Fraction as Q
from pathlib import Path

HERE=Path(__file__).resolve().parent
def regenerate(root,path):
    i,j,l,k=root
    assert i in [1,2] and j in range(4) and l in range(8) and k in range(16)
    b=[[1+Q(11*j,20),1+Q(11*(j+1),20)],
       [1+Q(5*l,8),1+Q(5*(l+1),8)], [Q(k,16),Q(k+1,16)]]
    w=[hi-lo for lo,hi in b]
    for bit in path:
        assert bit in '01'
        # fixed plan: largest current/parent width, ties s,t,r.
        d=max(range(3),key=lambda d:(b[d][1]-b[d][0])/w[d])
        lo,hi=b[d];m=(lo+hi)/2
        b[d]=[lo,m] if bit=='0' else [m,hi]
    return [v for e in b for v in e]

def load_boxes():
    boxes=json.loads((HERE/'inputs/boxes.json').read_text())
    old=json.loads((HERE/'inputs/reference/entry_v2.json').read_text())
    all_old=old['crossings']+[old['control']]
    assert len(boxes)==8 and len({b['id'] for b in boxes})==8
    for j,b in enumerate(boxes):
        root=b['root'];depth=b['depth'];path=b['path'];raw=list(map(Q,b['box']))
        assert depth in [6,9] and len(path)==depth and regenerate(root,path)==raw
        base=all_old[j//2]
        assert root==base['root']
        assert path==base['d9']['path'][:depth]
        if depth==9: assert raw==list(map(Q,base['d9']['box']))
        assert (len(b['witness'])==2)==(j<6)
        if b['witness']:
            pts=[]
            for p in b['witness']:
                a=json.loads((HERE/'inputs/reference'/p).read_text())
                job=a['job'];l,h=map(Q,a['intervals']['H']);point=list(map(Q,job['box']))
                assert job['axis']==root[0] and job['target']=='H'
                assert all(point[2*d]==point[2*d+1] and raw[2*d]<=point[2*d]<=raw[2*d+1] for d in range(3))
                pts.append((point[0],point[2],point[4],l,h))
            assert pts[0][:2]==pts[1][:2] and pts[0][2]<pts[1][2] and pts[0][3]>0>pts[1][4]
    return boxes

if __name__=='__main__':
    for b in load_boxes():
        print(b['id'],b['path'],b['box'],'witness=verified' if b['witness'] else 'control')
    print('GEOMETRY PASS: all eight exact boxes and six root-witness containments')
