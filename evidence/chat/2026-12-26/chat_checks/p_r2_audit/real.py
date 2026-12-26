import sys,json,sqlite3,random; sys.path.insert(0,'.')
import flint; flint.ctx.prec=128
import kernel,grid,poly
D=1<<64; tabs=json.load(open('cover.json'))['rows']; db=sqlite3.connect('file:/home/claude/k1/out/run.db?mode=ro&immutable=1',uri=True)
allr=[json.loads(k) for k,in db.execute("select id from ledger")]; random.seed(3); mh=0;ok=n=0;new=old=0
for j in range(5):
    for k in random.sample([k for k in allr if k[0]==j],12):
        t=tabs[j]; row=kernel.calc(j,*grid.node(t,tuple(k)),0,False,2*k[4]+1==t["rows"][k[1]][3]); r=poly.receipt(tuple(k),row); poly.readrow(tuple(k),r)
        s=json.loads(db.execute("select data from ledger where id=?",(json.dumps(k,separators=(',',':')),)).fetchone()[0])
        n+=1; ok+=max(r["lo"],s["lo"])<=min(r["hi"],s["hi"]); mh=max(mh,(r["hi"]-r["lo"])/2/D)
print(n,'overlap',ok,'max half',mh,'limit',2**-16)
