import sys,json,subprocess
from fractions import Fraction as F
def run(*a):
    p=subprocess.run(["/tmp/pa/build/axis",*map(str,a)],capture_output=True,text=True)
    if p.returncode: return {"err":p.stderr.strip()}
    return {k:(float(F(v[0])),float(F(v[1]))) for k,v in json.loads(p.stdout).items()}
if __name__=="__main__":
    keys=sys.argv[1].split(","); 
    for line in sys.stdin:
        a=line.split()
        if not a: continue
        d=run(*a); print(" ".join(a), {k:("%.4g"%d[k][0],"%.4g"%d[k][1]) for k in keys if k in d} if "err" not in d else d)
