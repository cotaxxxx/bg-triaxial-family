# Audit replay of the main run from the registered point values: coef, restrict, box. Resumable. Workers: 2.
import sys,os,time,json,hashlib,zlib;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/m1')
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from multiprocessing import Pool
import tickets as T,mesh,zl,types
T.zlib=types.SimpleNamespace(compress=zl.compress,decompress=zlib.decompress)  # classic zlib, only so that compressed bytes can be compared too
D=Path('/home/claude/r_main/out/out');R=Path('/home/claude/r_main/re/tickets');LOG=Path('/home/claude/r_main/aud/log.jsonl')
def setup():
    plan=T.plan(T.noop);assert T.enc(plan)==(D/'plan.json').read_bytes()
    T.init(R,plan,'ce852635fb59a682ed1743e46c9300e8e4318124','/tmp/b2/kernel.so')
def single_restrict(i,j,name):
    g,iv=T.PARENTS[i,j];X=T.load(('coef',g,name));Y,u=T.P.restriction(X,iv,T.P.roll_error(X.ndim),T.noop,False);assert u==sum(T.extras(Y));return Y
def single_box(i,j,Y):
    tables={};rows=[];summ=[];pol={}
    for n,R in Y.items():p=T.P.Poly(R,0);tables[n]=T.error_table(R,p);pol[n]=(p,sum(T.extras(R)))
    for names,parents in T.boxes.parent_groups().items():
        ps,ex=zip(*(pol[n] for n in names));extra=max(ex)
        for key,B in parents:
            sub=[];r=T.boxes.tree(key,[(T.F(-1),T.F(1))]*2+B,ps,T.EPS,40,20001,extra,T.noop,sub.append)
            tags={x[-1] for x in sub};summ.append([key,'RETURN_JUDGE' if 'RETURN_JUDGE' in tags else 'UNRESOLVED' if 'UNRESOLVED' in tags else 'COVERED',len(sub),r['depth']]);rows.extend(sub)
    return T.enc(dict(parent=[i,j],errors=tables,summary=summ,tree=rows))
def dig(k):
    p=D/'tickets'/(T.path(k).name);return p.read_bytes()
def job(k):
    t=time.process_time();k=tuple(k)
    if k[0]=='shape':
        i,j=k[1:];ok=True;n=0
        for f in mesh.face_names():
            kk=('restrict',i,j,f);raw=T.blob(kk,T.compute(kk));h=hashlib.sha256(raw).hexdigest()
            same=(D/'tickets'/(T.path(kk).stem+'.sha')).read_text()==h;ok&=same;n+=same
            T.path(kk).write_bytes(raw);T.path(kk).with_suffix('.sha').write_text(h)
        kk=('box',i,j);raw=T.blob(kk,T.compute(kk));b=raw==dig(kk)
        for f in mesh.face_names():
            for s in ('.bin','.sha'):T.path(('restrict',i,j,f)).with_suffix(s).unlink()
        r=dict(k=k,restrict_equal=n,box_equal=b)
    elif k[0]=='one':
        i,j=k[1:];Y={};n=0
        for f in mesh.face_names():
            kk=('restrict',i,j,f);Y[f]=single_restrict(i,j,f);n+=(D/'tickets'/(T.path(kk).stem+'.sha')).read_text()==hashlib.sha256(T.blob(kk,T.array(Y[f]))).hexdigest()
        kk=('box',i,j);r=dict(k=k,restrict_equal=n,box_equal=T.blob(kk,single_box(i,j,Y))==dig(kk))
    elif k[0]=='coef':
        raw=T.blob(k,T.compute(k));r=dict(k=k,equal=raw==dig(k))
    elif k[0]=='sample':
        T.verify_sample(k[1:]);r=dict(k=k,ok=True)
    r['cpu']=round(time.process_time()-t,1);return r
def main(kind):
    setup()
    for p in (D/'tickets').glob('*'):
        if p.name.startswith(('sample_','coef_')) and not (R/p.name).exists():(R/p.name).symlink_to(p)
    done={json.dumps(json.loads(l)['k']) for l in open(LOG)} if LOG.exists() else set()
    J=T.jobs('coef') if kind=='coef' else [('shape',i,j) for i,j in T.PARENTS] if kind=='shape' else [('one',i,j) for i,j in T.PARENTS if json.dumps(['shape',i,j]) not in done] if kind=='one' else __import__('random').Random(3).sample(T.jobs('sample'),300)
    J=[k for k in J if json.dumps(list(k)) not in done];print(kind,'pending',len(J),flush=True)
    with Pool(2,maxtasksperchild=20 if kind!='sample' else 200) as p,open(LOG,'a') as f:
        for r in p.imap_unordered(job,J):f.write(json.dumps(r)+'\n');f.flush()
    print('done',kind,flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]:main(k)
