"""Structural replay in exact rational arithmetic. Does not approximate surface integrals."""
import argparse
import json
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from pathlib import Path
from geometry import (HOME_DIR, NGRID, V57, CURVES, ALL, region, daughters, geometry,
                      sign_rows, rectangle_cover, rect, jobid, jobs, key, label_id)
from run import file_hash, write_json, fixed_inputs, MODES, BAD

def require(test,why):
    if not test:raise ValueError(why)
def interval(pair):
    require(isinstance(pair,list) and len(pair)==2,"interval arity")
    a,b=map(F,pair);require(a<=b,"inverted interval");return a,b
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def mul(a,b):
    terms=[x*y for x in a for y in b];return min(terms),max(terms)
def scale(a,k):return mul(a,(k,k))
def symmetric(a):
    m=max(abs(a[0]),abs(a[1]));return -m,m
def common(a,b):
    v=max(a[0],b[0]),min(a[1],b[1]);require(v[0]<=v[1],"empty claimed intersection");return v
def contains(outer,inner):return outer[0]<=inner[0]<=inner[1]<=outer[1]

def elementary(fn,q):
    """Decimal sqrt/ln round correctly to nearest. Inflate both input and output."""
    with localcontext() as ctx:
        ctx.prec=75;v=D(q.numerator)/D(q.denominator)
        left=v.next_minus();right=v.next_plus()
        return F(getattr(left,fn)().next_minus()),F(getattr(right,fn)().next_plus())

def constants(row,axis,b):
    r={k:interval(v) for k,v in row.items()}
    K=F(1) if axis==1 else b[1]
    require(contains(r["K"],(K,K)) and r["m"]==(1,1) and r["b"]==r["K"],"shape constants")
    # Known rational brackets, finer than a 128-bit ulp; box K is recomputed.
    pi0=F("3.141592653589793238462643383279502884197169399375105820974944592307816406")
    pi=(pi0,pi0+F(1,10**72)); rt=elementary("sqrt",F(3))
    a=add((2,2),mul(scale(pi,2),(1/rt[1],1/rt[0])))
    values=[add(scale(mul(pi,pi),F(1,4)),scale(pi,K)),add(scale(pi,2*K),scale(a,K*K)),
            add(scale(a,3*K*K),scale(add(scale(pi,4),scale(rt,4)),K**3))]
    for j,v in enumerate(values,1):
        require(contains(r["C"+str(j)],v),"incorrect C"+str(j))
    r["_formula_C2"]=values[1]
    r["_formula_C3"]=values[2]
    return r

def replay_integrals(raw,stats,q):
    require(bool(stats),"missing quadrature record")
    for key,m in stats.items():
        tag,name=key.rsplit("_",1)
        require(m["q"]==q and m["panels"]>0,"quadrature stage")
        require(m["nodes"]==(m["panels"]-m["fallback_panels"])*q*q,"quadrature nodes")
        require(0<=m["ellipse_cpu_s"]<=m["integral_cpu_s"],"angular clocks")
        partial=raw[tag+"_outside_"+name]
        cap=raw[tag+"_cap_"+name]
        val=interval(m["value"])
        require(contains(val,add(partial,symmetric(cap))),"integral assembly")
        widths=[interval(x) for x in m["widths"].values()]
        require(all(x[0]>=0 for x in widths),"negative width")
        total=sum(x[1] for x in widths)
        # Different outward additions of the same endpoint widths can differ by ulps.
        size=max(F(1),abs(val[0]),abs(val[1]),total)
        require(abs(val[1]-val[0]-total)<=size/F(2**112),"width balance")

