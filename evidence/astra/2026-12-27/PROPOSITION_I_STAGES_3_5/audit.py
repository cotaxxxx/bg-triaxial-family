"""Audit environment only; no research-PC launch. Recheck frozen result receipts.
The stage launchers already call the point and box replays inside the CPU cap.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json
from gate import verify_output,need
from fractions import Fraction as F
def load(p):return json.loads(p.read_text())
def main():
    if len(sys.argv)!=2:raise SystemExit('audit.py RESULT_DIRECTORY (audit environment only)')
    out=Path(sys.argv[1]).resolve();verify_output(out);start=load(out/'START.json');summary=load(out/'SUMMARY.json')
    need(summary['status']=='PASS','not completed PASS')
    from geometry import A
    from native import Native
    from evaluate import verify
    from stages34 import stage3_point,coefficient,timing,check_timing,test_recipes,test_point,loadpoly
    import maps,mesh
    class Audit:
        @staticmethod
        def tick():pass
    tick=Audit.tick
    stage=start['stage'];den=summary['eps']
    if stage==3:
        lib=Native(out/'avx2/kernel.so');lo=[]
        for i in range(50):
            rec=load(out/f'p{i:02d}.json');verify(stage3_point(i),rec,A(1)/(128*3200),tick,lib);lo.append(rec['W'][0])
        m=F(min(lo),2**90);need(str(m)==summary['m'],'minimum')
        need(next((x for x in (16,32,128) if 4*F(1,x)<=m),None)==den,'epsilon')
    elif stage==4:
        lib=Native(out/'avx2/kernel.so');gi,plan,_,_=maps.fixed_plan(den);need(plan==load(out/'PLAN.json')['plan'],'plan')
        saved=load(out/'VERIFY_TIMING.json')
        check_timing(saved,plan)
        replay=timing()
        for name in mesh.face_names():coefficient(out,gi,den,plan,name,lib,Audit(),True,replay)
        for field in ('verified_points','verified_groups','samples'):
            need(replay[field]==saved[field],'stage4 replay count')
        from geometry import radius
        C=loadpoly(out)
        for i,r in enumerate(test_recipes(gi,den)):
            rec=load(out/f'test{i:02d}.json');need(rec['recipe']==r,'test recipe')
            pt,vals=test_point(C,gi,den,r);W=verify(pt,rec['point'],A(1)/(den*3200),tick,lib)
            vals=[v+radius(A(1)/den) for v in vals]
            need(all(W.overlaps(v) for v in vals),'interpolation overlap')
            if len(vals)==2:need(vals[0].overlaps(vals[1]),'chart boundary mismatch')
    elif stage==5:
        import boxes
        from stage5 import load_restricted,term_metrics
        plan=maps.production_plan(den,tick);need(plan==load(out/'MOCK_PLAN.json'),'mock plan')
        caps=load(out/'CAPS.json');measures=[load(out/f'mock{i}/MEASURE.json') for i in (0,1)]
        need(caps['depth']==max(m['depth'] for m in measures)+10 and caps['boxes']==4*max(m['maxboxes'] for m in measures)+1,'cap rule')
        for label,shape_axes,depth,cap in [('mock0',[(F(-1),F(1))]*2,60,50001),('mock1',[(F(-1),F(1))]*2,60,50001),
                                         ('actual',[],caps['depth'],caps['boxes'])]:
            base=out/label;extra=load(base/'EXTRAS.json')
            measure=load(base/'MEASURE.json')
            stats=measure['tables']
            seen={n:0 for n in mesh.face_names()}
            with (base/'boxes.jsonl').open() as f:
                for names,parents in boxes.parent_groups().items():
                    ps=load_restricted(base,names,extra,True);err=max(F(extra[n]) for n in names)
                    for name,p in zip(names,ps):
                        need(len(p.terms)==stats[name]['kept_terms'],'kept terms')
                    for key,B in parents:
                        r=boxes.verify_tree(key,shape_axes+B,ps,F(1,den),depth,cap,err,tick,f.readline)
                        need(r['status']=='PASS','box replay not PASS')
                        for name in names:seen[name]+=r['boxes']
                need(not f.readline(),'surplus ledger')
            need(all(stats[n]['boxes']==v for n,v in seen.items()),'table box usage')
            expected=term_metrics({n:dict(row) for n,row in stats.items()},measure['box_cpu'],measure['audit_cpu'])
            need(all(measure[k]==v for k,v in expected.items()),'time per box term')
    else:raise ValueError('stage')
    print('AUDIT PASS',stage)
if __name__=='__main__':main()
