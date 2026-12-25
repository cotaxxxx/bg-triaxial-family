import json,glob,os
P={}
for v in('v3res/x/out/result','v4res/out/result'):
    for f in glob.glob('/home/claude/'+v+'/*.jsonl'):
        n=os.path.basename(f)[:-6]
        if not n[0].isdigit(): continue
        q=n.split('_');k=int(q[3])
        if k<4: continue
        e=json.loads(open(f).readlines()[-1]);P.setdefault(tuple(map(int,q[:4])),[]).append((v[:2],q[4] if len(q)>4 else '',set(e.get('statuses',[]))<={'COVERED','INHERITED'},round(e['seconds'][0])))
for z,(a,b,N) in dict(mid=(4,12,512),pole=(12,16,256)).items():
    X={x:r for x,r in P.items() if a<=x[3]<b};op=[x for x,r in X.items() if not any(c for _,_,c,_ in r)]
    fr=[x for x,r in X.items() if any(k=='parent' for _,k,_,_ in r)];fo=[x for x in fr if x in op]
    cl=[min(s for _,_,c,s in X[x] if c) for x in fr if x not in fo];p=len(fo)/len(fr);m=sum(cl)/len(cl)
    print(z,'distinct',len(X),'still open',op,'| randomly drawn',len(fr),'open',len(fo),'closed mean s %.1f'%m,'-> expected open of',N,'about %.0f'%(p*N),'CPU h %.1f'%((N*(1-p)*m+N*p*300)/3600))