def stage_check(raw,root,b,n):
    stats=raw["_integrals"]
    R=constants({k:v for k,v in raw.items() if k!="_integrals"},root[0],b)
    replay_integrals(R,stats,n)
    def includes(name,a):require(contains(R[name],a),"stage formula "+name)
    z=region(root[3]);lo,hi=b[4:];u=(lo*lo,hi*hi)
    require("H" in R,"missing H")
    if z==0:
        require(contains(R["expanded_r"],(0,hi)),"missing center extension")
        includes("B",scale(R["I40"],F(1,6)));includes("Hu_center",scale(R["I4"],F(1,6)))
        includes("remainder",scale(mul(u,symmetric(sub(R["I4"],R["I40"]))),F(1,6)))
        includes("H_center",add(R["A"],mul(u,R["Hu_center"])))
        includes("H_taylor",add(add(R["A"],mul(u,R["B"])),R["remainder"]))
        H=common(R["H_center"],R["H_taylor"])
        if "H_direct" in R:H=common(H,R["H_direct"])
        require(R["H"]==H,"center intersection")
        if "Hu_direct" in R:require(R["Hu"]==common(R["Hu_direct"],R["Hu_center"]),"Hu intersection")
        else:require(R["Hu"]==R["Hu_center"],"Hu center")
    if z==2:
        eta=F(0) if lo==1 else dict(zip(NGRID,(F(1,16),F(1,64),F(1,256),F(1,1024))))[n]; delta=1-lo
        require(contains(R["eta"],(eta,eta)) and contains(R["r0"],(lo,lo)) and contains(R["delta"],(delta,delta)),"cap geometry")
        for tag,pos,gn,hn in [("box",lo,"g_direct","e2_direct"),("end",F(1),"T","N")]:
            if tag=="end" and lo==1:tag="box"
            cap_eta=eta if tag=="box" else F(0)
            includes(tag+"_cap_g",scale(R["C1"],cap_eta**2/4))
            rt=elementary("sqrt",pos) if pos!=1 else (F(1),F(1))
            # Validate the true formula at the exact K against the stored upper bound.
            ideal=mul(scale(R["_formula_C2"],cap_eta/2),(1/rt[1],1/rt[0]))
            require(contains(R[tag+"_cap_e2"],ideal),"cap Hessian bound")
            includes(gn,add(R[tag+"_outside_g"],symmetric(R[tag+"_cap_g"])))
            includes(hn,add(R[tag+"_outside_e2"],symmetric(R[tag+"_cap_e2"])))
        if delta:
            rt=elementary("sqrt",lo);lg=elementary("ln",2/delta)
            cap=mul(scale(R["_formula_C2"],delta/2),(1+1/rt[1],1+1/rt[0]))
            outer=mul(scale(R["_formula_C3"],delta/(2*lo)),lg)
            # Algebraically exact transcendental targets are bracketed to 75 decimal places.
            for name,vals in (("transfer_cap",cap),("transfer_outer",outer)):
                require(contains(R[name],vals),"transfer component "+name)
        else:require(R["transfer_cap"]==R["transfer_outer"]==(0,0),"endpoint transfer")
        includes("M_pole",add(R["transfer_cap"],R["transfer_outer"]))
        includes("e2_transfer",add(R["N"],symmetric(R["M_pole"])))
        includes("g_transfer",add(R["T"],symmetric(scale(R["C2"],delta))))
        require(R["g"]==common(R["g_direct"],R["g_transfer"]),"gradient transfer intersection")
        if "e2" in R:require(R["e2"]==common(R["e2_direct"],R["e2_transfer"]),"Hessian transfer intersection")
    if z==1:
        require(R["g"]==R["g_direct"] and ("e2" not in R or R["e2"]==R["e2_direct"]),"middle inputs")
    if "H_direct" in R:
        includes("H_direct",mul(R["g"],(1/hi,1/lo)))
        if z:require(R["H"]==R["H_direct"],"direct H")
    if "Hu_direct" in R:
        includes("Hu_direct",mul(sub(R["e2"],R["H"]),(1/(2*hi**2),1/(2*lo**2))))
        if z:require(R["Hu"]==R["Hu_direct"],"direct slope")
    return R

def winner(vals):
    for name in ("H","e2","Hu"):
        if name in vals:
            a,b=vals[name]
            if name=="H" and a>0:return name,a
            if b<0:return name,-b
    return None,None

