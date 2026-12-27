"""Frozen synthetic regression tests; no W3 values and no stage execution."""
import sys
sys.dont_write_bytecode=True
from geometry import *
import numpy as np
import maps,mesh,boxes,poly5 as P
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import stages34 as S
import stage5
import json
from rejection import run as stage2_rejections

def check_start(stage):
    import run as launcher
    from unittest.mock import patch
    class Started(Exception):pass
    with TemporaryDirectory() as d:
        prev=Path(d)/'previous';prev.mkdir()
        manifest=prev/'RESULT.sha256'
        manifest.write_text('synthetic previous result\n')
        out=Path(d)/'out';out.mkdir()
        argv=['run.py',str(stage),'--judge-execution','--bundle','1'*40,'--approval','2'*40,
              '--ruling','evidence/chat/2026-12-27/JUDGE_TEST.md','--frozen','3'*64,
              '--out',str(out),'--eps','16','--previous',str(prev)]
        write=launcher.write
        def write_start(path,data):
            need(path==out/'START.json','expected START')
            write(path,data)
            raise Started
        with (patch.object(sys,'argv',argv),patch.object(launcher,'authorize',return_value=out),
              patch.object(launcher,'Budget'),patch.object(launcher,'write',write_start)):
            try:launcher.main()
            except Started:pass
            else:raise RuntimeError('missing START')
        start=json.loads((out/'START.json').read_text())
        need(start['stage']==stage and start['eps']==16 and start['status']=='STARTED' and
             start['previous_result']==launcher.sha(manifest),'START prerequisite')

def synthetic_charts(gi,den):
    # On inner charts use 1+z. Face j has j+1+z so reversed weights fail.
    C={}
    for name in mesh.face_names():
        face=name[0] in ('L','U')
        c=np.zeros((1,2) if face else (1,1,2),dtype=np.int64)
        c.flat[0]=(1+int(name[1:]) if face else 1)*P.SCALE
        c.flat[1]=P.SCALE
        C[name]=c
    a,z=A(0),A(1)/4
    B=maps.bounds_i(gi,den)
    d=F(7,3);ans=1+aa(d)+z
    for name in ('L','U'):
        need(S.layer_eval(C,name,a,z,2,F(1,3)).contains(ans),'rational layer weights')
    need(S.chart1_value(C,gi,den,a,1-aa(d*B['w']),z).contains(ans),'chart I layer')
    need(S.chart2_value(C,gi,den,a,1-aa(d*B['v']),z,False).contains(ans),'chart II layer')
    recipes=list(S.test_recipes(gi,den))
    need(len(recipes)==88,'recipe count')
    for r in recipes:
        _,values=S.test_point(C,gi,den,r)
        target=1+aa(F(r['z']))
        if 'layer' in r and r['name'] in ('L','U'):target+=r['layer']+A(1)/2
        need(len(values)==1+(r['kind']=='join') and all(v.contains(target) for v in values),
             'synthetic interpolation')

def synthetic_groups(out,reject):
    class Dummy:
        calls=0
        def tick(self):pass
        def point(self,table,trigs):
            self.calls+=1
            return [float(0).hex()]*3,[]
    dummy=Dummy()
    plan=dict(alpha=2,rows=[[2,3,2,3,3]],lam=2,eta=2,zT=3,zU=3)
    gi,den=1,16
    def pt(k):return mesh.point(*maps.FIXED,gi,den,plan,'A',0,0,k)
    p,q=pt(0),pt(1)
    group=S.BetaGroup(p)
    need(group.table(p)['basis']!=group.table(q)['basis'],'beta-dependent basis')
    group.compare_unshared(q,group.table(q))
    for key,value in [('shape',(F(1),F(1))),('surface',True),('id',['G',0,0,1]),
                      ('id',['A',1,0,1]),('id',['A',0,1,1])]+[
                      (k,q[k]+radius(A(1)/2**80)) for k in ('r','delta','q3')]:
        reject('wrong group '+key,lambda:group.table(dict(q,**{key:value})))
    reject('altered shared table',lambda:group.compare_unshared(q,dict(group.table(q),rows=[])))
    metrics=S.timing()
    def coeff(name,check):S.coefficient(out,gi,den,plan,name,dummy,dummy,check,metrics)
    for check in (False,True):
        for name in mesh.face_names():coeff(name,check)
    S.check_timing(metrics,plan)
    need(dummy.calls==2*mesh.total_points(plan),'all synthetic calls replayed')
    path=out/'A.jsonl'
    rows=list(map(json.loads,path.read_text().splitlines()))
    need(len(rows)==4 and all(r['point']['group']==rows[0]['group'] for r in rows[1:]),'shared receipt')
    for i,key in [(0,'panels'),(0,'tables_sha256'),(1,'group'),(1,'raw')]:
        changed=json.loads(json.dumps(rows))
        (changed[i]['point'] if i else changed[i])[key]=None
        path.write_text(''.join(json.dumps(row)+'\n' for row in changed))
        reject('altered '+key,lambda:coeff('A',True))

