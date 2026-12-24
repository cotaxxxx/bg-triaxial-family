"""Audit check of the common-kernel entry result c5ee729 (float reference by the audit's own Taylor code; exact arithmetic on the stored ends)."""
import json,sys,hashlib,itertools
from fractions import Fraction as F
from common_kernel_anc import jets,anc,U
R=sys.argv[1]+"/"; boxes=json.load(open(R+"inputs/boxes.json")); fl=lambda x:(float(F(x[0])),float(F(x[1])))
tot=ins=0; exact=0; tight=[]
for b in boxes:
    ax=b["root"][0]; B=[F(x) for x in b["box"]]; assert [x for e in anc(tuple(b["root"][1:]),b["path"]) for x in e]==B
    raw=json.loads(open(R+f"results/{b['id']}_q10.stdout.jsonl").read().splitlines()[-1]); f=raw["fields"]
    m=[(B[2*i]+B[2*i+1])/2 for i in range(3)]; h=[(B[2*i+1]-B[2*i])/2 for i in range(3)]
    # exact recombination of C1 from its stored parts must lie inside the stored (outward rounded) C1
    for V in ("H","e2"):
        lo,hi=map(F,f[V+"_center"])
        for j,n in enumerate("str"):
            g=max(abs(F(x)) for x in f[f"{V}_{n}"]); lo-=h[j]*g; hi+=h[j]*g
        a,c=map(F,f[V+"_C1"]); assert a<=lo and hi<=c and (lo-a)+(c-hi)<F(1,10**20); exact+=1
        o=list(map(F,f[V+"_old"])); x=list(map(F,f[V])); assert x==[max(o[0],a),min(o[1],c)]; exact+=1
    pts=[tuple(map(float,m))]+[tuple(float(B[2*i+k[i]]) for i in range(3)) for k in itertools.product((0,1),repeat=3)]
    for n,p in enumerate(pts):
        E,H=jets(ax,*p,P=24,q=10)
        T=[("e2",E[0,0,0][0]),("H",H[0,0,0][0])]+[("e2_"+c,E[u][0]) for c,u in zip("str",U)]+[("H_"+c,H[u][0]) for c,u in zip("str",U)]
        if n==0: T+=[("e2_center",E[0,0,0][0]),("H_center",H[0,0,0][0])]
        for k,v in T:
            lo,hi=fl(f[k]); tot+=1; ok=lo-2e-5<=v<=hi+2e-5; ins+=ok
            if not ok: print("OUT",b["id"],k,p,v,lo,hi)
        if n: tight.append((b["id"],E[0,0,0][0]))
    v=[x for i,x in tight if i==b["id"]]; lo,hi=fl(f["e2"]); D=json.load(open(R+f"results/{b['id']}.json"))
    ang={k:raw["_integrals"]["joint_derivatives_0"]["channels"][k]["widths"] for k in ("e2_s","e2_t","e2_r")}
    print(b["id"],"true e2 on corners [%.4f,%.4f] enclosure [%.4f,%.4f] ratio %.1f"%(min(v),max(v),lo,hi,(hi-lo)/(max(v)-min(v))),D["decision"],"cpu %.3f"%D["cpu_s"],"centre width %.4f"%(fl(f["e2_center"])[1]-fl(f["e2_center"])[0]),"terms",[round(fl(f[f"e2_{c}_term"])[1],4) for c in "str"],"fallback",raw["_integrals"]["joint_derivatives_0"]["fallback_panels"])
print("points inside",ins,"/",tot,"exact recombinations",exact)
S=json.load(open(R+"results/summary.json")); print(S["status"],S["successful_depth6"],[ (r["id"],round(r["cpu_s"],3),r["depth6_gate"]) for r in S["records"]])
for l in open(R+"results/RESULT_SHA256SUMS"):
    q,n=l.split("  ",1); assert hashlib.sha256(open(R+"results/"+n.strip(),"rb").read()).hexdigest()==q
print("result hashes ok")
