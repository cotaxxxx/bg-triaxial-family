from pathlib import Path
from fractions import Fraction as Q
import json, os, subprocess, sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from geometry import load_boxes, HERE
def intersect(a,b):
    x,y=map(Q,a);u,v=map(Q,b);return max(x,u)<=min(y,v)
def stage(axis,b,q=10):
    p=subprocess.run([str(HERE/'build/entry'),str(axis),str(q),*b],capture_output=True,text=True,check=True,
                     env=dict(os.environ,ENTRY_CPU_LIMIT='24',ENTRY_WALL_LIMIT='60'),timeout=62)
    a=json.loads(p.stdout);assert a['status']=='COMPLETE'
    f=a['fields']
    assert intersect(f['H_C1'],f['H_old']) and intersect(f['e2_C1'],f['e2_old'])
    return a
def main():
    boxes=load_boxes()
    synthetic=subprocess.run([str(HERE/'build/entry'),'--synthetic'],check=True,capture_output=True,text=True).stdout
    samples=[]
    # One artificial near-sphere box, no entry-target boxes here.
    artificial=stage(1,['1','65/64','1','65/64','1/2','33/64'])
    artificial_split=stage(1,['1','65/64','1','65/64','1/2','33/64'],14)
    for key in ('H','e2','Hu'): assert intersect(artificial['fields'][key],artificial_split['fields'][key])
    for name in ['point_1_0_1_e2.json','point_2_0_1_e2.json']:
        old=json.loads((HERE/'inputs/reference'/name).read_text())
        job=old['job'];assert job['target']=='e2' and job['box'][4]=='3/8'
        a=stage(job['axis'],job['box'])
        assert intersect(a['fields']['e2'],old['intervals']['e2'])
        samples.append({'reference':name,'old_e2':old['intervals']['e2'],'new':a})
    result={'status':'PASS','geometry':len(boxes),'root_witnesses':6,
            'synthetic':synthetic.strip(),'artificial':artificial,'artificial_split':artificial_split,'known_points':samples}
    print(json.dumps(result,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