def synthetic_measures(out):
    class Budget:
        @staticmethod
        def tick():pass
    extras={}
    for name in mesh.face_names():
        c=np.zeros((1,2) if name[0] in ('L','U') else (1,1,2),dtype=np.int64)
        c.flat[0]=P.SCALE
        c.flat[1]=P.SCALE//2**36 if name=='L01' else 1
        np.save(out/(name+'.npy'),c)
        extras[name]='0'
    m=stage5.run_trees(out,out/'boxes.jsonl',16,1,[],extras,4,9,Budget())
    # 330 inner boxes, 1440 layer pairs, L01 occurs in two sets of 60.
    need(m['status']=='PASS' and m['boxes']==1770 and m['box_terms']==330+2*1440+120,'box work')
    row=m['tables']['L01']
    need(row['kept_terms']==2 and row['boxes']==120 and
         row['cpu_seconds_per_box_term']==row['bound_cpu']/240 and
         m['audit_cpu_seconds_per_box_term']==m['audit_cpu']/m['box_terms'],'box timing')
    need(stage5.rate(1.,0) is None,'empty table')

def run():
    results=stage2_rejections()
    for stage in (4,5):
        check_start(stage)
        results.append((f'stage {stage} START.json','PASS'))
    def reject(label,f):
        try:f()
        except (ValueError,ArithmeticError):results.append((label,'REJECT'));return
        raise RuntimeError('accepted '+label)
    def tick():pass
    g=boxes.parent_groups();need(sum(map(len,g.values()))==1770,'parents')
    for den in (128,32,16):
        gi,plan,tot,L=maps.fixed_plan(den)
        need(mesh.total_points(plan)==sum(tot.values()) and L<=400,'plan')
        synthetic_charts(gi,den)
        for ax in ('A','K','G','L','T'):
            n=8
            for j,v in enumerate(maps.nodes(gi,den,ax,n)):
                x=maps.znodes(n)[j];w=maps.forward(gi,den,ax,x)
                need(v.overlaps(w),'common node map')
    with TemporaryDirectory() as d:synthetic_groups(Path(d),reject)
    with TemporaryDirectory() as d:synthetic_measures(Path(d))
    results.append(('synthetic charts, beta receipts, table timings','PASS'))
    # polynomial f(X,Y)=1+Y², exact node rounded integers and no actual W values.
    Z=np.empty((4,6),dtype=np.int64)
    for i in range(4):
        for j,x in enumerate(maps.znodes(6)):Z[i,j]=P.centre(1+x*x,A(1)/2**46)
    Y=P.transform(P.transform(Z,1,tick),0,tick)
    V=P.transform(P.transform(Z,1,tick,True),0,tick,True)
    need(np.all(np.abs(Y-V)<=6),'independent transforms')
    need(P.evaluate(Y,[A(1)/3,A(1)/7],3).contains(A(1)+A(1)/49),'synthetic evaluation')
    R,err=P.restriction(Y,[(A(-1)/2,A(1)/2)],3,tick)
    need((P.evaluate(R,[A(1)/3,A(1)/7],0)+radius(aa(err))).contains(1+A(1)/49),'synthetic restriction')
    C=np.array([[P.SCALE]],dtype=np.int64);p=P.Poly(C,0)
    key=('I',0,0,0,-1);B=[(F(0),F(1)),(F(-1),F(1))];rows=[]
    boxes.tree(key,B,[p],F(1,128),4,9,F(0),tick,rows.append)
    def replay(r):
        it=iter([json.dumps(v)+'\n' for v in r])
        return boxes.verify_tree(key,B,[p],F(1,128),4,9,F(0),tick,lambda:next(it,''))
    need(replay(rows)['status']=='PASS','tree replay')
    bad=[list(rows[0])];bad[0][1]='1';reject('wrong path',lambda:replay(bad))
    reject('short ledger',lambda:replay([]))
    bad=[list(rows[0])];bad[0][2]='-1';reject('nonpositive stored covered',lambda:replay(bad))
    reject('invalid interval',lambda:P.basis(4,F(-2),F(1)))
    results.append(('maps,ragged counts,synthetic polynomial,parents,tree','PASS'))
    return results
if __name__=='__main__':print(json.dumps(run(),indent=2))