def job_check(file,root,kind,parent,mode,identity,samples,holes):
    data=[json.loads(x) for x in file.read_text().splitlines()]
    header=data[0];end=data[-1]
    require(header==dict(type="begin",root=list(root),kind=kind,box=list(map(str,parent)),identity=identity),"job header")
    require(end["type"]=="end","incomplete journal")
    stack=[("",parent)];acc={};levels=0;stage_count=0;states=set();nodes=0
    opened=0;failed=None
    for row in data[1:-1]:
        require(stack,"extraneous node")
        path,b=stack[-1];require(row.get("path")==path,"DFS path or interrupted journal")
        typ=row["type"]
        if typ=="stage":
            require(winner(acc)[0] is None and levels<len(NGRID) and row["n"]==NGRID[levels],"grid stages")
            require({k:interval(v) for k,v in row["before"].items()}==acc,"prior stages")
            raw=stage_check(row["raw"],root,b,row["n"])
            for k in ("H","e2","Hu"):
                if k in raw:acc[k]=common(acc[k],raw[k]) if k in acc else raw[k]
            require(acc=={k:interval(v) for k,v in row["after"].items()},"accepted enclosure")
            require(len(row["seconds"])==2 and min(row["seconds"])>=0,"stage clock")
            levels+=1;stage_count+=1;continue
        if typ in ("discard","failure"):
            require(levels<len(NGRID) and row["n"]==NGRID[levels],"failure stage")
            failed=row.get("status","BUDGET");continue
        require(typ=="node" and tuple(map(F,row["box"]))==b and row["depth"]==len(path),"wrong physical box")
        require(row["shape_label"]==label_id(root,b),"shape coordinates")
        meta=constants(row["constants"],root[0],b)
        status=row["status"];rule,margin=winner(acc);stack.pop();nodes+=1
        if "accepted" in row:
            require(acc=={k:interval(v) for k,v in row["accepted"].items()},"node accepted interval")
        if status=="INHERITED":
            require(levels==0 and row["source"]==V57,"inheritance source")
            if row["scope"]=="sphere":
                upper=b[1]*b[3]
                if upper!=1:require(contains(meta["log_st"],elementary("ln",upper)),"log bound")
                else:require(meta["log_st"]==(0,0),"sphere")
                require(meta["log_st"][1]<=F(1,100000),"sphere inclusion")
            else:require(row["scope"]=="strip" and 1<b[0] and b[1]<=1+F(1,2**39) and 2<=b[2]<=b[3]<=5,"open strip")
        elif status=="COVERED":
            require(rule is not None and row["rule"]==rule and levels>0,"leaf rule")
        elif status=="SPLIT":
            require(not rule and levels==4 and len(path)<24 and mode!="entry","invalid split")
            col,mid,left,right=daughters(b,parent)
            require(row["direction"]==col//2 and F(row["mid"])==mid,"split location")
            stack.extend([(path+"1",right),(path+"0",left)])
        else:
            require(status in {"BUDGET","BOX_LIMIT","DEPTH_LIMIT","UNRESOLVED",*BAD},"unknown status")
            require(not rule and (failed is None or failed==status),"failed stage used or relabeled")
            if status=="DEPTH_LIMIT":require(len(path)==24 and levels==4,"depth")
            if status=="UNRESOLVED":require(levels==4 and (mode=="entry" or daughters(b,parent) is None),"unfinished decision")
            if status=="BOX_LIMIT":require(opened>=4095,"premature box limit")
            holes[root[0]].add(b[:4])
        if status!="SPLIT":states.add(status)
        if status in ("COVERED","INHERITED"):
            info=(margin if margin is not None else F(0),b,tuple(root),path)
            main=(root[0],region(root[3]),rule or "inherit/"+row["scope"])
            for tag in [main]+([("pole",)] if b[5]==1 else [])+([("edge-s1",)] if b[0]==1 else [])+([("corner-short",)] if root[0]==1 and b[1]==F(16,5) and b[3]==6 else []):
                samples[tag].append(info)
        if row.get("reason")!="unopened frontier":opened+=1
        acc={};levels=0;failed=None
    require(not stack and set(end["statuses"])==states and stage_count==end["stages"],"frontier or summary mismatch")
    require(opened==end["opened"] and opened<=4095,"box budget")
    return end

def verify(mode,folder,out):
    sums=(folder/"RESULT_SHA256SUMS").read_text().splitlines()
    signed={}
    for l in sums:
        h,name=l.split("  ");require(Path(name).name==name and name not in signed,"hash list")
        signed[name]=h
    require(set(signed)=={p.name for p in folder.iterdir() if p.name!="RESULT_SHA256SUMS"},"file inventory")
    for n,h in signed.items():require(file_hash(folder/n)==h,"result hash "+n)
    env=json.loads((folder/"environment.json").read_text())
    require(env["grade"]=="DIAGNOSTIC_ONLY" and env["mode"]==mode and env["inputs"]==fixed_inputs() and tuple(env["limits"])==MODES[mode],"input identity")
    for p in [*HOME_DIR.glob("*.py"),*(HOME_DIR/"src").glob("*")]:
        require(env["source"].get(p.name)==file_hash(p),"source "+p.name)
    if mode!="entry":
        from bench import validate
        validate(json.loads((folder/"bench.json").read_text()))
        require(env["approval"] and env["approval"]!=env["implementation_approval"],"execution approval")
    run=json.loads((folder/"run.json").read_text());expected=jobs(mode);samples=defaultdict(list);holes={1:set(),2:set()}
    selected=set();finished=set();labels=set();status=set()
    for root,kind,b in expected:
        fid=jobid(root,kind)
        if kind=="parent":selected.add(root)
        if fid not in run["jobs"]:
            if kind=="parent":holes[root[0]].add(b[:4])
            require(run["state"]!="finished","missing job in completed run");continue
        result=job_check(folder/(fid+".jsonl"),root,kind,b,mode,signed["environment.json"],samples,holes)
        require(result==run["jobs"][fid],"root summary mismatch");finished.add(fid);status.update(result["statuses"])
        if kind=="parent":labels.add(root[:3])
    require(finished==set(run["jobs"]),"extraneous job")
    require({p.stem for p in folder.glob("*.jsonl")}==finished,"ledger inventory")
    for root in ALL:
        if root not in selected:holes[root[0]].add(geometry(root)[:4])
    # Tile overlays are referenced by every shape_label via exact y=1/s.
    label_summary={}
    if mode!="entry":
        for i,j,l in sorted(labels):
            root=i,j,l,0;b=geometry(root);by=defaultdict(list)
            for q,clip,ident,predicate in sign_rows(root,b):by[q].append(clip)
            for q in CURVES[i]:require(rectangle_cover(rect(b),by[q]),"endpoint atlas gap: "+str((i,j,l,q)))
            label_summary[str((i,j,l))]=[len(by[q]) for q in CURVES[i]]
    audit={}
    for tag,items in samples.items():
        first=min(items)
        rest=[x for x in items if x!=first]
        pair=[first]+([min(rest,key=lambda x:(key(x[2],x[3]),x))] if rest else [])
        audit[str(tag)]=[{"root":root,"path":path,"margin":str(m)} for m,b,root,path in pair]
    return {"grade":"DIAGNOSTIC_ONLY","mode":mode,"states":sorted(status),"jobs":len(finished),
            "partial":run["state"]!="finished" or bool(status&BAD),"tile_overlays":label_summary,
            "axis_domain":"D minus union of closed projected holes (conservative at shared faces)",
            "holes":{i:[list(map(str,b)) for b in sorted(v)] for i,v in holes.items()},
            "both_axes":"intersection of the two axis domains; conditional on accepted endpoint atlas",
            "root_count":"1 iff A_i>0 and T_i<0, otherwise 0; graph equality is retained",
            "full_domain":mode=="production" and not any(holes.values()) and not(status&BAD) and run["state"]=="finished",
            "draw":audit}

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("mode",choices=MODES);ap.add_argument("result",type=Path)
    ap.add_argument("report",type=Path);args=ap.parse_args()
    report=verify(args.mode,args.result,args.report)
    with args.report.open("x") as f:json.dump(report,f,sort_keys=True,indent=2);f.write("\n")
    print("structural replay complete; full_domain =",report["full_domain"])
